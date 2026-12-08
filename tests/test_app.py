import os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
os.environ["DATABASE"] = os.path.join(tempfile.mkdtemp(), "test.db")

import app as app_module
from ai import ats_score, match_percent, skill_gap, mock_interview, eligibility

app_module.app.config["TESTING"] = True
with app_module.app.app_context():
    app_module.init_db()

import pytest

@pytest.fixture()
def client():
    return app_module.app.test_client()

def csrf(client):
    client.get("/login")
    with client.session_transaction() as s:
        return s.get("csrf_token", "")

def login(client, email, pw):
    return client.post("/login", data={"email": email, "password": pw, "csrf_token": csrf(client)}, follow_redirects=True)

def post(client, path, data=None):
    d = dict(data or {}); d["csrf_token"] = csrf(client)
    return client.post(path, data=d, follow_redirects=True)

def test_home_and_login_page(client):
    assert client.get("/").status_code == 200
    assert client.get("/login").status_code == 200
    assert client.get("/jobs").status_code == 200

def test_admin_login_dashboard(client):
    r = login(client, "admin@placement.local", "admin123")
    assert b"TPO" in r.data or b"dashboard" in r.data.lower()

def test_wrong_password(client):
    r = login(client, "rahul@student.local", "wrong")
    assert b"Invalid" in r.data

def test_student_apply_flow(client):
    login(client, "rahul@student.local", "student123")
    # Job 1: Python Developer Trainee, CGPA 7.0, Rahul 8.1, skills match high
    r = post(client, "/jobs/1/apply")
    assert b"Applied successfully" in r.data
    r = client.get("/my-applications")
    assert b"Python Developer Trainee" in r.data
    # duplicate apply blocked gracefully
    r = post(client, "/jobs/1/apply")
    assert b"already applied" in r.data

def test_eligibility_blocks_low_cgpa(client):
    # Amit CGPA 6.2 vs Data Analyst min 7.5 (job 3)
    login(client, "amit@student.local", "student123")
    r = post(client, "/jobs/3/apply")
    assert b"Not eligible" in r.data

def test_company_shortlist_flow(client):
    # Rahul applied to job 1 in earlier DB state? Tests share DB; ensure an application exists
    login(client, "rahul@student.local", "student123")
    post(client, "/jobs/1/apply")
    client.get("/logout")
    login(client, "tech@technova.local", "company123")
    r = client.get("/jobs/1/applicants")
    assert r.status_code == 200
    assert b"Rahul Sharma" in r.data

def test_register_new_student(client):
    r = post(client, "/register", {"name": "Test User", "email": "test@student.local", "password": "test1234", "role": "student", "cgpa": "8.0", "skills": "Python, SQL"})
    assert r.status_code == 200

# --- Audit regression tests (added 2026-12-08) ---

def test_404_page(client):
    r = client.get("/definitely-not-a-page")
    assert r.status_code == 404
    assert b"404" in r.data

def test_protected_pages_redirect_when_logged_out(client):
    for path in ("/dashboard", "/profile", "/my-applications", "/jobs/new", "/jobs/1/applicants", "/jobs/1/interview"):
        r = client.get(path)
        assert r.status_code == 302 and "/login" in r.headers["Location"], path

def test_csrf_required_for_post(client):
    # POST without a CSRF token must be rejected
    r = client.post("/login", data={"email": "rahul@student.local", "password": "student123"})
    assert r.status_code == 400
    r = client.get("/dashboard")
    assert r.status_code == 302  # not logged in

def test_short_password_rejected(client):
    r = post(client, "/register", {"name": "Weak Pw", "email": "weakpw@student.local", "password": "123", "role": "student"})
    assert b"at least 6 characters" in r.data

def test_sql_injection_login_fails(client):
    r = login(client, "' OR '1'='1' --", "whatever")
    assert b"Invalid" in r.data

def test_company_cannot_change_other_companys_application_status(client):
    # Rahul applies to job 1 (TechNova)
    login(client, "rahul@student.local", "student123")
    post(client, "/jobs/1/apply")
    client.get("/logout")
    # DataWorks (a different company) tries to reject that application
    login(client, "hr@dataworks.local", "company123")
    with app_module.app.app_context():
        db = app_module.get_db()
        app_row = db.execute("SELECT a.id FROM applications a JOIN jobs j ON j.id=a.job_id WHERE j.company_user_id IN (SELECT id FROM users WHERE email='tech@technova.local') LIMIT 1").fetchone()
    assert app_row is not None
    r = client.post(f"/applications/{app_row['id']}/status", data={"status": "Rejected", "csrf_token": csrf(client)})
    assert r.status_code == 403
    # Owner company CAN update it
    client.get("/logout")
    login(client, "tech@technova.local", "company123")
    r = client.post(f"/applications/{app_row['id']}/status", data={"status": "Shortlisted", "csrf_token": csrf(client)}, follow_redirects=True)
    assert r.status_code == 200

def test_ats_score():
    good = "Name Email: a@b.com GitHub Education: BCA Skills: Python, Flask, SQL, Git Projects: Built and developed a Flask app, implemented APIs. Experience: Intern, automated reports. " + ("project work " * 40)
    score, sugg = ats_score(good, "Python, Flask, SQL, Git")
    assert score >= 60
    bad, _ = ats_score("hello", "Python, Flask, SQL")
    assert bad < score
    assert ats_score("", "Python")[0] == 0

def test_matching_and_gap():
    assert match_percent("Python, SQL, Git", "Python, SQL") == 100
    assert match_percent("Python", "Python, SQL") == 50
    matched, missing = skill_gap("Python", "Python, SQL, Flask")
    assert matched == ["python"] and missing == ["sql", "flask"]

def test_mock_interview():
    qs = mock_interview("Python, SQL")
    assert len(qs) == 5 and all(isinstance(q, str) and q for q in qs)

def test_eligibility_unit():
    ok, _ = eligibility(8.0, "Python, SQL, Git", {"eligibility_cgpa": 7.0, "required_skills": "Python, SQL"})
    assert ok is True
    no, reasons = eligibility(6.0, "Python", {"eligibility_cgpa": 7.5, "required_skills": "Python, SQL"})
    assert no is False and reasons
