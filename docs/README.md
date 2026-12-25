# College Project Documentation Package

AI Powered Placement & Career Management System — submission documents.
Download this whole `docs/` folder from GitHub, fill the placeholders, and submit.

**Last updated: 25 December 2026** — the documents below were refreshed to
match the system as it works now (live Vercel demo, persistent cloud database,
26 automated tests, deadline enforcement, exact-token skill matching and the
other fixes listed in the main [`../README.md`](../README.md) changelog).

**Live demo (Vercel):** https://ai-placement-career-system.vercel.app

The live demo runs on Vercel (Flask preset serving `app.py`). Its data is
persistent: the SQLite database is stored in Supabase (one `placement_state`
row, row-level security on) and synced back on each start, so registered
users and applications survive restarts and redeploys — verified across a
redeploy. Locally, the app simply uses a `placement.db` SQLite file. A
Turso/libSQL mode is ready in `db_layer.py` but is **not currently active**.
For the viva, running locally is still the safest option (college Wi-Fi can
fail anyone) — see *How to Run* in the main [`../README.md`](../README.md).

**Tests:** 26 automated tests, all passing —
`python -m pytest tests/ -q` → `26 passed`.

## Files

| File | What it is |
|---|---|
| [SYNOPSIS.md](SYNOPSIS.md) / [SYNOPSIS.pdf](SYNOPSIS.pdf) | Project synopsis (submit first, if your college asks) — updated 25 Dec 2026 |
| [PROJECT-REPORT.md](PROJECT-REPORT.md) | Full final-year project report (abstract, SRS, design, database, testing — 26 tests, conclusion) — updated 25 Dec 2026 |
| [PRESENTATION.pptx](PRESENTATION.pptx) | 14-slide viva/demo presentation — updated 25 Dec 2026 |
| [VIVA-QA.md](VIVA-QA.md) | 37 likely viva questions with honest short answers — updated 25 Dec 2026 |
| [diagrams/](diagrams/) | ER diagram, DFD Level 0, DFD Level 1, use-case diagram (PNG + generator source) |
| [screenshots/](screenshots/) | 11 real screenshots of the running app |

## Placeholders you MUST fill before submitting

Search-and-replace these in every document and on the PPT title/thank-you slides:

- `[Student Name]` — your full name
- `[Roll No.]` — your university roll number
- `[College Name]` — your college name
- `[Guide Name]` — your project guide's name
- `[Department]` — e.g. Department of Computer Applications
- `[Academic Year]` — e.g. 2026–27

## Honest note about the "AI" (important for viva)

The AI features are a **rule-based expert system / weighted heuristics**
(ATS scoring with an anti-keyword-stuffing cap, exact-token skill matching —
JavaScript does not count as Java — skill-gap roadmap, template-based
mock interview). There is **no trained ML model and no LLM** in this project.
Say exactly that in viva — see `VIVA-QA.md` Q1. Do not claim a trained model;
`requirements.txt` shows there is no ML library, and examiners check.
