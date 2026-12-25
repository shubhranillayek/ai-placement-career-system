# AI Powered Placement & Career Management System

A placement-cell web app for a college: students, companies and the TPO (Training & Placement Officer) in one system, with rule-based "AI" helpers for resume scoring, job matching, skill-gap analysis and mock interviews. No external API key is needed — all scoring runs locally with transparent heuristics.

**Live demo (Vercel):** https://ai-placement-career-system.vercel.app

> The live demo runs on Vercel serverless with a persistent cloud database (see *Database* below), so registered users and applications survive restarts. It is still a demo with public demo accounts — for the viva, running locally (How to Run) is the safest option.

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
python -m pytest tests/ -q       # 26 passed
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
- Don't depend only on the live demo link on viva day — college Wi-Fi can fail anyone; keep a local run ready as backup.

## Recent Changes / Changelog — 25 December 2026

What changed, in simple words, and how the system works now:

- **Live on Vercel:** The public demo now runs at
  https://ai-placement-career-system.vercel.app — Vercel's Flask preset serves
  `app.py` directly, so there is no separate server to keep running. Running
  locally (How to Run, above) still works exactly as before.
- **Data no longer resets on the live demo:** Locally the app uses a plain
  SQLite file (`placement.db`). On Vercel, that same SQLite database is kept
  permanently in Supabase (one row in a `placement_state` table, row-level
  security on, service-role access only) and synced back on each start, so
  registered users, jobs and applications survive restarts and redeploys —
  this was verified across a redeploy. A Turso/libSQL mode is also ready in
  `db_layer.py` (it switches on if `TURSO_DATABASE_URL` + `TURSO_AUTH_TOKEN`
  are set), but it is **not currently active** — the live demo uses Supabase.
  See *Database* below for all modes, including the non-persistent `/tmp`
  fallback used only when no database variables are set at all.
- **Job deadlines are enforced:** Once a drive's deadline has passed, students
  can no longer apply to it.
- **Fairer skill matching:** Skills are matched as exact tokens, so knowing
  **JavaScript** no longer counts as knowing **Java** (and vice versa).
- **ATS score cannot be gamed by keyword stuffing:** Repeating the same
  keyword many times in a resume is capped, so stuffing does not inflate the
  score.
- **Demo data looks real from the first screen:** The seed data now includes
  sample applications, so the TPO and company dashboards show real-looking
  numbers and applicant lists immediately.
- **Applicants page fixed:** The status dropdown on the company applicants
  page now works correctly when shortlisting / rejecting / marking placed.
- **Cleaner pages:** The old "MVP" footer line was removed.
- **Security hardening:** CSRF token on every POST form, passwords stored
  hashed (never in plain text), companies can only see and change applicants
  of their own jobs (ownership check), passwords must be at least 6
  characters, and CGPA input is validated on the server.
- **Tests:** The automated test suite now has **26 tests, all passing**
  (`python -m pytest tests/ -q` → `26 passed`).
- **Docs updated:** The college package in [`docs/`](docs/) (synopsis, project
  report, presentation, viva Q&A) was refreshed on 25 December 2026 to match
  the system as it works now. The "AI" is still honestly described everywhere
  as rule-based heuristics — no trained ML model, no LLM.

## Tech stack

- **Backend:** Python 3.12, Flask 3.1, SQLite (parameterised queries), Werkzeug password hashing
- **Frontend:** Server-rendered Jinja2 templates + plain CSS (no build step)
- **AI helpers:** Rule-based heuristics in `ai.py` — no external API, no key required
- **Tests:** pytest (26 tests, all passing)
- **Serving:** Flask dev server locally; Vercel (Flask preset) for the live demo; gunicorn for other production deploys

## Features

- **Auth** — register / login / logout, hashed passwords (Werkzeug), session cookies (HttpOnly, SameSite=Lax), CSRF token on every POST form, 3 roles: Student, Company, TPO/Admin.
- **Student** — profile (roll, dept, year, CGPA, skills, paste resume text), dashboard with recommended jobs and application status.
- **Company** — post jobs/drives (title, role, CTC, minimum CGPA, required skills, deadline), view applicants sorted by ATS score, shortlist / reject / mark placed. A company can only manage applicants of its **own** jobs.
- **Job flow** — browse drives, eligibility auto-check (CGPA + at least 30% skill match), apply once (duplicates blocked), applications close automatically after the job deadline, track status under *My Applications*.
- **TPO/Admin** — totals for students, companies, drives, applications and placed students, plus recent applications.
- **AI helpers (rule-based, in `ai.py`)**
  1. **ATS / resume score (0–100)** — required-skill coverage (60 pts), resume sections — education/skills/projects/experience/contact (25 pts), length + action verbs (15 pts), with specific suggestions. Repeated keywords are capped, so keyword stuffing does not inflate the score.
  2. **Job matching** — match % per job from student skills vs required skills, matched as exact tokens (JavaScript does not count as Java); jobs and dashboard recommendations are sorted by it.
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

Seed data: 3 companies, 5 jobs/drives, 3 demo students with profiles and resume text, and sample applications so the dashboards and applicant lists are populated from the first screen. The SQLite database (`placement.db`) is created and seeded automatically on first run — it is **not** committed to this repo. Delete that file to reset demo data.

## Project structure

```
ai-placement-career-system/
├── app.py               # Flask app: routes, auth, CSRF, DB init + seed data
├── ai.py                # ATS score, matching, skill gap, roadmap, mock interview, eligibility
├── requirements.txt     # Pinned dependencies (Flask, Werkzeug, gunicorn, pytest)
├── db_layer.py          # Persistence: local SQLite / Turso (libSQL) / Supabase blob-sync
├── static/style.css
├── templates/           # base, index, login, register, 404, dashboards, jobs,
│                        # job detail, profile, applicants, my applications, mock interview
├── tests/               # pytest: auth, CSRF, apply flow, eligibility, IDOR, ATS, matching, DB layer
└── docs/                # college package: synopsis, report, PPT, viva Q&A, diagrams, screenshots
```

## Tests

```bash
python -m pytest tests/ -q
# 26 passed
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

### Option 2 — Vercel (how the live demo is hosted)

The live demo at https://ai-placement-career-system.vercel.app is deployed on
Vercel. Vercel auto-detects the Flask app from `app.py` at the project root
(framework preset: Flask) — no `vercel.json` or `api/` folder is needed.

To deploy your own copy:

1. Push this repo to GitHub and sign in at https://vercel.com.
2. **Add New → Project** → import the `ai-placement-career-system` repo.
   Framework preset **Flask** is detected automatically; leave build/install
   commands at their defaults (`pip install -r requirements.txt`).
3. **Environment variables** (Project → Settings → Environment Variables):
   - `SECRET_KEY` — a long random string.
   - For persistent data, one of the database options in *Database* below
     (`TURSO_DATABASE_URL` + `TURSO_AUTH_TOKEN`, or `SUPABASE_URL` +
     `SUPABASE_SERVICE_ROLE_KEY`). Without them the app still runs, but the
     SQLite file lives in `/tmp` and demo data resets on cold start.
4. Click **Deploy**. Your app is live at
   `https://<project-name>.vercel.app`.

## Database

The app always speaks SQLite SQL; `db_layer.py` picks the backend from the
environment:

| Mode | When | Persistence |
|---|---|---|
| Local SQLite file `placement.db` | Local run, no DB env vars | Permanent on your machine |
| Turso (libSQL) | `TURSO_DATABASE_URL` + `TURSO_AUTH_TOKEN` set | Permanent, cloud. The mode is ready in `db_layer.py` but is **not currently active** — the live demo does not use it |
| **Supabase blob-sync (live demo)** | `SUPABASE_URL` + `SUPABASE_SERVICE_ROLE_KEY` set | Permanent, cloud — whole SQLite file stored in one `placement_state` row (RLS on, service-role only); last-writer-wins, demo scale. This is what the live Vercel demo currently uses, and persistence across a redeploy has been verified |
| `/tmp` SQLite | On Vercel with no DB env vars | **Not persistent** — resets/re-seeds on cold start |

Setting only one variable of a pair is a loud startup error, never a silent
fallback. Demo data is seeded automatically only when the database is empty,
so restarts never duplicate it. Never commit real tokens/keys — env vars only.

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
