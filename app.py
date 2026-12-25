import os, secrets, sqlite3
from datetime import date
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash, g, abort
from werkzeug.security import generate_password_hash, check_password_hash
from ai import match_percent, skill_gap, roadmap_for, ats_score, mock_interview, eligibility
from db_layer import connect as db_connect

BASE = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__)
# SECRET_KEY comes from the environment in any real deployment. The fallback
# below is a clearly-marked DEV-ONLY value so the app runs locally out of the box.
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-change-me")
# On Vercel the filesystem is read-only except /tmp, so the demo SQLite DB
# lives there and re-seeds on every cold start (data is NOT persistent).
# Locally (and anywhere DATABASE is set explicitly) behaviour is unchanged.
_default_db = "/tmp/placement.db" if os.environ.get("VERCEL") else os.path.join(BASE, "placement.db")
app.config["DATABASE"] = os.environ.get("DATABASE", _default_db)
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

@app.before_request
def csrf_protect():
    """Simple session-token CSRF protection for every POST form."""
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_hex(16)
    if request.method == "POST":
        sent = request.form.get("csrf_token") or request.headers.get("X-CSRF-Token")
        if not sent or not secrets.compare_digest(sent, session["csrf_token"]):
            abort(400)

def _cgpa(form):
    """Parse a CGPA form field safely: invalid input -> 0, clamped to 0..10."""
    try:
        return max(0.0, min(10.0, float(form.get("cgpa") or form.get("eligibility_cgpa") or 0)))
    except (TypeError, ValueError):
        return 0.0

def job_expired(deadline):
    """True only if deadline is a valid ISO date (YYYY-MM-DD) before today.

    The deadline day itself is still open. An empty or malformed deadline
    (legacy/free-text rows) is treated as no deadline rather than crashing
    or silently closing the drive.
    """
    try:
        return date.fromisoformat(str(deadline or "").strip()[:10]) < date.today()
    except ValueError:
        return False

def get_db():
    if "db" not in g:
        g.db = db_connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys=ON")
    return g.db

@app.teardown_appcontext
def close_db(e=None):
    db = g.pop("db", None)
    if db: db.close()

def init_db():
    db = db_connect(app.config["DATABASE"])
    db.executescript("""
    CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL, role TEXT NOT NULL, name TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS student_profiles(user_id INTEGER PRIMARY KEY REFERENCES users(id), roll TEXT, dept TEXT, year TEXT, cgpa REAL DEFAULT 0, skills TEXT DEFAULT '', resume_text TEXT DEFAULT '');
    CREATE TABLE IF NOT EXISTS company_profiles(user_id INTEGER PRIMARY KEY REFERENCES users(id), company_name TEXT, website TEXT DEFAULT '', about TEXT DEFAULT '');
    CREATE TABLE IF NOT EXISTS jobs(id INTEGER PRIMARY KEY AUTOINCREMENT, company_user_id INTEGER NOT NULL REFERENCES users(id), title TEXT NOT NULL, role TEXT DEFAULT '', description TEXT DEFAULT '', ctc TEXT DEFAULT '', eligibility_cgpa REAL DEFAULT 0, required_skills TEXT DEFAULT '', deadline TEXT DEFAULT '', created_at TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS applications(id INTEGER PRIMARY KEY AUTOINCREMENT, student_user_id INTEGER NOT NULL REFERENCES users(id), job_id INTEGER NOT NULL REFERENCES jobs(id), status TEXT DEFAULT 'Applied', ats_score INTEGER, applied_at TEXT DEFAULT CURRENT_TIMESTAMP, UNIQUE(student_user_id, job_id));
    """)
    db.commit()
    if not db.execute("SELECT 1 FROM users WHERE email='admin@placement.local'").fetchone():
        seed(db)
    db.close()

def _user(db, email, pw, role, name):
    cur = db.execute("INSERT INTO users(email,password_hash,role,name) VALUES(?,?,?,?)",
                     (email, generate_password_hash(pw), role, name))
    return cur.lastrowid

def seed(db):
    _user(db, "admin@placement.local", "admin123", "admin", "TPO Admin")
    companies = [
        ("tech@technova.local", "TechNova Solutions", "https://technova.example.com", "Product and services company hiring Python developers."),
        ("hr@dataworks.local", "DataWorks India", "https://dataworks.example.com", "Data and analytics company."),
        ("hr@cloudserve.local", "CloudServe", "https://cloudserve.example.com", "Cloud and DevOps services."),
    ]
    cids = []
    for email, cname, web, about in companies:
        uid = _user(db, email, "company123", "company", cname)
        db.execute("INSERT INTO company_profiles VALUES(?,?,?,?)", (uid, cname, web, about))
        cids.append(uid)
    jobs = [
        (cids[0], "Python Developer Trainee", "Backend Developer", "Build Flask APIs and automation tools.", "4.5 LPA", 7.0, "Python, Flask, SQL, Git", "2027-01-31"),
        (cids[0], "Frontend Developer Intern", "Frontend Developer", "Build responsive web pages.", "3.0 LPA", 6.5, "HTML, CSS, JavaScript, React", "2027-01-20"),
        (cids[1], "Data Analyst Trainee", "Data Analyst", "Work with SQL, Python and dashboards.", "5.0 LPA", 7.5, "Python, SQL, Machine Learning", "2027-02-10"),
        (cids[2], "DevOps Intern", "DevOps", "CI/CD, Docker and cloud deployments.", "4.0 LPA", 6.0, "Docker, Git, API, Python", "2027-02-01"),
        (cids[1], "Full Stack Developer", "Full Stack Developer", "Flask + JavaScript product work.", "6.0 LPA", 7.0, "Python, JavaScript, SQL, Flask, Git", "2027-02-15"),
    ]
    job_ids = []
    for j in jobs:
        cur = db.execute("INSERT INTO jobs(company_user_id,title,role,description,ctc,eligibility_cgpa,required_skills,deadline) VALUES(?,?,?,?,?,?,?,?)", j)
        job_ids.append(cur.lastrowid)
    students = [
        ("rahul@student.local", "Rahul Sharma", "BCA-101", "BCA", "3rd Year", 8.1, "Python, Flask, SQL, Git, HTML, CSS",
         "Rahul Sharma\nEmail: rahul@student.local | GitHub: github.com/rahul\nEducation: BCA, BCET Durgapur\nSkills: Python, Flask, SQL, Git, HTML, CSS\nProjects: Built a billing app with Flask and SQLite. Developed a Telegram bot and automated reports.\nExperience: Internship project work, developed and implemented automation scripts."),
        ("priya@student.local", "Priya Singh", "BCA-102", "BCA", "3rd Year", 7.6, "Python, SQL, JavaScript, React",
         "Priya Singh\nEmail: priya@student.local | GitHub: github.com/priya\nEducation: BCA\nSkills: Python, SQL, JavaScript, React\nProjects: Created a dashboard in React, built REST API in Python.\nExperience: Intern, implemented frontend features."),
        ("amit@student.local", "Amit Kumar", "BCA-103", "BCA", "3rd Year", 6.2, "HTML, CSS, JavaScript",
         "Amit Kumar\nEmail: amit@student.local\nEducation: BCA\nSkills: HTML, CSS, JavaScript\nProjects: Created portfolio website."),
    ]
    student_ids = {}
    for email, name, roll, dept, year, cgpa, skills, resume in students:
        uid = _user(db, email, "student123", "student", name)
        db.execute("INSERT INTO student_profiles VALUES(?,?,?,?,?,?,?)", (uid, roll, dept, year, cgpa, skills, resume))
        student_ids[email] = (uid, resume)
    # A few applications so company/admin screens are not empty on first run.
    # Every seeded application satisfies that job's CGPA + skill eligibility,
    # and its ATS score is computed by the same ats_score() used live.
    # (Rahul -> job 1 is deliberately left open for the live demo apply flow.)
    seeded_applications = [
        ("priya@student.local", 0, "Applied"),     # Python Developer Trainee
        ("priya@student.local", 1, "Applied"),     # Frontend Developer Intern
        ("rahul@student.local", 3, "Shortlisted"), # DevOps Intern
        ("priya@student.local", 4, "Placed"),      # Full Stack Developer
    ]
    for email, job_index, status in seeded_applications:
        uid, resume = student_ids[email]
        score, _ = ats_score(resume, jobs[job_index][6])
        db.execute("INSERT INTO applications(student_user_id,job_id,status,ats_score) VALUES(?,?,?,?)",
                   (uid, job_ids[job_index], status, score))
    db.commit()

def current_user():
    uid = session.get("user_id")
    if not uid: return None
    return get_db().execute("SELECT * FROM users WHERE id=?", (uid,)).fetchone()

def login_required(role=None):
    def deco(f):
        @wraps(f)
        def wrap(*a, **kw):
            u = current_user()
            if not u:
                flash("Please log in first.", "error"); return redirect(url_for("login"))
            if role and u["role"] != role and u["role"] != "admin":
                abort(403)
            return f(*a, **kw)
        return wrap
    return deco

@app.context_processor
def ctx(): return {"user": current_user(), "csrf_token": session.get("csrf_token", "")}

@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404

@app.route("/")
def index():
    db = get_db()
    stats = {
        "jobs": db.execute("SELECT COUNT(*) c FROM jobs").fetchone()["c"],
        "companies": db.execute("SELECT COUNT(*) c FROM users WHERE role='company'").fetchone()["c"],
        "students": db.execute("SELECT COUNT(*) c FROM users WHERE role='student'").fetchone()["c"],
    }
    rows = db.execute("SELECT j.*, cp.company_name FROM jobs j LEFT JOIN company_profiles cp ON cp.user_id=j.company_user_id ORDER BY j.id DESC LIMIT 5").fetchall()
    jobs = [dict(j, expired=job_expired(j["deadline"])) for j in rows]
    return render_template("index.html", stats=stats, jobs=jobs)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form.get("email","").strip().lower(); pw = request.form.get("password","")
        name = request.form.get("name","").strip(); role = request.form.get("role","student")
        if role not in ("student","company"): role = "student"
        if not email or not pw or not name:
            flash("All fields are required.", "error")
        elif len(pw) < 6:
            flash("Password must be at least 6 characters.", "error")
        else:
            db = get_db()
            try:
                uid = _user(db, email, pw, role, name); db.commit()
            except sqlite3.IntegrityError:
                flash("Email already registered.", "error"); return render_template("register.html")
            if role == "student":
                db.execute("INSERT INTO student_profiles(user_id,roll,dept,year,cgpa,skills,resume_text) VALUES(?,?,?,?,?,?,?)",
                           (uid, request.form.get("roll",""), request.form.get("dept",""), request.form.get("year",""), _cgpa(request.form), request.form.get("skills",""), ""))
            else:
                db.execute("INSERT INTO company_profiles VALUES(?,?,?,?)", (uid, request.form.get("company_name") or name, "", ""))
            db.commit(); session["user_id"] = uid; flash("Account created.", "ok"); return redirect(url_for("dashboard"))
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email","").strip().lower(); pw = request.form.get("password","")
        u = get_db().execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()
        if u and check_password_hash(u["password_hash"], pw):
            session["user_id"] = u["id"]; return redirect(url_for("dashboard"))
        flash("Invalid email or password.", "error")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear(); return redirect(url_for("index"))

@app.route("/dashboard")
@login_required()
def dashboard():
    u = current_user(); db = get_db()
    if u["role"] == "admin":
        stats = {k: db.execute(q).fetchone()["c"] for k, q in {
            "students": "SELECT COUNT(*) c FROM users WHERE role='student'",
            "companies": "SELECT COUNT(*) c FROM users WHERE role='company'",
            "jobs": "SELECT COUNT(*) c FROM jobs",
            "applications": "SELECT COUNT(*) c FROM applications",
            "placed": "SELECT COUNT(*) c FROM applications WHERE status='Placed'",
        }.items()}
        recent = db.execute("SELECT a.*, u.name student_name, j.title FROM applications a JOIN users u ON u.id=a.student_user_id JOIN jobs j ON j.id=a.job_id ORDER BY a.id DESC LIMIT 10").fetchall()
        return render_template("dashboard_admin.html", stats=stats, recent=recent)
    if u["role"] == "company":
        rows = db.execute("SELECT j.*, (SELECT COUNT(*) FROM applications a WHERE a.job_id=j.id) app_count FROM jobs j WHERE j.company_user_id=? ORDER BY j.id DESC", (u["id"],)).fetchall()
        jobs = [dict(j, expired=job_expired(j["deadline"])) for j in rows]
        return render_template("dashboard_company.html", jobs=jobs)
    profile = db.execute("SELECT * FROM student_profiles WHERE user_id=?", (u["id"],)).fetchone()
    apps = db.execute("SELECT a.*, j.title, cp.company_name FROM applications a JOIN jobs j ON j.id=a.job_id LEFT JOIN company_profiles cp ON cp.user_id=j.company_user_id WHERE a.student_user_id=? ORDER BY a.id DESC", (u["id"],)).fetchall()
    recs = recommended_jobs(u["id"])
    return render_template("dashboard_student.html", profile=profile, apps=apps, recs=recs)

def get_profile(uid):
    return get_db().execute("SELECT * FROM student_profiles WHERE user_id=?", (uid,)).fetchone()

def recommended_jobs(uid):
    p = get_profile(uid); db = get_db()
    jobs = db.execute("SELECT j.*, cp.company_name FROM jobs j LEFT JOIN company_profiles cp ON cp.user_id=j.company_user_id").fetchall()
    out = []
    for j in jobs:
        d = dict(j); d["match"] = match_percent(p["skills"] if p else "", j["required_skills"])
        d["expired"] = job_expired(j["deadline"]); out.append(d)
    # Open drives first (best match first); expired drives sink to the bottom.
    return sorted(out, key=lambda x: (x["expired"], -x["match"]))

@app.route("/profile", methods=["GET", "POST"])
@login_required("student")
def profile():
    u = current_user(); db = get_db()
    if get_profile(u["id"]) is None and u["role"] == "student":
        db.execute("INSERT INTO student_profiles(user_id) VALUES(?)", (u["id"],)); db.commit()
    if request.method == "POST":
        db.execute("UPDATE student_profiles SET roll=?,dept=?,year=?,cgpa=?,skills=?,resume_text=? WHERE user_id=?",
                   (request.form.get("roll",""), request.form.get("dept",""), request.form.get("year",""), _cgpa(request.form), request.form.get("skills",""), request.form.get("resume_text",""), u["id"]))
        db.execute("UPDATE users SET name=? WHERE id=?", (request.form.get("name", u["name"]), u["id"])); db.commit()
        flash("Profile saved.", "ok"); return redirect(url_for("profile"))
    return render_template("profile.html", profile=get_profile(u["id"]))

@app.route("/jobs")
def jobs():
    u = current_user(); db = get_db()
    rows = db.execute("SELECT j.*, cp.company_name FROM jobs j LEFT JOIN company_profiles cp ON cp.user_id=j.company_user_id ORDER BY j.id DESC").fetchall()
    enriched = []
    p = get_profile(u["id"]) if u and u["role"] == "student" else None
    for j in rows:
        d = dict(j)
        d["match"] = match_percent(p["skills"], j["required_skills"]) if p else None
        d["expired"] = job_expired(j["deadline"])
        enriched.append(d)
    if p: enriched.sort(key=lambda x: (x["expired"], -x["match"]))
    return render_template("jobs.html", jobs=enriched)

@app.route("/jobs/<int:job_id>")
def job_detail(job_id):
    db = get_db()
    j = db.execute("SELECT j.*, cp.company_name, cp.about FROM jobs j LEFT JOIN company_profiles cp ON cp.user_id=j.company_user_id WHERE j.id=?", (job_id,)).fetchone()
    if not j: abort(404)
    u = current_user(); info = {}
    if u and u["role"] == "student":
        p = get_profile(u["id"]) or {"skills": "", "resume_text": "", "cgpa": 0}
        info["match"] = match_percent(p["skills"], j["required_skills"])
        matched, missing = skill_gap(p["skills"], j["required_skills"])
        info["matched"], info["missing"] = matched, missing
        info["roadmap"] = roadmap_for(missing)
        info["ats"], info["ats_suggestions"] = ats_score(p["resume_text"], j["required_skills"])
        info["eligible"], info["elig_reasons"] = eligibility(p["cgpa"], p["skills"], dict(j))
        info["applied"] = db.execute("SELECT * FROM applications WHERE student_user_id=? AND job_id=?", (u["id"], job_id)).fetchone()
    return render_template("job_detail.html", job=j, info=info, expired=job_expired(j["deadline"]))

@app.route("/jobs/new", methods=["GET", "POST"])
@login_required("company")
def job_new():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        if not title:
            flash("Job title is required.", "error"); return render_template("job_new.html")
        db = get_db()
        db.execute("INSERT INTO jobs(company_user_id,title,role,description,ctc,eligibility_cgpa,required_skills,deadline) VALUES(?,?,?,?,?,?,?,?)",
                   (current_user()["id"], title, request.form.get("role",""), request.form.get("description",""), request.form.get("ctc",""), _cgpa(request.form), request.form.get("required_skills",""), request.form.get("deadline","")))
        db.commit(); flash("Job posted.", "ok"); return redirect(url_for("dashboard"))
    return render_template("job_new.html")

@app.route("/jobs/<int:job_id>/apply", methods=["POST"])
@login_required("student")
def apply_job(job_id):
    db = get_db(); u = current_user()
    j = db.execute("SELECT * FROM jobs WHERE id=?", (job_id,)).fetchone()
    if not j: abort(404)
    if job_expired(j["deadline"]):
        flash(f"Applications closed — the deadline ({j['deadline']}) for this drive has passed.", "error")
        return redirect(url_for("job_detail", job_id=job_id))
    p = get_profile(u["id"]) or {"skills": "", "resume_text": "", "cgpa": 0}
    eligible, reasons = eligibility(p["cgpa"], p["skills"], dict(j))
    if not eligible:
        flash("Not eligible: " + " ".join(reasons), "error"); return redirect(url_for("job_detail", job_id=job_id))
    score, _ = ats_score(p["resume_text"], j["required_skills"])
    try:
        db.execute("INSERT INTO applications(student_user_id,job_id,status,ats_score) VALUES(?,?, 'Applied', ?)", (u["id"], job_id, score)); db.commit()
        flash(f"Applied successfully. Your ATS score for this job: {score}/100.", "ok")
    except sqlite3.IntegrityError:
        flash("You have already applied to this job.", "error")
    return redirect(url_for("my_applications"))

@app.route("/my-applications")
@login_required("student")
def my_applications():
    apps = get_db().execute("SELECT a.*, j.title, j.ctc, cp.company_name FROM applications a JOIN jobs j ON j.id=a.job_id LEFT JOIN company_profiles cp ON cp.user_id=j.company_user_id WHERE a.student_user_id=? ORDER BY a.id DESC", (current_user()["id"],)).fetchall()
    return render_template("my_applications.html", apps=apps)

@app.route("/jobs/<int:job_id>/applicants")
@login_required("company")
def applicants(job_id):
    db = get_db(); u = current_user()
    j = db.execute("SELECT * FROM jobs WHERE id=?", (job_id,)).fetchone()
    if not j: abort(404)
    if u["role"] != "admin" and j["company_user_id"] != u["id"]: abort(403)
    apps = db.execute("SELECT a.*, u.name student_name, u.email, sp.cgpa, sp.skills, sp.dept, sp.roll FROM applications a JOIN users u ON u.id=a.student_user_id LEFT JOIN student_profiles sp ON sp.user_id=u.id WHERE a.job_id=? ORDER BY a.ats_score DESC", (job_id,)).fetchall()
    return render_template("applicants.html", job=j, apps=apps)

@app.route("/applications/<int:app_id>/status", methods=["POST"])
@login_required("company")
def update_status(app_id):
    status = request.form.get("status")
    if status not in ("Applied", "Shortlisted", "Rejected", "Placed"): abort(400)
    db = get_db(); u = current_user()
    row = db.execute("SELECT j.company_user_id FROM applications a JOIN jobs j ON j.id=a.job_id WHERE a.id=?", (app_id,)).fetchone()
    if not row: abort(404)
    # Ownership check: a company may only change statuses for its OWN jobs (admin excepted).
    if u["role"] != "admin" and row["company_user_id"] != u["id"]: abort(403)
    db.execute("UPDATE applications SET status=? WHERE id=?", (status, app_id)); db.commit()
    flash("Status updated.", "ok"); return redirect(request.referrer or url_for("dashboard"))

@app.route("/jobs/<int:job_id>/interview")
@login_required("student")
def interview(job_id):
    j = get_db().execute("SELECT * FROM jobs WHERE id=?", (job_id,)).fetchone()
    if not j: abort(404)
    return render_template("interview.html", job=j, questions=mock_interview(j["required_skills"]))

with app.app_context():
    init_db()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", 5000)), debug=False)
