#!/usr/bin/env python3
"""Build PRESENTATION.pptx for the AI Placement & Career Management System.

Honest framing throughout: the "AI" is a rule-based expert system
(weighted heuristics in ai.py) - no trained ML model, no LLM.
Screenshots are embedded from docs/screenshots/*.png if present at build
time; otherwise a clearly labelled placeholder box is used (never faked).

Usage:  ../.venv/bin/python build_presentation.py
"""
import glob
import os

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "PRESENTATION.pptx")
SHOTS = sorted(glob.glob(os.path.join(HERE, "screenshots", "*.png")))

BG = RGBColor(0xF7, 0xF5, 0xF0)        # warm off-white
INK = RGBColor(0x1F, 0x29, 0x37)       # slate
MUTED = RGBColor(0x5B, 0x67, 0x75)
ACCENT = RGBColor(0x0E, 0x7A, 0x6B)    # teal
ACCENT_BG = RGBColor(0xE3, 0xF0, 0xEC)
CARD = RGBColor(0xFF, 0xFF, 0xFF)
LINE = RGBColor(0xD8, 0xD2, 0xC4)
FONT = "Calibri"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
slide_no = 0


def slide(title=None, subtitle=None):
    global slide_no
    slide_no += 1
    s = prs.slides.add_slide(BLANK)
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = BG
    # top accent rule
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.09))
    bar.fill.solid(); bar.fill.fore_color.rgb = ACCENT; bar.line.fill.background()
    bar.shadow.inherit = False
    if title:
        tb = s.shapes.add_textbox(Inches(0.7), Inches(0.38), Inches(11.9), Inches(0.85))
        tf = tb.text_frame; tf.word_wrap = True
        p = tf.paragraphs[0]; p.text = title
        p.font.name = FONT; p.font.size = Pt(34); p.font.bold = True; p.font.color.rgb = INK
    if subtitle:
        tb = s.shapes.add_textbox(Inches(0.7), Inches(1.12), Inches(11.9), Inches(0.5))
        tf = tb.text_frame; tf.word_wrap = True
        p = tf.paragraphs[0]; p.text = subtitle
        p.font.name = FONT; p.font.size = Pt(17); p.font.color.rgb = MUTED
    # footer
    tb = s.shapes.add_textbox(Inches(0.7), Inches(7.02), Inches(9.5), Inches(0.35))
    p = tb.text_frame.paragraphs[0]
    p.text = "AI Powered Placement & Career Management System  ·  [Student Name]  ·  [Roll No.]"
    p.font.name = FONT; p.font.size = Pt(11); p.font.color.rgb = MUTED
    tb = s.shapes.add_textbox(Inches(12.1), Inches(7.02), Inches(0.6), Inches(0.35))
    p = tb.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.RIGHT
    p.text = str(slide_no)
    p.font.name = FONT; p.font.size = Pt(11); p.font.color.rgb = MUTED
    return s


def bullets(s, items, x=0.85, y=1.85, w=11.6, size=20, gap=10):
    """items: list of (text, level, bold_prefix_or_None) or plain strings."""
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(4.9))
    tf = tb.text_frame; tf.word_wrap = True
    first = True
    for it in items:
        if isinstance(it, str):
            text, level, bold = it, 0, None
        else:
            text, level, bold = it
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.level = level
        p.space_after = Pt(gap)
        p.line_spacing = 1.12
        marker = "•  " if level == 0 else "–  "
        r = p.add_run(); r.text = marker
        r.font.name = FONT; r.font.size = Pt(size - 2 * level); r.font.color.rgb = ACCENT
        if bold:
            r = p.add_run(); r.text = bold
            r.font.name = FONT; r.font.size = Pt(size - 2 * level)
            r.font.bold = True; r.font.color.rgb = INK
        r = p.add_run(); r.text = text
        r.font.name = FONT; r.font.size = Pt(size - 2 * level); r.font.color.rgb = INK
    return tb


def card(s, x, y, w, h, heading, body, hsize=20, bsize=16):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = CARD
    sh.line.color.rgb = LINE; sh.line.width = Pt(1.25)
    sh.shadow.inherit = False
    try:
        sh.adjustments[0] = 0.06
    except Exception:
        pass
    tb = s.shapes.add_textbox(Inches(x + 0.28), Inches(y + 0.22), Inches(w - 0.56), Inches(h - 0.4))
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.space_after = Pt(8)
    r = p.add_run(); r.text = heading
    r.font.name = FONT; r.font.size = Pt(hsize); r.font.bold = True; r.font.color.rgb = ACCENT
    for line in body:
        p = tf.add_paragraph(); p.space_after = Pt(5); p.line_spacing = 1.1
        r = p.add_run(); r.text = line
        r.font.name = FONT; r.font.size = Pt(bsize); r.font.color.rgb = INK
    return sh


def table(s, rows, x=0.85, y=1.9, w=11.6, col_w=None, size=17):
    nrows, ncols = len(rows), len(rows[0])
    gt = s.shapes.add_table(nrows, ncols, Inches(x), Inches(y), Inches(w), Inches(0.52 * nrows)).table
    if col_w:
        for i, cw in enumerate(col_w):
            gt.columns[i].width = Inches(cw)
    for r_i, row in enumerate(rows):
        for c_i, val in enumerate(row):
            cell = gt.cell(r_i, c_i)
            cell.text = ""
            cell.margin_left = Inches(0.14); cell.margin_right = Inches(0.1)
            cell.margin_top = Inches(0.05); cell.margin_bottom = Inches(0.05)
            cell.fill.solid()
            cell.fill.fore_color.rgb = ACCENT if r_i == 0 else (CARD if r_i % 2 else ACCENT_BG)
            p = cell.text_frame.paragraphs[0]
            p.line_spacing = 1.05
            r = p.add_run(); r.text = val
            r.font.name = FONT; r.font.size = Pt(size)
            r.font.bold = (r_i == 0 or c_i == 0)
            r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF) if r_i == 0 else INK
    return gt


def box(s, x, y, w, h, text, fill=CARD, size=16, bold=False, color=INK):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    sh.line.color.rgb = LINE; sh.line.width = Pt(1.25)
    sh.shadow.inherit = False
    try:
        sh.adjustments[0] = 0.08
    except Exception:
        pass
    tf = sh.text_frame; tf.word_wrap = True
    tf.margin_left = Inches(0.12); tf.margin_right = Inches(0.12)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; p.line_spacing = 1.1
    r = p.add_run(); r.text = text
    r.font.name = FONT; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color
    return sh


def arrow(s, x1, y1, x2, y2):
    conn = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    conn.line.color.rgb = MUTED; conn.line.width = Pt(2)
    conn.shadow.inherit = False
    return conn


# ---------------------------------------------------------------- 1 Title
s = slide()
tb = s.shapes.add_textbox(Inches(0.9), Inches(1.15), Inches(11.5), Inches(2.6))
tf = tb.text_frame; tf.word_wrap = True
p = tf.paragraphs[0]; p.space_after = Pt(14)
r = p.add_run(); r.text = "AI Powered Placement &\nCareer Management System"
r.font.name = FONT; r.font.size = Pt(48); r.font.bold = True; r.font.color.rgb = INK
p = tf.add_paragraph()
r = p.add_run(); r.text = "A rule-based expert system for students, companies and the TPO — one placement cell, one system."
r.font.name = FONT; r.font.size = Pt(20); r.font.color.rgb = MUTED
card(s, 0.9, 4.35, 7.4, 2.25, "Final-Year Project", [
    "Student:  [Student Name]",
    "Roll No.:  [Roll No.]",
    "College:  [College Name]",
    "Guide:  [Guide Name]",
], hsize=19, bsize=18)
card(s, 8.7, 4.35, 3.75, 2.25, "Tech Stack", [
    "Python · Flask · Jinja2 + CSS",
    "Vercel host · Supabase prod DB",
    "SQLite local · 26 pytest tests",
], hsize=19, bsize=16)
tb = s.shapes.add_textbox(Inches(0.9), Inches(6.68), Inches(11.5), Inches(0.3))
p = tb.text_frame.paragraphs[0]
r = p.add_run(); r.text = "Live demo:  https://ai-placement-career-system.vercel.app"
r.font.name = FONT; r.font.size = Pt(15); r.font.bold = True; r.font.color.rgb = ACCENT

# ---------------------------------------------------------------- 2 Problem
s = slide("Problem Statement", "How placement drives run today in most colleges")
bullets(s, [
    ("Drive information is scattered — ", 0, None),
])
# rebuild with rich items
s.shapes[-1]._element.getparent().remove(s.shapes[-1]._element)
bullets(s, [
    ("notice boards, WhatsApp forwards and spreadsheets; students miss drives and deadlines.", 0, "Scattered information: "),
    ("every student applies everywhere; companies receive hundreds of irrelevant applications.", 0, "No eligibility filtering: "),
    ("students do not know why their resume gets rejected or which skills they are missing.", 0, "No resume feedback: "),
    ("applications, shortlists and placed counts are tracked manually by the TPO.", 0, "Manual tracking: "),
    ("one system where eligibility is checked automatically, resumes are scored with reasons, and every status is visible to all three roles.", 0, "The gap: "),
], size=21, gap=16)

# ---------------------------------------------------------------- 3 Objectives
s = slide("Objectives", "What the system sets out to do")
bullets(s, [
    ("students, companies and TPO/Admin in one web application with role-based access.", 0, "One platform, three roles: "),
    ("CGPA + skill-match check before a student can apply, with clear reasons when blocked.", 0, "Automatic eligibility: "),
    ("an ATS-style resume score (0–100) with specific, actionable suggestions.", 0, "Resume scoring: "),
    ("jobs ranked by skill-match %; matched vs missing skills with a learning roadmap.", 0, "Guided preparation: "),
    ("skill-based mock interview questions for every drive.", 0, "Interview practice: "),
    ("applicants sorted by ATS score for companies; live totals for the TPO.", 0, "Transparent tracking: "),
    ("hashed passwords, CSRF protection, ownership checks, automated tests.", 0, "Secure by default: "),
], size=20, gap=13)

# ---------------------------------------------------------------- 4 Existing vs proposed
s = slide("Existing System vs Proposed System")
table(s, [
    ["Aspect", "Existing (manual)", "Proposed (this system)"],
    ["Drive announcements", "Notice board / messages", "Posted drives, browsable by all students"],
    ["Eligibility", "Checked manually, often late", "Auto-checked at apply time, with reasons"],
    ["Resume screening", "Company reads every resume", "ATS score + suggestions before applying"],
    ["Skill guidance", "None", "Skill-gap list + per-skill roadmap"],
    ["Application tracking", "Spreadsheets / registers", "Live status: Applied → Shortlisted → Placed"],
    ["TPO reporting", "Manual counting", "Dashboard totals + recent applications"],
], col_w=[2.9, 4.1, 4.6], size=16)

# ---------------------------------------------------------------- 5 Modules
s = slide("System Modules", "Three roles, three dashboards")
card(s, 0.7, 1.85, 3.95, 4.55, "Student", [
    "• Profile: roll, dept, CGPA, skills, resume text",
    "• Dashboard: jobs recommended by match %",
    "• Job detail: match %, ATS score, skill-gap, roadmap",
    "• Apply once per job; track status",
    "• Mock interview questions per drive",
], bsize=16)
card(s, 4.7, 1.85, 3.95, 4.55, "Company", [
    "• Post drives: title, CTC, min. CGPA, required skills, deadline",
    "• Applicants sorted by ATS score",
    "• Shortlist / Reject / Mark Placed",
    "• Can manage only its own jobs' applicants (ownership check)",
], bsize=16)
card(s, 8.7, 1.85, 3.95, 4.55, "TPO / Admin", [
    "• Totals: students, companies, drives, applications, placed",
    "• Recent applications at a glance",
    "• Oversight across all drives",
    "• (Deeper reports/export: future scope)",
], bsize=16)

# ---------------------------------------------------------------- 6 Architecture
s = slide("System Architecture", "Server-rendered Flask app on Vercel — no build step, also runs locally")
box(s, 0.7, 2.5, 2.6, 1.5, "Browser\nStudent · Company · TPO", size=16, bold=True)
arrow(s, 3.3, 3.25, 4.15, 3.25)
box(s, 4.15, 2.1, 3.5, 2.3, "Flask app on Vercel  (app.py)\n14 routes · auth · CSRF gate\nrole checks · Jinja2 templates", fill=ACCENT_BG, size=16, bold=True)
arrow(s, 5.9, 4.4, 5.9, 5.05)
box(s, 4.15, 5.05, 3.5, 1.35, "Rule-based AI helpers  (ai.py)\nATS · matching · skill-gap · interview", size=15)
arrow(s, 7.65, 3.25, 8.5, 3.25)
box(s, 8.5, 2.5, 2.9, 1.5, "db_layer.py → Supabase\nplacement_state blob-sync (RLS on)\nSQLite locally · 5 tables", size=15, bold=True)
bullets(s, [
    ("pure functions, no database/session access — easy to unit-test.", 0, "ai.py is separate: "),
    ("Vercel Flask preset serves app.py; live URL on title slide.", 0, "Hosting: "),
    ("register → redeploy → login still works (verified).", 0, "Persistence: "),
], x=8.5, y=4.35, w=4.2, size=14, gap=7)

# ---------------------------------------------------------------- 7 Database
s = slide("Database Design", "5 tables · foreign keys ON · SQLite local, Supabase-synced in production")
table(s, [
    ["Table", "Key fields", "Relation"],
    ["users", "id, email (unique), password_hash, role, name", "One account per student / company / admin"],
    ["student_profiles", "user_id, roll, dept, year, CGPA, skills, resume_text", "One-to-one with users"],
    ["company_profiles", "user_id, company_name, website, about", "One-to-one with users"],
    ["jobs", "company_user_id, title, CTC, min. CGPA, required skills, deadline", "Many jobs per company"],
    ["applications", "student_user_id, job_id, status, ATS score", "UNIQUE(student, job) — no duplicates"],
], col_w=[2.7, 5.4, 3.5], size=16)
bullets(s, [
    ("duplicate applications are blocked by the database constraint itself, not just app logic.", 0, "Integrity: "),
    ("whole SQLite file blob-synced to Supabase placement_state (RLS on, last-writer-wins, demo scale). Turso/libSQL mode is ready in db_layer.py but not active.", 0, "Production: "),
], y=5.72, size=15, gap=6)

# ---------------------------------------------------------------- 8 AI features
s = slide("AI Features — Honest Framing", "Rule-based expert system (weighted heuristics). No trained ML model, no LLM, no API key.")
card(s, 0.7, 1.95, 2.95, 4.3, "1 · ATS Score", [
    "Resume scored 0–100 against a job's required skills, with specific suggestions to improve it.",
], bsize=16)
card(s, 3.85, 1.95, 2.95, 4.3, "2 · Job Matching", [
    "Match % from student skills vs required skills. Dashboard recommendations ranked by it.",
], bsize=16)
card(s, 7.0, 1.95, 2.95, 4.3, "3 · Skill Gap", [
    "Matched vs missing skills per job, plus a learning roadmap for every missing skill.",
], bsize=16)
card(s, 10.15, 1.95, 2.95, 4.3, "4 · Mock Interview", [
    "5 questions per drive from a skill-wise template bank + general HR questions.",
], bsize=16)
bullets(s, [
    ("explainable (student sees exactly why), works offline, zero API cost. ML needs labelled data we do not have.", 0, "Why rule-based: "),
], y=6.35, size=16)

# ---------------------------------------------------------------- 9 Scoring detail
s = slide("How the Scoring Works", "Transparent formulas — every number can be explained in viva")
card(s, 0.7, 1.85, 6.0, 4.6, "ATS score = 100 points", [
    "60 pts — required-skill coverage in resume text",
    "25 pts — resume sections (education / skills / projects / experience / contact, 5 each)",
    "15 pts — length (150–800 words) + action verbs (built, developed, implemented…)",
    "",
    "Skills matter most, as in real ATS screening; weights are tunable heuristics in one place.",
], bsize=17)
card(s, 6.95, 1.85, 5.7, 4.6, "Eligibility rule", [
    "Student CGPA ≥ job's minimum CGPA, AND",
    "skill match ≥ 30% of required skills",
    "",
    "30% balances relevance with a chance to learn; 100% would block students who could grow into the role.",
    "Blocked students see the exact reason. Expired drives reject applications; the deadline day itself stays open.",
], bsize=17)

# ---------------------------------------------------------------- 10 Screenshots
s = slide("Screenshots", "Home · student dashboard · job detail with ATS score · TPO dashboard")
if SHOTS:
    preferred = ["01-home.png", "03-student-dashboard.png",
                 "05-job-detail-ats-match.png", "11-tpo-admin-dashboard.png"]
    by_name = {os.path.basename(p): p for p in SHOTS}
    picks = [by_name[n] for n in preferred if n in by_name] or SHOTS[:4]
    picks = (picks + [p for p in SHOTS if p not in picks])[:4]
    labels = {"01-home.png": "Home page", "03-student-dashboard.png": "Student dashboard — ranked recommendations",
              "05-job-detail-ats-match.png": "Job detail — match % and ATS score",
              "11-tpo-admin-dashboard.png": "TPO / Admin dashboard"}
    pos = [(0.7, 1.8), (6.85, 1.8), (0.7, 4.35), (6.85, 4.35)]
    for path, (x, y) in zip(picks, pos):
        # height-fixed so the 1440x900 screenshots keep their aspect ratio
        s.shapes.add_picture(path, Inches(x), Inches(y), height=Inches(2.3))
        tb = s.shapes.add_textbox(Inches(x), Inches(y + 2.33), Inches(5.8), Inches(0.3))
        p = tb.text_frame.paragraphs[0]
        p.text = labels.get(os.path.basename(path), os.path.basename(path))
        p.font.name = FONT; p.font.size = Pt(11); p.font.color.rgb = MUTED
else:
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.6), Inches(2.1), Inches(10.1), Inches(3.9))
    sh.fill.solid(); sh.fill.fore_color.rgb = CARD
    sh.line.color.rgb = ACCENT; sh.line.width = Pt(2); sh.line.dash_style = 5  # dashed
    sh.shadow.inherit = False
    tf = sh.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; p.space_after = Pt(12)
    r = p.add_run(); r.text = "[ SCREENSHOTS TO BE ADDED ]"
    r.font.name = FONT; r.font.size = Pt(30); r.font.bold = True; r.font.color.rgb = ACCENT
    p = tf.add_paragraph(); p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = ("Placeholder — insert real screenshots here before submission:\n"
              "home page · student dashboard · job detail (match % + ATS) · TPO dashboard.\n"
              "Re-run docs/build_presentation.py after adding PNGs to docs/screenshots/ to embed them automatically.")
    r.font.name = FONT; r.font.size = Pt(16); r.font.color.rgb = MUTED

# ---------------------------------------------------------------- 11 Testing
s = slide("Testing", "26 automated tests (pytest) — all passing")
bullets(s, [
    ("home/login pages, admin dashboard, wrong password, registration, custom 404, logged-out redirect.", 0, "Auth & pages: "),
    ("student apply flow, low-CGPA eligibility block, company shortlist flow, deadline enforcement (expired drive rejects, deadline day stays open).", 0, "Core flows: "),
    ("CSRF rejection without token, short-password rejection, SQL-injection login fails, IDOR ownership check (other company → 403).", 0, "Security regressions: "),
    ("ATS score, exact-token matching (Java ≠ JavaScript), keyword-stuffing cap, skill-gap, mock interview, eligibility.", 0, "AI unit tests: "),
    ("local SQLite by default, Turso mode only when both env vars are set, half-configured setup raises instead of silently falling back.", 0, "DB layer (3 tests): "),
    ("tests share one test database; profile/job-creation coverage is future work — no 100% coverage claim.", 0, "Honest limit: "),
], size=18, gap=11)

# ---------------------------------------------------------------- 12 Security
s = slide("Security Features", "Above the usual final-year bar — each item is implemented and tested")
bullets(s, [
    ("Werkzeug scrypt hashing — passwords never stored or shown in plain text; minimum 6 characters.", 0, "Password hashing: "),
    ("random per-session token on every POST form; missing/wrong token → 400.", 0, "CSRF protection: "),
    ("a company can view/change only its own jobs' applicants; otherwise 403.", 0, "IDOR ownership check: "),
    ("all queries parameterised (? placeholders) — input is always data, never SQL.", 0, "SQL injection: "),
    ("student / company / admin enforced per route; role=admin at registration is coerced to student.", 0, "Role-based access: "),
    ("HttpOnly + SameSite=Lax cookies; Jinja autoescaping (XSS); debug mode off; CGPA clamped 0–10 server-side.", 0, "Sessions & input: "),
], size=19, gap=13)

# ---------------------------------------------------------------- 13 Limitations + future
s = slide("Limitations & Future Scope", "Stated plainly — these are the viva answers too")
card(s, 0.7, 1.85, 6.0, 4.7, "Limitations", [
    "• AI is rule-based heuristics — guidance, not a guarantee",
    "• Synonym map is small — not every skill short form is covered",
    "• No PDF resume upload (paste-text only), no email alerts",
    "• Company self-registration without TPO approval; CGPA self-reported",
    "• Production DB is Supabase blob-sync (last-writer-wins, demo scale) — not for heavy concurrent writes",
], bsize=16)
card(s, 6.95, 1.85, 5.7, 4.7, "Future Scope", [
    "• PDF resume upload + parsing, same ATS scoring reused",
    "• Larger skill taxonomy / synonym coverage",
    "• Company approval flow; email/WhatsApp notifications",
    "• Switch db_layer.py to Turso/libSQL (code ready — env vars only) or PostgreSQL at scale; TPO report export (CSV/PDF), placement charts",
    "• TF-IDF semantic matching if labelled data becomes available",
], bsize=16)

# ---------------------------------------------------------------- 14 Thank you
s = slide()
tb = s.shapes.add_textbox(Inches(0.9), Inches(1.6), Inches(11.5), Inches(2.2))
tf = tb.text_frame; tf.word_wrap = True
p = tf.paragraphs[0]; p.space_after = Pt(16)
r = p.add_run(); r.text = "Thank You"
r.font.name = FONT; r.font.size = Pt(54); r.font.bold = True; r.font.color.rgb = INK
p = tf.add_paragraph()
r = p.add_run()
r.text = "Questions are welcome — especially on the scoring formulas and security checks; every number in this system can be explained."
r.font.name = FONT; r.font.size = Pt(20); r.font.color.rgb = MUTED
card(s, 0.9, 4.3, 7.4, 2.2, "Presented by", [
    "[Student Name]  ·  Roll No. [Roll No.]",
    "[College Name]",
    "Guide: [Guide Name]",
], hsize=19, bsize=18)
card(s, 8.7, 4.3, 3.75, 2.2, "Live demo", [
    "ai-placement-career-system.vercel.app",
    "Student → ATS → apply",
    "Company shortlist · TPO totals",
], hsize=19, bsize=15)

prs.save(OUT)
print(f"Saved {OUT}: {len(prs.slides.__iter__.__self__._sldIdLst)} slides, "
      f"screenshots embedded: {len(SHOTS[:4])} of {len(SHOTS)} found")
