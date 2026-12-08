"""Rule-based AI helpers. No external API key required."""
import re

def parse_skills(text):
    if not text:
        return []
    parts = re.split(r"[,;|/]", str(text))
    out = []
    for p in parts:
        s = p.strip().lower()
        if s and s not in out:
            out.append(s)
    return out

def match_percent(student_skills, required_skills):
    req = parse_skills(required_skills) if isinstance(required_skills, str) else [s.lower() for s in (required_skills or [])]
    stu = parse_skills(student_skills) if isinstance(student_skills, str) else [s.lower() for s in (student_skills or [])]
    if not req:
        return 100
    matched = [s for s in req if any(s in x or x in s for x in stu)]
    return round(len(matched) / len(req) * 100)

def skill_gap(student_skills, required_skills):
    req = parse_skills(required_skills) if isinstance(required_skills, str) else [s.lower() for s in (required_skills or [])]
    stu = parse_skills(student_skills) if isinstance(student_skills, str) else [s.lower() for s in (student_skills or [])]
    missing = [s for s in req if not any(s in x or x in s for x in stu)]
    matched = [s for s in req if s not in missing]
    return matched, missing

ROADMAP = {
    "python": "Practice Python basics + OOP, then build 2 small projects (API / automation) and add them to GitHub.",
    "sql": "Learn SELECT/JOIN/GROUP BY, practise 30 queries on HackerRank/LeetCode SQL, connect SQL to a Python project.",
    "flask": "Build a Flask CRUD app with auth and SQLite, then deploy it locally and document it in README.",
    "django": "Follow Django tutorial, build a blog/CRUD app with models, views and templates.",
    "javascript": "Cover JS fundamentals, DOM and fetch(), then rebuild one page with dynamic data.",
    "react": "Learn components, props, state and hooks; build a small dashboard consuming a Flask API.",
    "html": "Practise semantic HTML and forms; rebuild 2 pages from screenshots.",
    "css": "Learn flexbox/grid and responsive layout; clone 2 simple layouts.",
    "java": "Cover Java OOP and collections, solve 30 DSA problems in Java.",
    "mongodb": "Learn CRUD, aggregation and indexing; use MongoDB Atlas in one project.",
    "git": "Practise git init/add/commit/branch/merge and keep daily commits on GitHub.",
    "docker": "Containerise one existing Flask app with a Dockerfile and docker-compose.",
    "machine learning": "Revise Python + pandas, do a scikit-learn classification project end-to-end.",
    "data structures": "Revise arrays, linked lists, trees and sorting; solve 2 problems daily for 3 weeks.",
    "communication": "Practise self-introduction and STAR answers aloud; record 5 mock answers.",
    "aptitude": "Practise quant, reasoning and verbal sets daily (30 min) with timed mocks weekly.",
    "api": "Learn REST concepts, build and test APIs with Flask + Postman/curl.",
    "rest api": "Learn REST concepts, build and test APIs with Flask + Postman/curl.",
}

def roadmap_for(missing):
    return {s: ROADMAP.get(s, f"Study fundamentals of {s.title()}, do a guided tutorial, then build one small project using {s.title()} and add it to your resume.") for s in missing}

SECTIONS = {
    "education": ["education", "bca", "b.tech", "btech", "degree", "college", "university"],
    "skills": ["skills", "technologies", "tech stack"],
    "projects": ["project", "projects", "built", "developed"],
    "experience": ["experience", "internship", "intern", "work experience"],
    "contact": ["@", "phone", "email", "github", "linkedin"],
}
ACTION_VERBS = ["built", "developed", "created", "designed", "implemented", "automated", "improved", "led"]

def ats_score(resume_text, required_skills):
    text = (resume_text or "").lower()
    req = parse_skills(required_skills) if isinstance(required_skills, str) else [s.lower() for s in (required_skills or [])]
    suggestions = []
    if not text.strip():
        return 0, ["Add your resume text in your profile first — no resume content was found."]
    # Skills: 60 points
    if req:
        matched = [s for s in req if s in text]
        missing = [s for s in req if s not in text]
        skill_pts = round(len(matched) / len(req) * 60) if req else 60
        if missing:
            suggestions.append(f"Add these required skills to your resume (if you know them): {', '.join(missing)}.")
    else:
        skill_pts, missing = 60, []
    # Sections: 25 points (5 each)
    section_pts = 0
    for name, kws in SECTIONS.items():
        if any(k in text for k in kws):
            section_pts += 5
        else:
            suggestions.append(f"Add a clear '{name}' section/keyword to your resume.")
    # Length + action verbs: 15 points
    words = len(text.split())
    length_pts = 10 if 150 <= words <= 800 else (6 if 80 <= words < 150 else (3 if words >= 30 else 0))
    if length_pts < 10:
        suggestions.append("Aim for a fuller resume (roughly 150-500 words) with project details and results.")
    verbs = [v for v in ACTION_VERBS if v in text]
    verb_pts = min(5, len(verbs))
    if verb_pts < 3:
        suggestions.append("Use action verbs like built, developed, implemented and automated to describe projects.")
    score = max(0, min(100, skill_pts + section_pts + length_pts + verb_pts))
    if not suggestions:
        suggestions.append("Resume covers the required skills and key sections well. Tailor the top summary to this role.")
    return score, suggestions

QUESTION_BANK = {
    "python": ["Explain Python lists vs tuples with an example.", "What is a decorator in Python and where have you used one?", "How does exception handling work in Python?"],
    "sql": ["Write a query to find the second highest salary from a table.", "Explain JOIN types with examples.", "What is normalisation and why does it matter?"],
    "flask": ["How does Flask routing work?", "How would you structure a Flask app with login and a database?"],
    "javascript": ["Explain var, let and const.", "What is event delegation in JavaScript?"],
    "react": ["What are hooks in React? Explain useState and useEffect.", "How does React re-render a component?"],
    "java": ["Explain OOP pillars with a Java example.", "What is the difference between ArrayList and LinkedList?"],
    "mongodb": ["When would you choose MongoDB over SQL?", "Explain aggregation pipeline in MongoDB."],
    "git": ["Explain your Git workflow for a team project.", "How do you resolve a merge conflict?"],
    "docker": ["What is a Docker image vs a container?", "Write the steps to containerise a Flask app."],
    "machine learning": ["Explain overfitting and how to reduce it.", "Difference between classification and regression?"],
    "data structures": ["Explain time complexity of binary search.", "When would you use a hash map?"],
    "html": ["What is semantic HTML and why does it matter?"],
    "css": ["Explain flexbox vs grid with a use case for each."],
    "api": ["What makes an API RESTful?", "Explain HTTP status codes you commonly use."],
    "rest api": ["What makes an API RESTful?", "Explain HTTP status codes you commonly use."],
}
GENERIC_QS = [
    "Tell me about yourself and the project you are most proud of.",
    "Describe a difficult bug you faced and how you fixed it.",
    "How do you learn a new technology quickly? Give an example.",
    "Why should we hire you for this role?",
    "Where do you see yourself in two years, and what are you doing now to get there?",
]

def mock_interview(required_skills, n=5):
    req = parse_skills(required_skills) if isinstance(required_skills, str) else [s.lower() for s in (required_skills or [])]
    qs = []
    for s in req:
        for q in QUESTION_BANK.get(s, []):
            if q not in qs:
                qs.append(q)
            if len(qs) >= n:
                return qs[:n]
    for q in GENERIC_QS:
        if len(qs) >= n:
            break
        if q not in qs:
            qs.append(q)
    return qs[:n]

def eligibility(student_cgpa, student_skills, job):
    """job: dict with eligibility_cgpa and required_skills. Returns (bool, reasons list)."""
    reasons = []
    try:
        cgpa = float(student_cgpa or 0)
    except (TypeError, ValueError):
        cgpa = 0
    min_cgpa = float(job.get("eligibility_cgpa") or 0)
    cgpa_ok = cgpa >= min_cgpa
    if not cgpa_ok:
        reasons.append(f"CGPA {cgpa} is below the required {min_cgpa}.")
    pct = match_percent(student_skills, job.get("required_skills", ""))
    req = parse_skills(job.get("required_skills", ""))
    skills_ok = (pct >= 30) if req else True
    if req and not skills_ok:
        reasons.append(f"Skill match is only {pct}% — at least 30% of required skills needed to apply.")
    if cgpa_ok and skills_ok:
        reasons.append(f"Eligible: CGPA ok and skill match {pct}%.")
    return (cgpa_ok and skills_ok), reasons
