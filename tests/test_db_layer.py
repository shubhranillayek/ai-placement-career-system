"""DB layer mode selection: local SQLite by default, Turso/Supabase only
when their env vars are fully set, loud error when half-configured."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import db_layer


def _clear(monkeypatch):
    for k in ("TURSO_DATABASE_URL", "TURSO_AUTH_TOKEN", "LIBSQL_URL",
              "LIBSQL_AUTH_TOKEN", "SUPABASE_URL", "SUPABASE_SERVICE_ROLE_KEY"):
        monkeypatch.delenv(k, raising=False)


def test_local_mode_by_default(monkeypatch, tmp_path):
    _clear(monkeypatch)
    assert db_layer.db_mode() == "local"
    conn = db_layer.connect(str(tmp_path / "t.db"))
    conn.execute("CREATE TABLE t(x)")
    conn.execute("INSERT INTO t VALUES(?)", (42,))
    conn.commit()
    assert conn.execute("SELECT x FROM t").fetchone()[0] == 42
    conn.close()


def test_turso_mode_when_both_vars_set(monkeypatch):
    _clear(monkeypatch)
    monkeypatch.setenv("TURSO_DATABASE_URL", "libsql://example.turso.io")
    monkeypatch.setenv("TURSO_AUTH_TOKEN", "dummy")
    assert db_layer.db_mode() == "turso"


def test_half_configured_raises(monkeypatch, tmp_path):
    _clear(monkeypatch)
    monkeypatch.setenv("TURSO_DATABASE_URL", "libsql://example.turso.io")
    assert db_layer.db_mode() == "partial"
    try:
        db_layer.connect(str(tmp_path / "t.db"))
        raise AssertionError("expected RuntimeError")
    except RuntimeError:
        pass
