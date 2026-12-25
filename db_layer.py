#!/usr/bin/env python3
"""Persistence layer for the AI Placement System.

Production (Vercel serverless): Turso / libSQL over its HTTP pipeline API.
SQLite dialect is identical, so app.py SQL needs no changes, and only the
Python standard library is used (no pip dependency to deploy).

Enable by setting BOTH env vars (in Vercel project settings, never in code):
    TURSO_DATABASE_URL   e.g. libsql://imtiaz-placement-<org>.turso.io
    TURSO_AUTH_TOKEN     database token from Turso dashboard / CLI
Aliases LIBSQL_URL / LIBSQL_AUTH_TOKEN are also accepted.

Without those vars it falls back to a local SQLite file (local dev / VPS /
local demo). On Vercel that fallback is /tmp and therefore DEMO-GRADE only;
app.py refuses to silently use it when Turso vars are half-configured.
"""
import base64
import json
import os
import sqlite3
import urllib.error
import urllib.request

_TIMEOUT = float(os.environ.get("DB_HTTP_TIMEOUT", "10"))


def _turso_config():
    url = os.environ.get("TURSO_DATABASE_URL") or os.environ.get("LIBSQL_URL") or ""
    token = os.environ.get("TURSO_AUTH_TOKEN") or os.environ.get("LIBSQL_AUTH_TOKEN") or ""
    return url.strip(), token.strip()


def _supabase_config():
    url = (os.environ.get("SUPABASE_URL") or "").strip().rstrip("/")
    key = (os.environ.get("SUPABASE_SERVICE_ROLE_KEY") or "").strip()
    return url, key


def db_mode():
    """'turso'/'supabase' when configured, 'partial' when half, else 'local'."""
    url, token = _turso_config()
    if url and token:
        return "turso"
    if url or token:
        return "partial"
    surl, skey = _supabase_config()
    if surl and skey:
        return "supabase"
    if surl or skey:
        return "partial"
    return "local"


def connect(local_path):
    """Return a connection with the sqlite3 subset app.py uses.

    Local mode returns a real sqlite3 connection (WAL + busy timeout).
    Turso mode returns a small HTTP-backed shim with the same interface:
    execute / executemany / executescript / commit / rollback / close,
    cursor.fetchone / fetchall / lastrowid, rows supporting r["col"] and dict(r).
    """
    mode = db_mode()
    if mode == "partial":
        raise RuntimeError(
            "Database misconfigured: set BOTH TURSO_DATABASE_URL and "
            "TURSO_AUTH_TOKEN, or neither (local SQLite fallback)."
        )
    if mode == "turso":
        url, token = _turso_config()
        return _TursoConnection(url, token)
    if mode == "supabase":
        return _SupabaseBlobConnection(local_path)
    conn = sqlite3.connect(local_path, timeout=10)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA busy_timeout=5000")
        conn.execute("PRAGMA foreign_keys=ON")
    except sqlite3.Error:
        pass
    return conn


def ping(local_path):
    """Cheap health check; returns mode string. Raises on failure."""
    conn = connect(local_path)
    try:
        conn.execute("SELECT 1").fetchone()
    finally:
        conn.close()
    return db_mode()


# ---------------------------------------------------------------- Turso shim

class _Row(dict):
    """dict row that also supports integer indexing like sqlite3.Row."""

    def __init__(self, cols, values):
        super().__init__(zip(cols, values))
        self._values = list(values)

    def __getitem__(self, key):
        if isinstance(key, int):
            return self._values[key]
        return super().__getitem__(key)


class _Cursor:
    def __init__(self, rows, lastrowid=None, rowcount=-1):
        self._rows = rows
        self._i = 0
        self.lastrowid = lastrowid
        self.rowcount = rowcount

    def fetchone(self):
        if self._i >= len(self._rows):
            return None
        row = self._rows[self._i]
        self._i += 1
        return row

    def fetchall(self):
        rows = self._rows[self._i:]
        self._i = len(self._rows)
        return rows

    def __iter__(self):
        return iter(self.fetchall())


def _encode_arg(value):
    if value is None:
        return {"type": "null"}
    if isinstance(value, bool):  # bool is an int subclass; store as 0/1
        return {"type": "integer", "value": str(int(value))}
    if isinstance(value, int):
        return {"type": "integer", "value": str(value)}
    if isinstance(value, float):
        return {"type": "float", "value": value}
    if isinstance(value, (bytes, bytearray)):
        return {"type": "blob", "base64": base64.b64encode(bytes(value)).decode()}
    return {"type": "text", "value": str(value)}


def _decode_cell(cell):
    kind = cell.get("type")
    if kind == "null":
        return None
    if kind == "integer":
        return int(cell["value"])
    if kind == "float":
        return float(cell["value"])
    if kind == "blob":
        return base64.b64decode(cell.get("base64", ""))
    return cell.get("value")


class _TursoConnection:
    """Stateless Hrana v2 pipeline client. Each execute() is one HTTP call
    and auto-commits server-side; commit()/rollback()/close() are no-ops.
    Note: multi-statement atomicity is therefore per-statement (see
    production-notes-db.md)."""

    def __init__(self, url, token):
        # libsql://host -> https://host ; https:// passed through
        if url.startswith("libsql://"):
            url = "https://" + url[len("libsql://"):]
        elif url.startswith("wss://"):
            url = "https://" + url[len("wss://"):]
        self._endpoint = url.rstrip("/") + "/v2/pipeline"
        self._token = token

    def _pipeline(self, statements):
        """statements: list of (sql, params). Returns list of result dicts."""
        requests = [
            {"type": "execute",
             "stmt": {"sql": sql, "args": [_encode_arg(p) for p in params]}}
            for sql, params in statements
        ]
        requests.append({"type": "close"})
        body = json.dumps({"requests": requests}).encode()
        req = urllib.request.Request(
            self._endpoint, data=body, method="POST",
            headers={"Authorization": "Bearer " + self._token,
                     "Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=_TIMEOUT) as resp:
                payload = json.loads(resp.read().decode())
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:300]
            raise RuntimeError(f"Turso HTTP {e.code}: {detail}") from None
        except urllib.error.URLError as e:
            raise RuntimeError(f"Turso unreachable: {e.reason}") from None
        results = []
        for entry in payload.get("results", []):
            if entry.get("type") == "error":
                err = entry.get("error") or {}
                msg = str(err.get("message", err))
                if "UNIQUE constraint" in msg or "constraint failed" in msg:
                    raise sqlite3.IntegrityError(msg)
                raise RuntimeError(f"Turso SQL error: {msg}")
            response = entry.get("response") or {}
            if response.get("type") == "execute":
                results.append(response.get("result") or {})
        return results

    @staticmethod
    def _to_cursor(result):
        cols = [c.get("name") for c in result.get("cols", [])]
        rows = [_Row(cols, [_decode_cell(c) for c in r]) for r in result.get("rows", [])]
        lastrowid = result.get("last_insert_rowid")
        return _Cursor(
            rows,
            lastrowid=int(lastrowid) if lastrowid is not None else None,
            rowcount=result.get("affected_row_count", -1),
        )

    def execute(self, sql, params=()):
        params = tuple(params or ())
        # Retry once only for reads; retrying a write could duplicate it.
        attempts = 2 if sql.lstrip().upper().startswith(("SELECT", "PRAGMA")) else 1
        last_exc = None
        for _ in range(attempts):
            try:
                return self._to_cursor(self._pipeline([(sql, params)])[0])
            except RuntimeError as exc:
                last_exc = exc
        raise last_exc

    def executemany(self, sql, seq_of_params):
        statements = [(sql, tuple(p)) for p in seq_of_params]
        if not statements:
            return _Cursor([])
        results = self._pipeline(statements)
        return self._to_cursor(results[-1]) if results else _Cursor([])

    def executescript(self, script):
        statements = [(s.strip(), ()) for s in script.split(";") if s.strip()]
        if statements:
            self._pipeline(statements)
        return _Cursor([])

    def commit(self):
        pass

    def rollback(self):
        pass

    def close(self):
        pass


# ------------------------------------------------- Supabase blob-sync shim
# Alternative persistence when Turso credentials are unavailable: the whole
# (tiny, demo-scale) SQLite file is stored base64 in one Supabase row
# (public.placement_state, RLS on, service-role only). Each connection
# downloads it, works locally, and uploads on commit when bytes changed.
# Last-writer-wins; fine for a college demo, Turso stays the preferred mode.

import hashlib
import http.client
import ssl
import tempfile
import threading
import time
from urllib.parse import urlparse

# One keep-alive HTTPS connection per warm instance. urllib opened a fresh
# TLS handshake to Supabase on EVERY api request (~1.1s measured live),
# which made every admin/customer click feel dead. Reusing the connection
# removes the handshake from all but the first request per instance.
_sb_lock = threading.Lock()
_sb_conn = None
_sb_host = None
# Short-lived blob cache: every API request otherwise re-downloads the
# whole DB from Supabase (~0.5-1s), so sequential taps/polls each paid it.
# 3s staleness is invisible at demo scale; writes update the cache
# immediately.
_BLOB_TTL = float(os.environ.get("BLOB_CACHE_TTL", "3"))
_sb_cache = {"data": None, "ts": 0.0}


def _sb_request(url, key, method, payload=None, extra_headers=None):
    global _sb_conn, _sb_host
    parsed = urlparse(url)
    host = parsed.hostname
    base = parsed.path.rstrip("/")
    suffix = "?on_conflict=id" if method == "POST" else "?id=eq.1"
    path = f"{base}/rest/v1/placement_state{suffix}"
    body = json.dumps(payload).encode() if payload is not None else None
    headers = {
        "apikey": key,
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        **(extra_headers or {}),
    }
    with _sb_lock:
        last_exc = None
        # GET and the upsert POST are both idempotent: one retry on a
        # stale keep-alive connection is safe.
        for _attempt in range(2):
            try:
                if _sb_conn is None or _sb_host != host:
                    _sb_conn = http.client.HTTPSConnection(
                        host, parsed.port or 443, timeout=_TIMEOUT,
                        context=ssl.create_default_context())
                    _sb_host = host
                _sb_conn.request(method, path, body=body, headers=headers)
                resp = _sb_conn.getresponse()
                raw = resp.read().decode()
                if resp.status >= 400:
                    raise RuntimeError(f"Supabase HTTP {resp.status}: {raw[:200]}")
                return json.loads(raw) if raw else None
            except (http.client.HTTPException, OSError) as exc:
                last_exc = exc
                try:
                    if _sb_conn:
                        _sb_conn.close()
                except Exception:
                    pass
                _sb_conn = None
        raise RuntimeError(f"Supabase unreachable: {last_exc}")


class _SupabaseBlobConnection:
    def __init__(self, local_path):
        self._url, self._key = _supabase_config()
        # Unique temp file per connection: concurrent requests on one warm
        # instance previously overwrote each other's shared /tmp file.
        fd, self._path = tempfile.mkstemp(prefix="placement-", suffix=".db")
        os.close(fd)
        try:
            data = self._download()
            if data:
                with open(self._path, "wb") as f:
                    f.write(data)
            self._loaded_hash = hashlib.sha256(data or b"").hexdigest()
            self._conn = sqlite3.connect(self._path, timeout=10)
        except Exception:
            self._cleanup_files()
            raise
        self._conn.row_factory = sqlite3.Row
        try:
            self._conn.execute("PRAGMA journal_mode=DELETE")
            self._conn.execute("PRAGMA busy_timeout=5000")
        except sqlite3.Error:
            pass

    def _cleanup_files(self):
        for suffix in ("", "-journal", "-wal", "-shm"):
            try:
                os.unlink(self._path + suffix)
            except OSError:
                pass

    def _request(self, method, payload=None, extra_headers=None):
        return _sb_request(self._url, self._key, method, payload, extra_headers)

    def _download(self):
        if _sb_cache["data"] is not None and \
                time.time() - _sb_cache["ts"] < _BLOB_TTL:
            return _sb_cache["data"]
        # Never swallow errors as "empty DB": a failed download followed by
        # an upload would wipe the demo data. Empty row = genuinely new.
        rows = self._request("GET")
        data = base64.b64decode(rows[0]["db_base64"]) if rows else None
        _sb_cache["data"] = data
        _sb_cache["ts"] = time.time()
        return data

    def _upload_if_changed(self):
        self._conn.commit()
        with open(self._path, "rb") as f:
            data = f.read()
        digest = hashlib.sha256(data).hexdigest()
        if digest == self._loaded_hash:
            _sb_cache["data"] = data
            _sb_cache["ts"] = time.time()
            return
        self._request(
            "POST",
            [{"id": 1, "db_base64": base64.b64encode(data).decode()}],
            {"Prefer": "resolution=merge-duplicates"},
        )
        self._loaded_hash = digest
        _sb_cache["data"] = data
        _sb_cache["ts"] = time.time()

    def execute(self, sql, params=()):
        return self._conn.execute(sql, params)

    def executemany(self, sql, seq_of_params):
        return self._conn.executemany(sql, seq_of_params)

    def executescript(self, script):
        return self._conn.executescript(script)

    def commit(self):
        self._upload_if_changed()

    def rollback(self):
        self._conn.rollback()

    def close(self):
        try:
            self._upload_if_changed()
        finally:
            self._conn.close()
            self._cleanup_files()
