# Hosting — AI Placement & Career Management System

**Public URL (live, verified 2026-12-08 ~11:12 PM IST):**
https://unused-debunk-fidelity.ngrok-free.dev

> Free ngrok URL: it **changes every time the ngrok tunnel/service restarts**.
> After any restart, get the current URL from the ngrok agent's local API
> endpoint (`/api/tunnels` on port 4040 of this machine) and update this file.

## How it runs (both persistent systemd services, enabled at boot)

| Piece | Service | What |
|---|---|---|
| Flask app | `placement-system.service` | `.venv/bin/python app.py` on http://127.0.0.1:5000 |
| ngrok tunnel | `placement-ngrok.service` | Runs `start-ngrok.sh`, logs to `ngrok.log` in this folder |

## Start / stop / status

```bash
# App
sudo systemctl start   placement-system
sudo systemctl stop    placement-system
sudo systemctl restart placement-system
systemctl status placement-system --no-pager

# Tunnel
sudo systemctl start   placement-ngrok
sudo systemctl stop    placement-ngrok
sudo systemctl restart placement-ngrok
systemctl status placement-ngrok --no-pager
tail -f ~/workspace/placement-system/ngrok.log
```

(On this VM `systemctl` works without sudo as root.)

## Why start-ngrok.sh looks unusual

Plain `ngrok http 5000` does not work on this VM:
- With the egress `http_proxy` env set, ngrok's free plan rejects the agent (ERR_NGROK_9009).
- Without it, direct TLS fails: "first record does not look like a TLS handshake" (transparent egress interception).

`start-ngrok.sh` uses the same proven shim as OpenSEO's tunnel: a mount
namespace with an `/etc/hosts` overlay mapping `connect.ngrok-agent.com`
to 127.0.0.2, forwarded via socat through the no-auth egress proxy
(`hatch-egress-proxy:3128`) — ngrok itself runs proxy-free and sees plain
direct TLS. The ngrok authtoken stays only in `~/.config/ngrok/ngrok.yml`.

## Audit update (2026-12-08)

Full audit done and fixes deployed; `placement-system.service` was restarted with the fixed code and the public URL above was re-verified (/, /login, /jobs → 200, real CSRF login flow works). Changes: CSRF tokens on all POST forms, company-ownership check on application status changes, minimum password length, custom 404 page, session-cookie hardening, pinned requirements + gunicorn. Tests: 17 passed. Code published to GitHub: https://github.com/shubhranillayek/ai-placement-career-system

## Notes / limitations

- Demo seed accounts and the default `SECRET_KEY` (`dev-secret-change-me`) must be changed before any real use — this is a public URL now, anyone with the link can open the login page.
- Flask's built-in dev server is used; fine for demo/testing, not production.
- OpenSEO (port 3001) was NOT touched: its old ngrok tunnel was already dead (last log 2026-11-23, no process, port 4040 free), so there was no single-tunnel conflict. If OpenSEO's tunnel is restarted later, the free ngrok account may only allow one agent at a time — one of the two tunnels would then need to stop.

## Update 2026-12-12 ~6:41 AM IST
VM recycle had killed all three services and the tunnel (public URL 404). Restored as systemd units (enabled at boot): `placement-system` now on port 5002, new `alias-proxy` on port 5000 serving the Gmail alias page at `/alias` and proxying everything else to the Placement app, `placement-ngrok` tunnel (needs `HOME=/home/hatch` so ngrok finds its config). Same public URL back; `/`, `/login`, `/alias` all verified 200 externally.
