# AI Powered Placement & Career Management System

A placement-cell web app for a college: students, companies and the TPO (Training & Placement Officer) in one system, with rule-based "AI" helpers for resume scoring, job matching, skill-gap analysis and mock interviews. No external API key is needed — all scoring runs locally with transparent heuristics.

**Demo link (ngrok, often offline — run locally instead, see How to Run):** https://unused-debunk-fidelity.ngrok-free.dev

## How to Run (start here)

**Prerequisites:** Python 3.10 or newer (developed on 3.12) and `pip`. No API key, no database server — SQLite is built in.

```bash
# 1. Clone the project
git clone https://github.com/shubhranillayek/ai-placement-career-system.git
cd ai-placement-career-system

# 2. Create a virtual environment
python3 -m venv .venv            # Windows: python -m venv .venv

# 3. Activate it
source .venv/bin/activate        # Linux / Mac
# .venv\Scripts\activate       # Windows (PowerShell/CMD)

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run the app
python app.py
```

Then open **http://127.0.0.1:5000** in your browser and log in with a demo account from the table below. The database file `placement.db` is created and filled with demo data automatically on first run. Press `Ctrl+C` in the terminal to stop the server.

**Run the tests:**

```bash
python -m pytest tests/ -q       # 23 passed
```

**College submission documents** (synopsis, full project report, PPT, diagrams, screenshots, viva Q&A) are in the [`docs/`](docs/) folder — start with [`docs/README.md`](docs/README.md) and fill the `[Student Name]` / `[Roll No.]` / `[College Name]` / `[Guide Name]` placeholders before submitting.

### Do / Don't

**Do**
- Do run it on your own laptop for the viva/demo — local run is reliable.
- Do delete `placement.db` and restart if you want fresh demo data (it re-seeds automatically).
- Do describe the AI honestly in viva: it is a **rule-based expert system / weighted heuristics** (see `ai.py`).

**Don't**
- Don't use the demo passwords or the default `SECRET_KEY` in any real deployment — set a strong `SECRET_KEY` environment variable and change/remove demo accounts first.
- Don't claim a trained ML model or LLM in viva/report — there is none; examiners can see that in `requirements.txt`.
- Don't commit your `.venv/`, `placement.db`, `.env` or log files to Git (already covered by `.gitignore`).
- Don't depend on the ngrok demo link on viva day — free tunnels go offline; run locally instead.

## Tech stack

- **Backend:** Python 3.12, Flask 3.1, SQLite (parameterised queries), Werkzeug password hashing
- **Frontend:** Server-rendered Jinja2 templates + plain CSS (no build step)
- **AI helpers:** Rule-based heuristics in `ai.py` — no external API, no key required
- **Tests:** pytest (23 tests)
- **Serving:** Flask dev server locally; gunicorn for production deploys

## Features

- **Auth** — register / login / logout, hashed passwords (Werkzeug), session cookies (HttpOnly, SameSite=Lax), CSRF token on every POST form, 3 roles: Student, Company, TPO/Admin.
- **Student** — profile (roll, dept, year, CGPA, skills, paste resume text), dashboard with recommended jobs and application status.
- **Company** — post jobs/drives (title, role, CTC, minimum CGPA, required skills, deadline), view applicants sorted by ATS score, shortlist / reject / mark placed. A company can only manage applicants of its **own** jobs.
- **Job flow** — browse drives, eligibility auto-check (CGPA + at least 30% skill match), apply once (duplicates blocked), track status under *My Applications*.
- **TPO/Admin** — totals for students, companies, drives, applications and placed students, plus recent applications.
- **AI helpers (rule-based, in `ai.py`)**
  1. **ATS / resume score (0–100)** — required-skill coverage (60 pts), resume sections — education/skills/projects/experience/contact (25 pts), length + action verbs (15 pts), with specific suggestions.
  2. **Job matching** — match % per job from student skills vs required skills; jobs and dashboard recommendations are sorted by it.
  3. **Skill gap** — matched vs missing skills for a job, plus a per-skill learning roadmap.
  4. **Mock interview** — 5 questions generated from the job's skills (template bank + general HR questions).

## Screenshots

| Home | Student dashboard |
|---|---|
| ![Home](docs/screenshots/01-home.png) | ![Student dashboard](docs/screenshots/03-student-dashboard.png) |
| Job detail — ATS score + match % | TPO dashboard |
| ![Job detail](docs/screenshots/05-job-detail-ats-match.png) | ![TPO dashboard](docs/screenshots/11-tpo-admin-dashboard.png) |

All 11 screenshots are in [`docs/screenshots/`](docs/screenshots/).

## Demo logins (demo only — change before any real use)

| Role | Email | Password |
|---|---|---|
| TPO / Admin | `admin@placement.local` | `admin123` |
| Student | `rahul@student.local` | `student123` |
| Student | `priya@student.local` | `student123` |
| Student | `amit@student.local` | `student123` |
| Company (TechNova) | `tech@technova.local` | `company123` |
| Company (DataWorks) | `hr@dataworks.local` | `company123` |
| Company (CloudServe) | `hr@cloudserve.local` | `company123` |

Seed data: 3 companies, 5 jobs/drives, 3 demo students with profiles and resume text. The SQLite database (`placement.db`) is created and seeded automatically on first run — it is **not** committed to this repo. Delete that file to reset demo data.

## Project structure

```
ai-placement-career-system/
├── app.py               # Flask app: routes, auth, CSRF, DB init + seed data
├── ai.py                # ATS score, matching, skill gap, roadmap, mock interview, eligibility
├── requirements.txt     # Pinned dependencies (Flask, Werkzeug, gunicorn, pytest)
├── HOSTING.md           # How the current ngrok demo is hosted (VM-specific)
├── start-ngrok.sh       # ngrok tunnel helper used on the dev VM (see HOSTING.md)
├── static/style.css
├── templates/           # base, index, login, register, 404, dashboards, jobs,
│                        # job detail, profile, applicants, my applications, mock interview
├── tests/test_app.py    # pytest: auth, CSRF, apply flow, eligibility, IDOR, ATS, matching
└── docs/                # college package: synopsis, report, PPT, viva Q&A, diagrams, screenshots
```

## Tests

```bash
python -m pytest tests/ -q
# 23 passed
```

---

## Deployment

> **Before any real deployment:** set a strong `SECRET_KEY` environment variable (the built-in fallback is a dev-only placeholder), and change or remove the demo seed accounts. The app reads `SECRET_KEY`, `DATABASE` and `PORT` from the environment.

### Option 1 — Run locally

```bash
git clone https://github.com/shubhranillayek/ai-placement-career-system.git
cd ai-placement-career-system
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

### Option 2 — Share publicly with ngrok (how the current demo is hosted)

```bash
# 1. Install ngrok (https://ngrok.com/download) and connect your account (one-time)
ngrok config add-authtoken <YOUR_NGROK_AUTHTOKEN>

# 2. Start the app (terminal 1)
source .venv/bin/activate
python app.py

# 3. Start the tunnel (terminal 2)
ngrok http 5000
```

ngrok prints a public `https://….ngrok-free.dev` URL — anyone with that link can open the app. On the free plan the URL **changes every time the tunnel restarts**; get the current one anytime with:

```bash
curl -s http://127.0.0.1:4040/api/tunnels
```

(On the dev VM this project runs as two systemd services — `placement-system` for the app and `placement-ngrok` for the tunnel — see `HOSTING.md` for those VM-specific details.)

### Option 3 — PythonAnywhere

```bash
# In a PythonAnywhere Bash console:
git clone https://github.com/shubhranillayek/ai-placement-career-system.git
cd ai-placement-career-system
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Then in the **Web** tab: create a new web app → *Manual configuration* → Python 3.12, and set the WSGI configuration file to:

```python
import os, sys
path = "/home/<your-username>/ai-placement-career-system"
if path not in sys.path:
    sys.path.append(path)
os.environ["SECRET_KEY"] = "set-a-long-random-secret-here"
from app import app as application
```

Set *Source code* and *Working directory* to the project folder, point the virtualenv path at `.venv`, then click **Reload**. Your app is live at `https://<your-username>.pythonanywhere.com`.

### Option 4 — Render

1. Push this repo to GitHub (already done) and sign in at https://render.com.
2. **New → Web Service** → connect the `ai-placement-career-system` repo.
3. Settings:
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app --bind 0.0.0.0:$PORT`
4. **Environment variables:** add `SECRET_KEY` = a long random string.
5. Click **Create Web Service**. Your app is live at `https://ai-placement-career-system.onrender.com` (name may vary).

Note: Render's free filesystem is ephemeral — `placement.db` resets on every deploy/restart (demo data re-seeds automatically). For persistent data, attach a Render Disk or move to PostgreSQL.

### Option 5 — VPS with gunicorn + systemd

```bash
# On the server (Ubuntu/Debian):
sudo apt update && sudo apt install -y python3-venv git
git clone https://github.com/shubhranillayek/ai-placement-career-system.git
cd ai-placement-career-system
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Create `/etc/systemd/system/placement-system.service`:

```ini
[Unit]
Description=AI Placement & Career Management System
After=network.target

[Service]
WorkingDirectory=/home/<user>/ai-placement-career-system
Environment=PORT=5000
Environment=SECRET_KEY=set-a-long-random-secret-here
ExecStart=/home/<user>/ai-placement-career-system/.venv/bin/gunicorn --workers 2 --bind 127.0.0.1:5000 app:app
Restart=always
User=<user>

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now placement-system
systemctl status placement-system
curl http://127.0.0.1:5000/
```

Optionally put nginx in front (reverse-proxy port 80 → 127.0.0.1:5000) and add HTTPS with `sudo certbot --nginx`.

---

## Security notes (from the 2026-12-08 audit)

- All SQL queries are parameterised; passwords are hashed with Werkzeug (`generate_password_hash`).
- Every POST form carries a session CSRF token; POSTs without it are rejected (400).
- Company accounts can only view/change applicants of their own jobs (ownership check, 403 otherwise).
- Passwords must be at least 6 characters; CGPA input is parsed and clamped server-side.
- Flask debug mode is **off**; `SECRET_KEY` comes from the environment in real deployments.

## Limitations (honest)

- AI features are heuristic/rule-based, not an LLM — scores are indicative, meant for guidance.
- Single-instance SQLite, server-rendered pages; no email notifications, no resume-file (PDF) upload — resume is pasted as text.
- Demo passwords are for local/demo use only.

## Future scope

- PDF resume upload + parsing, LLM-based resume review and interview feedback
- Email/WhatsApp notifications for new drives and status changes
- PostgreSQL support, company verification, placement-drive calendar, exportable TPO reports
