# SYNOPSIS

## AI Powered Placement & Career Management System

### A Rule-Based Expert System for Campus Placement

---

**Submitted by:** [Student Name]
**Roll No.:** [Roll No.]
**Department:** [Department]
**College:** [College Name]
**Guide:** [Guide Name]
**Academic Year:** [Academic Year]
**Course:** Bachelor of Computer Applications (BCA) — Final Year Project

---

## 1. Introduction

Campus placement is one of the most important activities of a college, yet in many institutions it is still managed through notice boards, spreadsheets, messaging groups and manual shortlisting. Students often do not know which drives they are eligible for, how well their skills match a company's requirements, or why their resume was rejected. Companies, in turn, receive a large number of applications with no uniform way to compare them, and the Training & Placement Officer (TPO) has no single place to see overall placement statistics.

The **AI Powered Placement & Career Management System** is a web-based application that brings students, companies and the TPO onto one platform. Students maintain a profile with their academic details, skills and resume text; companies post placement drives with eligibility criteria and required skills; and the TPO monitors overall activity. On top of this placement workflow, the system provides intelligent assistance — resume (ATS) scoring, job matching, skill-gap analysis with a learning roadmap, eligibility checking and mock-interview question generation.

## 2. Objective

The objectives of the project are:

1. To provide a single web platform where students, companies and the TPO can carry out the complete campus-placement workflow — registration, profile management, job posting, application, shortlisting and status tracking.
2. To help students understand, before applying, how well they match a job, whether they are eligible for it, and which skills they are missing.
3. To give students an indicative resume (ATS) score with concrete, actionable suggestions for improvement.
4. To help companies compare applicants in a uniform, sorted order instead of reading every application manually.
5. To give the TPO a simple dashboard of placement statistics — students, companies, drives, applications and placed students.
6. To build the system using open-source, freely available technology so that it can run on an ordinary college computer or a low-cost server without licence or API costs.

## 3. Scope

The system covers the following scope:

- **Three user roles** — Student, Company and TPO/Admin — each with its own dashboard and permissions.
- **Student module:** registration and login, profile (roll number, department, year, CGPA, skills and pasted resume text), personalised job recommendations ranked by skill match, job browsing, job detail with match percentage, ATS score, skill gap and roadmap, applying to eligible jobs before the drive deadline (expired drives are closed automatically), tracking application status, and mock-interview questions for a job.
- **Company module:** registration and login, posting placement drives (title, role, description, CTC, minimum CGPA, required skills, deadline), viewing applicants for its own jobs sorted by ATS score, and updating application status (Applied, Shortlisted, Rejected, Placed).
- **TPO/Admin module:** overall statistics and a list of recent applications.
- **Intelligent assistance module:** rule-based scoring and guidance described in Section 6.

The following are **outside the present scope** and are listed as future scope in the project report: resume file (PDF) upload and parsing, email or messaging notifications, company verification/approval by the TPO, online tests, and integration with external job portals. The resume in the present system is entered as pasted plain text in the student profile.

## 4. Existing System and Its Limitations

In the existing manual system, drive information is circulated through notices and messages, students submit resumes in different formats, eligibility is checked manually, and shortlisting depends on individual judgement. This leads to missed deadlines and drives, ineligible applications that waste everyone's time, no feedback to students on why they were not shortlisted, no skill guidance, and no consolidated placement record for the TPO. The proposed system addresses each of these points through structured data, automatic eligibility checking and transparent scoring.

## 5. Proposed System — Modules

| Module | Description |
|---|---|
| Authentication & Roles | Registration, login and logout with hashed passwords and session cookies; three roles (student, company, admin) with role-based access control. |
| Student Profile | Roll, department, year, CGPA, comma-separated skills and pasted resume text, editable by the student. |
| Job / Drive Management | Companies post drives with CTC, minimum CGPA, required skills and deadline; all users can browse drives. |
| Application Management | Eligible students apply once per job (duplicates are blocked); companies update status; students track status. |
| Intelligent Assistance (`ai.py`) | ATS resume score, job match percentage, skill-gap analysis, learning roadmap, eligibility check and mock-interview questions — all rule-based. |
| TPO Dashboard | Counts of students, companies, drives, applications and placed students, plus recent applications. |

## 6. About the "AI" in This Project — Honest Description

The intelligence in this project is a **rule-based expert system**, which is a classical branch of Artificial Intelligence. It is important to state clearly what it is and what it is not:

- **It is:** a set of transparent, hand-designed rules and weighted heuristics, implemented as pure Python functions in a separate module (`ai.py`). Every score can be explained — for example, the ATS resume score is made of required-skill coverage (60 points), presence of standard resume sections such as education, skills, projects, experience and contact (25 points), and resume length plus action verbs (15 points). Job matching is the percentage of required skills present in the student's skill list, compared as exact whole tokens with a small synonym table (so JavaScript does not count as Java, but JS counts as JavaScript), and the ATS score caps keyword-stuffed resumes that merely repeat the right words. Eligibility requires the student's CGPA to meet the company's minimum and at least 30% skill match. Skill-gap analysis lists matched and missing skills and attaches a predefined learning roadmap for each missing skill. Mock-interview questions are selected from a curated question bank according to the job's required skills, supplemented by general HR questions.
- **It is not:** there is **no trained machine-learning model**, **no training data**, and **no large language model (LLM)** or external AI API in this system. Nothing is learned from data; the weights and rules were designed by the developer and are fixed in code.

This design was chosen deliberately. A rule-based expert system is explainable (a student can be told exactly why a score is low and what to fix), works completely offline, costs nothing to run, needs no API key, and behaves predictably — properties that matter for a college placement cell. A trained model would need a large labelled dataset of resumes and hiring outcomes, which a single college does not have. Extending the system with statistical text-similarity methods or a trained model is identified as future scope.

## 7. Technology Stack

| Layer | Technology |
|---|---|
| Programming language | Python 3.12 |
| Web framework | Flask 3.1 (server-rendered pages with Jinja2 templates) |
| Database | SQLite (parameterised SQL queries, foreign keys enabled) |
| Frontend | HTML, plain CSS (single stylesheet, no build step) |
| Password security | Werkzeug password hashing |
| Testing | pytest — 23 automated tests |
| Serving | Flask development server locally; gunicorn for production deployment |

All dependencies are pinned in `requirements.txt` (Flask, Werkzeug, gunicorn, pytest). The database file is created and seeded with demo data automatically on first run.

## 8. Expected Outcome

At the end of the project, the college placement cell gets a working web application in which a student can register, complete a profile, see drives ranked by personal match, understand eligibility and skill gaps before applying, improve the resume using ATS suggestions, practise with mock-interview questions and track application status; a company can post drives and shortlist applicants from a uniformly sorted list; and the TPO can see placement statistics at a glance. The system is covered by automated tests for its main flows and security checks, and can be run locally for demonstration or deployed on a small server.

## 9. Conclusion

The AI Powered Placement & Career Management System digitises the campus-placement workflow and adds explainable, rule-based intelligent assistance where students need it most — knowing whether they are eligible, how well they match, what their resume lacks and what to learn next. Its honest expert-system design keeps it transparent, free to run and suitable for a college environment, with a clear path for future enhancement.

---

**Submitted by:** [Student Name] &nbsp;|&nbsp; **Roll No.:** [Roll No.] &nbsp;|&nbsp; **Department:** [Department]
**Guide:** [Guide Name] &nbsp;|&nbsp; **College:** [College Name] &nbsp;|&nbsp; **Academic Year:** [Academic Year]
