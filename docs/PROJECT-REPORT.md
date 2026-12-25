# AI Powered Placement & Career Management System

## A Rule-Based Expert System for Campus Placement

---

### A Project Report Submitted in Partial Fulfilment of the Requirements for the Award of the Degree of

## Bachelor of Computer Applications (BCA)

---

**Submitted by**

**[Student Name]**
**Roll No.:** [Roll No.]

**Department:** [Department]
**[College Name]**
**Academic Year:** [Academic Year]

**Under the Guidance of**

**[Guide Name]**

---

> **Note on the title:** The word "AI" in the title of this project refers to a **rule-based expert system** — a classical branch of Artificial Intelligence in which human expertise is encoded as explicit rules and weighted heuristics. The system contains **no trained machine-learning model and no large language model (LLM)**. This is stated openly wherever the intelligent features are described in this report (see Sections 1.4, 6.5 and 9), because an explainable, offline, zero-cost design was a deliberate engineering choice for a college placement cell, not a limitation that needs to be hidden.

---

## Certificate

This is to certify that the project entitled **"AI Powered Placement & Career Management System"** is a bona fide work carried out by **[Student Name]**, Roll No. **[Roll No.]**, of the **[Department]** department, **[College Name]**, during the academic year **[Academic Year]**, in partial fulfilment of the requirements for the award of the degree of Bachelor of Computer Applications (BCA).

The work presented in this report has been carried out under my guidance and supervision. To the best of my knowledge, the work is original and has not been submitted elsewhere for the award of any other degree or diploma.

<br>

| | |
|---|---|
| **Guide:** [Guide Name] | **Head of Department:** [Department] |
| Signature: ____________________ | Signature: ____________________ |
| Date: ____________________ | Date: ____________________ |

<br>

**External Examiner:** ____________________ &nbsp;&nbsp; **Date:** ____________________

---

## Declaration

I, **[Student Name]**, Roll No. **[Roll No.]**, hereby declare that the project work entitled **"AI Powered Placement & Career Management System"**, submitted to **[College Name]** for the award of the degree of Bachelor of Computer Applications (BCA) in the academic year **[Academic Year]**, is my original work carried out under the guidance of **[Guide Name]**.

I further declare that the intelligent features of this system are rule-based heuristics designed and implemented by me; no trained machine-learning model or external AI service has been used or claimed. Sources of information and standard references used in this work are acknowledged in the bibliography.

<br>

**[Student Name]**
Roll No.: [Roll No.]
Date: ____________________
Place: ____________________

---

## Acknowledgement

I would like to express my sincere gratitude to my guide, **[Guide Name]**, for the guidance, encouragement and valuable suggestions given throughout the development of this project. The discussions during the design phase — particularly on keeping the intelligent features explainable and honest in scope — greatly improved the final system.

I am thankful to the Head of the **[Department]** department and to all the faculty members of **[College Name]** for providing the facilities and the academic environment needed to complete this work.

I also thank my friends and classmates who tested the application as students and company users and gave practical feedback on the screens and the scoring suggestions. Finally, I thank my family for their constant support during the final year of my BCA programme.

<br>

**[Student Name]**
Roll No.: [Roll No.]

---

## Abstract

Campus placement in many colleges is still coordinated through notice boards, spreadsheets and messaging groups. Students frequently do not know which drives they are eligible for, how well their skills match a company's requirements, or what is weak in their resume; companies receive applications in inconsistent formats with no uniform basis for comparison; and the Training & Placement Officer (TPO) has no consolidated view of placement activity.

This project, the **AI Powered Placement & Career Management System**, is a web application that brings the three participants of campus placement — students, companies and the TPO — onto a single platform. Students maintain a profile containing academic details, skills and resume text; companies post placement drives with eligibility criteria and required skills; and the TPO monitors overall statistics. Over this workflow the system provides intelligent assistance: an ATS-style resume score out of 100 with specific improvement suggestions, a job match percentage used to rank recommendations, skill-gap analysis with a per-skill learning roadmap, automatic eligibility checking (minimum CGPA plus at least 30% skill match), and mock-interview questions generated from a job's required skills.

The intelligence is implemented as a **rule-based expert system** — transparent, weighted heuristics written as pure Python functions in a dedicated module. There is no trained machine-learning model, no training data and no external AI/LLM API. This design was chosen because it is explainable to students, works offline, costs nothing to operate and behaves predictably, which suits a college placement cell that does not possess the large labelled dataset a trained model would require.

The system is built with Python and the Flask web framework, server-rendered Jinja2 templates with plain CSS, and an SQLite database accessed through parameterised SQL via a small database layer (`db_layer.py`). It is deployed live on Vercel (https://ai-placement-career-system.vercel.app), where production data persists through Supabase: the whole SQLite file is stored in a `placement_state` table with row-level security enabled and synced back, so data survives redeploys. A Turso/libSQL mode is implemented in the database layer and ready to activate, but is not currently active. Security measures include hashed passwords, session cookies with HttpOnly and SameSite attributes, CSRF tokens on every POST form, role-based access control and ownership checks so that a company can manage only its own applicants. The main flows, security properties and database-layer mode selection are verified by 26 automated tests written with pytest.

**Keywords:** campus placement, rule-based expert system, ATS resume scoring, job matching, skill-gap analysis, Flask, SQLite, Vercel, Supabase, web application.

---

## Table of Contents

1. Introduction
   - 1.1 Background
   - 1.2 Problem Statement
   - 1.3 Objectives
   - 1.4 What "AI" Means in This Project
   - 1.5 Scope of the Project
   - 1.6 Organisation of the Report
2. Literature Survey
   - 2.1 Placement Management Systems
   - 2.2 Applicant Tracking Systems and Resume Screening
   - 2.3 Expert Systems in Career Guidance
   - 2.4 Web Frameworks and Databases for Small Institutional Systems
   - 2.5 Summary and Gap Addressed
3. Software Requirements Specification (SRS)
   - 3.1 Overall Description
   - 3.2 Functional Requirements
   - 3.3 Non-Functional Requirements
   - 3.4 External Interface Requirements
   - 3.5 Constraints and Assumptions
4. Feasibility Study
   - 4.1 Technical Feasibility
   - 4.2 Economic Feasibility
   - 4.3 Operational Feasibility
   - 4.4 Schedule Feasibility
5. System Design
   - 5.1 System Architecture
   - 5.2 Data Flow Diagrams
   - 5.3 Entity-Relationship Diagram
   - 5.4 Use Case Diagram
   - 5.5 Design Decisions
6. Module Description
   - 6.1 Authentication and Role Management
   - 6.2 Student Module
   - 6.3 Company Module
   - 6.4 TPO/Admin Module
   - 6.5 Intelligent Assistance Module (`ai.py`)
7. Database Design
   - 7.1 Tables and Fields
   - 7.2 Relationships and Integrity Constraints
   - 7.3 Data Dictionary
8. Implementation Details
   - 8.1 Technology Stack and Project Structure
   - 8.2 Routing and Request Handling
   - 8.3 The Scoring Rules in Detail
   - 8.4 Security Implementation
   - 8.5 Seed Data and Running the System
9. Testing
   - 9.1 Testing Approach
   - 9.2 Automated Test Cases
   - 9.3 Manual / Demonstration Testing
   - 9.4 Test Results
10. Screenshots
11. Limitations
12. Future Scope
13. Conclusion
14. Bibliography

---

## 1. Introduction

### 1.1 Background

For a final-year student, campus placement is often the single most consequential activity of the degree. It is also, in many colleges, one of the least digitised. A typical placement season runs on printed notices and forwarded messages: a company announces a drive, the TPO circulates the eligibility criteria, interested students submit resumes — often as files with inconsistent naming and formatting — eligibility is verified by hand, a shortlist is prepared by reading through the applications, and results are communicated informally. Every step depends on manual effort and on students happening to see the right message at the right time.

At the same time, students face a second, quieter problem: lack of feedback. A student whose resume is rejected rarely learns whether the cause was a missing skill, a weak resume structure, or simply strong competition. A student deciding which drives to apply to has no objective way to compare personal skills against a company's requirements. And a student who wants to prepare for the next drive has no structured guidance on what to learn.

Commercial applicant tracking systems (ATS) solve the company's side of this problem by scoring and ranking resumes automatically, but they are built for large employers, are not available to a college placement cell, and give the student no visibility at all. This project brings the same ideas — structured applications, automatic eligibility checking, resume scoring and ranking — into a small, free, college-owned system, and turns the scoring around so that it also helps the student.

### 1.2 Problem Statement

The problems addressed by this project are:

1. **Fragmented information.** Drive announcements, eligibility criteria and results are scattered across notices and messages; students miss drives and deadlines.
2. **Manual eligibility checking.** Ineligible applications reach companies, wasting the time of the TPO and the recruiters, while eligible students sometimes do not apply because they are unsure of the criteria.
3. **No uniform comparison of applicants.** Resumes arrive in different formats; shortlisting is slow and subjective.
4. **No feedback or guidance for students.** Students cannot see how well they match a job, which skills they lack, or how their resume would be scored by an automated screening system.
5. **No consolidated record.** The TPO cannot easily answer basic questions — how many students applied, how many were placed, which drives are active — without compiling spreadsheets manually.

### 1.3 Objectives

The objectives of the project are:

1. To provide one web platform for students, companies and the TPO covering registration, profiles, drive posting, application, shortlisting and status tracking.
2. To check eligibility automatically at the time of application, using the company's minimum CGPA and a minimum skill-match threshold, and to explain the result to the student in plain language.
3. To compute, for every job, a match percentage between the student's skills and the job's required skills, and to rank the student's recommendations by this percentage.
4. To score the student's resume out of 100 in the style of an applicant tracking system, with specific, actionable suggestions.
5. To identify the student's skill gap for a job and present a learning roadmap for each missing skill.
6. To generate mock-interview questions appropriate to a job's required skills.
7. To present applicants to a company in a uniform order sorted by ATS score, and placement statistics to the TPO.
8. To implement the system with open-source technology, sound basic security, and automated tests, so that it can run on ordinary college hardware at no recurring cost.

### 1.4 What "AI" Means in This Project

The title of the project contains the phrase "AI Powered", so the nature of that AI must be stated precisely. The intelligent features are a **rule-based expert system**: a classical form of Artificial Intelligence, studied since the 1970s, in which the knowledge of a human expert is encoded as explicit rules and the system applies those rules to each case. Here, the "expert knowledge" is the common-sense of resume screening and placement eligibility — a resume should contain the required skills, should have recognisable sections such as education, skills, projects, experience and contact details, should be of reasonable length and should describe work with action verbs; a student should meet the CGPA criterion and possess a reasonable fraction of the required skills before applying.

Concretely, and without exception:

- There is **no trained machine-learning model** in this system. No model was trained, because there is no training dataset.
- There is **no large language model (LLM)** and no call to any external AI API. The system needs no API key and works fully offline.
- Every score is produced by fixed, weighted rules in one Python module (`ai.py`) and can be explained line by line. The weights (for example 60/25/15 in the ATS score) were chosen by the developer as reasonable heuristics; they are tunable constants, not values learned from data.

This is a deliberate design decision, defended in Section 5.5: for a college placement cell, explainability ("your score is low because these two skills and a projects section are missing"), zero running cost, offline operation and predictable behaviour are worth more than a statistical model that cannot be trained without thousands of labelled resume–outcome pairs that a single college does not have. Statistical text-similarity methods and trained models are discussed as future scope (Section 12).

### 1.5 Scope of the Project

**In scope:**

- Three roles — Student, Company, TPO/Admin — with registration, login, logout and role-based dashboards.
- Student profile with roll number, department, year, CGPA, skills and resume entered as pasted plain text.
- Company drive posting with title, role, description, CTC, minimum CGPA, required skills and deadline.
- Job browsing for all visitors; personalised match percentage and recommendations for logged-in students.
- Job detail page showing match percentage, matched and missing skills, learning roadmap, ATS score with suggestions, and eligibility result with reasons.
- Application with automatic eligibility enforcement, duplicate-application blocking, and application-status tracking for students.
- Applicant list for companies, sorted by ATS score, with status updates (Applied, Shortlisted, Rejected, Placed) restricted to the company's own jobs.
- TPO dashboard with totals and recent applications.
- Mock-interview question generation per job.
- Automated tests for the main flows and security checks.

**Out of scope (future scope, Section 12):** resume file (PDF) upload and parsing — the resume is pasted text in this version; email or messaging notifications; company verification/approval workflow; online aptitude tests; interview scheduling; integration with external job portals; multi-college support.

### 1.6 Organisation of the Report

Chapter 2 surveys the related areas — placement systems, applicant tracking, expert systems and suitable web technology. Chapter 3 gives the software requirements specification, and Chapter 4 the feasibility study. Chapter 5 presents the system design with architecture, data flow, entity-relationship and use case diagrams. Chapter 6 describes each module, Chapter 7 the database design from the actual schema, and Chapter 8 the implementation, including the exact scoring rules and security measures. Chapter 9 documents testing, Chapter 10 presents screenshots, and Chapters 11–13 cover limitations, future scope and conclusion, followed by the bibliography.

---

## 2. Literature Survey

### 2.1 Placement Management Systems

Training and placement cells in Indian colleges have progressively moved from paper registers to software, and a large number of student projects and commercial products address placement management. The common core of such systems is consistent: student registration with academic records, company registration, drive announcement, application collection and shortlist publication. Studies of campus placement automation consistently report the same benefits — reduced manual work for the TPO, fewer missed announcements, and a permanent digital record of placement activity — and the same recurring weakness: most systems are pure record-keeping (CRUD) applications that store applications but give neither students nor companies any analytical help. The student still does not know whether applying is worthwhile, and the company still reads every resume manually. This project keeps the proven CRUD core and adds the missing analytical layer on both sides.

### 2.2 Applicant Tracking Systems and Resume Screening

In industry, an applicant tracking system (ATS) is the software employers use to collect, parse, score and rank job applications. Commercial ATS products parse resume files, extract skills and experience, and rank candidates by keyword and criteria matching against the job description; recruiters then review the top-ranked applications. Two lessons from this literature shaped the present design. First, keyword/skill coverage against the job description is the dominant, simplest and most explainable screening signal, which is why required-skill coverage carries the largest weight (60 of 100 points) in this project's resume score. Second, candidates are widely advised that resume structure matters to automated screening — clearly labelled sections for education, skills, projects and experience, contact details, adequate length and action verbs — which is reflected in the remaining 40 points of the score. The novelty of the present system is directional rather than algorithmic: it shows the ATS-style score and its reasons to the student *before* applying, turning a screening tool into a preparation tool. It must be noted that commercial systems additionally parse PDF/DOCX files and use statistical or learned ranking; this project deliberately uses pasted text and fixed rules, as discussed in Sections 1.4 and 11.

### 2.3 Expert Systems in Career Guidance

Expert systems — programs that encode domain knowledge as rules and apply them to produce advice or decisions — are one of the oldest branches of Artificial Intelligence and remain appropriate where the domain rules are well understood, the decision must be explainable, and training data is scarce. Career-guidance and student-advising systems are a classic application area precisely because the advice ("you are missing these skills; learn them in this way") must be understandable and contestable by the student. Rule-based skill-gap analysis, in which a target skill set is compared with a student's current skill set and the difference is converted into a study plan, follows directly from this tradition. The present system applies the same idea to placement: the job's required skills are the target set, the student's profile skills are the current set, and a curated roadmap table converts each missing skill into concrete study guidance. Mock-interview generation from a curated question bank, selected by required skills, is likewise a rule-based retrieval task rather than a generative one — the questions are written by humans in advance and selected by rule, which guarantees their quality and relevance.

### 2.4 Web Frameworks and Databases for Small Institutional Systems

For a single-college system with tens to hundreds of concurrent users at most, the literature and practice of web development favour a lightweight server-side framework with a relational database. Flask, a Python micro-framework, provides routing, request handling, sessions and the Jinja2 template engine without imposing a large structure, which suits a single-developer project that must remain understandable line by line. Server-rendered templates with plain CSS avoid a JavaScript build pipeline and keep every page's behaviour traceable to server code. SQLite, an embedded relational database stored in a single file, removes database-server administration entirely while still providing SQL, transactions, foreign keys and unique constraints; its known limitation — a single writer at a time — is acceptable at placement-cell scale and is recorded as a limitation with PostgreSQL as the migration path. Security practice for such systems is well documented by OWASP: parameterised queries against SQL injection, hashed passwords, CSRF tokens on state-changing forms, HttpOnly/SameSite session cookies, output escaping against cross-site scripting, and server-side authorisation checks on every object access (to prevent insecure direct object reference, IDOR). All of these are implemented in this project (Section 8.4).

### 2.5 Summary and Gap Addressed

Existing placement systems manage records but do not advise; commercial ATS products advise companies but exclude students and are unavailable to colleges; expert-system techniques suit explainable student guidance but are rarely combined with a complete placement workflow in student projects. The gap addressed here is therefore a single, free, college-owned system that (i) runs the full student–company–TPO workflow, (ii) applies transparent rule-based scoring to help students before they apply and companies after they receive applications, and (iii) is implemented with standard security practice and automated tests rather than as a demonstration-only prototype.

---

## 3. Software Requirements Specification (SRS)

### 3.1 Overall Description

**Product perspective.** The system is a standalone web application for one college's placement cell. It is accessed through a web browser; there is no separate mobile application and no dependency on any external AI service or API. All application data lives in a single SQLite database (five tables, Chapter 7), created and seeded automatically on first run. Locally that is a plain SQLite file; in the live deployment on Vercel (https://ai-placement-career-system.vercel.app) the same SQLite file is persisted through Supabase blob-sync (Section 5.1), because the serverless filesystem is not persistent. A Turso/libSQL mode is implemented in `db_layer.py` but is not currently active.

**User classes.**

| User class | Description | Main activities |
|---|---|---|
| Visitor | Anyone opening the site without logging in | View home page statistics and latest drives; browse all jobs; view job details; register; log in |
| Student | A registered student of the college | Maintain profile and resume text; view ranked recommendations; check match, ATS score, skill gap, roadmap and eligibility; apply; track applications; practise mock-interview questions |
| Company | A registered recruiting company | Post drives; view applicants of its own jobs sorted by ATS score; update application statuses |
| TPO/Admin | The Training & Placement Officer (seeded administrator account) | View overall statistics and recent applications; access restricted pages for supervision |

**Operating environment.** Python 3.12 with Flask 3.1; any modern web browser on the client side. The application runs locally with the Flask development server for demonstration, is deployed live on Vercel (whose Flask framework preset serves `app.py` directly, with Supabase providing production persistence), or can be served under gunicorn behind a reverse proxy on a conventional server.

### 3.2 Functional Requirements

**FR-1 Authentication and roles**

- FR-1.1 A visitor shall be able to register as a student or as a company with name, email and password. Registration as administrator shall not be possible through the form; any other role value submitted shall be treated as student.
- FR-1.2 The password shall be at least 6 characters; shorter passwords shall be rejected with a message.
- FR-1.3 An email address shall be unique; registering with an already-registered email shall be rejected with a message.
- FR-1.4 A registered user shall be able to log in with email and password and log out. Invalid credentials shall show an error without revealing which field was wrong.
- FR-1.5 Pages restricted to a role shall redirect unauthenticated users to the login page and reject users of the wrong role.

**FR-2 Student profile**

- FR-2.1 A student shall be able to save roll number, department, year, CGPA, skills (comma-separated) and resume text (pasted plain text), and to update the display name.
- FR-2.2 CGPA input shall be parsed safely on the server: invalid input becomes 0 and values are clamped to the range 0–10.

**FR-3 Job / drive management**

- FR-3.1 A company shall be able to post a drive with title (mandatory), role, description, CTC, minimum eligibility CGPA, required skills (comma-separated) and deadline.
- FR-3.2 All visitors shall be able to browse the list of drives and open a drive's detail page.
- FR-3.3 For a logged-in student, the job list shall show the personal match percentage for each job and shall be sorted by match in descending order.

**FR-4 Intelligent assistance (rule-based)**

- FR-4.1 For a logged-in student, the job detail page shall show: match percentage; matched and missing skills; a learning roadmap for each missing skill; the ATS resume score (0–100) with improvement suggestions; and the eligibility result with reasons.
- FR-4.2 The student dashboard shall show recommended jobs ranked by match percentage.
- FR-4.3 A student shall be able to open a mock-interview page for a job showing five questions selected from a question bank according to the job's required skills, completed with general HR questions where needed.

**FR-5 Application management**

- FR-5.1 A student shall be able to apply to a job only if eligible: CGPA at least the company's minimum **and** skill match at least 30% (where the job lists required skills). An ineligible attempt shall be refused with the specific reasons.
- FR-5.2 A student shall be able to apply to a given job at most once; a duplicate attempt shall be refused with a message.
- FR-5.3 At application time, the student's ATS score for that job shall be computed and stored with the application.
- FR-5.4 Applications to a drive whose deadline has passed shall be refused with an "Applications closed" message; the deadline day itself remains open, expired drives are labelled closed in listings and sink below open drives, and an empty or malformed deadline is treated as no deadline rather than causing an error.
- FR-5.5 A student shall be able to view all personal applications with company, CTC and current status.

**FR-6 Company applicant management**

- FR-6.1 A company shall see its own posted jobs with applicant counts on its dashboard.
- FR-6.2 A company shall be able to view the applicants of its own job — name, email, roll, department, CGPA, skills, ATS score and status — sorted by ATS score in descending order.
- FR-6.3 A company shall be able to set an application's status to Applied, Shortlisted, Rejected or Placed. Any other status value shall be rejected.
- FR-6.4 A company shall not be able to view or modify applicants of another company's job (HTTP 403).

**FR-7 TPO/Admin**

- FR-7.1 The admin dashboard shall show totals of students, companies, drives, applications and placed students, and the ten most recent applications.

**FR-8 General**

- FR-8.1 The home page shall show counts of drives, companies and students and the five latest drives.
- FR-8.2 An unknown URL shall show a custom 404 page with HTTP status 404.

### 3.3 Non-Functional Requirements

| Category | Requirement as implemented |
|---|---|
| Security | Passwords stored only as Werkzeug hashes; every POST form protected by a session CSRF token (missing/invalid token → HTTP 400); session cookie HttpOnly and SameSite=Lax; all SQL parameterised (no string-built queries); template auto-escaping against XSS; server-side role and ownership checks on every restricted action; Flask debug mode off; secret key taken from environment in deployment. |
| Usability | Server-rendered pages with a single stylesheet; flash messages confirm or explain every action; eligibility and scoring results are always accompanied by plain-language reasons/suggestions; no client-side build step. |
| Performance | Scoring functions are pure, in-memory computations over short strings; pages are rendered from a small number of indexed SQLite queries. The system is comfortably fast at college scale on ordinary hardware. |
| Reliability | Database created and seeded automatically on first run; foreign keys enforced; unique constraint prevents duplicate applications even under repeated submission; invalid numeric input is handled without crashing. |
| Maintainability | Clear separation: `app.py` (routes, auth), `ai.py` (pure scoring functions with no web or database dependency) and `db_layer.py` (persistence-mode selection), so the rules can be unit-tested and tuned independently; dependencies pinned in `requirements.txt`. |
| Portability | Runs on Windows/Linux/macOS with Python 3.12; deployed live on Vercel with Supabase persistence; also deployable locally, on a VPS with gunicorn, or on PythonAnywhere/Render-style platforms. |
| Testability | 26 automated pytest tests cover the main flows, security regressions and database-layer mode selection (Chapter 9). |

### 3.4 External Interface Requirements

- **User interface:** HTML pages rendered by Jinja2 templates (15 templates: base layout, home, login, register, 404, three role dashboards, job list, job detail, new job, profile, applicants, my applications, mock interview) styled by one CSS file.
- **Software interfaces:** Python standard library (`sqlite3`, `secrets`, `re`, `os`), Flask/Werkzeug, and pytest for testing. In production, `db_layer.py` additionally talks to Supabase (REST) to sync the SQLite file; no external AI API is consumed.
- **Hardware interfaces:** None beyond a computer capable of running Python and a browser.

### 3.5 Constraints and Assumptions

1. One college, one placement cell; multi-institution support is out of scope.
2. CGPA and skills are self-reported by the student; the system trusts them (see Limitations).
3. The resume is pasted plain text; file upload/parsing is future scope.
4. Company registration is open (self-service) in this version; verification by the TPO is future scope.
5. SQLite single-instance storage (locally a file; in production the same file blob-synced through Supabase, last-writer-wins) assumes modest concurrency, appropriate for a placement cell at demo scale.

---

## 4. Feasibility Study

### 4.1 Technical Feasibility

The project uses mature, well-documented, open-source technology: Python, Flask, Jinja2, SQLite and pytest, deployed on Vercel with Supabase for production persistence (both on free tiers). Every required feature — session-based authentication, role-based access, relational storage with constraints, form handling with CSRF protection, and rule-based scoring over text — is directly supported by these tools without experimental components. The scoring module is deliberately dependency-free pure Python, so the most "intelligent" part of the system carries the least technical risk. The complete system was implemented and verified by automated tests, which is the strongest evidence of technical feasibility.

### 4.2 Economic Feasibility

The software cost is zero: all libraries are open source, SQLite needs no database server or licence, and no external AI API is used, so there is no per-request cost of any kind. Running cost is that of one small computer or the cheapest tier of a VPS/PaaS; the live deployment runs on the free tiers of Vercel (hosting) and Supabase (persistence), and for demonstration the system also runs on a laptop. Compared with a commercial ATS or placement platform subscription, the economic case for a single college is clear.

### 4.3 Operational Feasibility

The three user groups already perform these activities manually, so the system digitises familiar tasks rather than inventing new ones: students fill a profile instead of submitting a form, companies post a drive instead of sending a notice, and the TPO reads a dashboard instead of compiling a spreadsheet. No training beyond a short demonstration is expected. The main operational requirements are that the TPO account password and the deployment secret key be changed from the demo values before real use, and that students be told their CGPA/skills are taken as declared.

### 4.4 Schedule Feasibility

The scope was sized for one final-year student in one semester: a compact codebase (three Python modules plus templates and tests), no external integrations, and features prioritised so that the core workflow (auth → profile → jobs → apply → shortlist) was working before the guidance features (roadmap, mock interview) were added. This ordering ensured a demonstrable system at every stage.

---

## 5. System Design

### 5.1 System Architecture

The system follows a classic three-layer web architecture, rendered entirely on the server:

```
┌──────────────────────────────────────────────────────────────┐
│  Client: Web Browser (Student / Company / TPO / Visitor)     │
│  HTML pages + one CSS file; forms submit with CSRF token     │
└───────────────────────────┬──────────────────────────────────┘
                            │ HTTP
┌───────────────────────────▼──────────────────────────────────┐
│  Presentation Layer — Jinja2 templates (15) + static CSS     │
│  base layout, dashboards, job pages, profile, applicants...  │
├──────────────────────────────────────────────────────────────┤
│  Application Layer — app.py (Flask)                          │
│  14 routes · session auth · role checks · CSRF gate ·        │
│  ownership (IDOR) checks · flash messages                    │
├──────────────────────────────┬───────────────────────────────┤
│  Intelligent Assistance      │  Data Access                  │
│  ai.py — pure functions:     │  db_layer.py → sqlite3,       │
│  match %, skill gap,         │  parameterised SQL, FK ON,    │
│  roadmap, ATS score,         │  per-request connection       │
│  eligibility, mock interview │  via Flask `g`                │
└──────────────────────────────┴───────────────┬───────────────┘
                                               ▼
                              ┌──────────────────────────────┐
                              │  SQLite database (5 tables)  │
                              │  local file · Supabase       │
                              │  blob-sync in production     │
                              └──────────────────────────────┘
```

Key architectural points:

- **Separation of intelligence from the web layer.** `ai.py` imports nothing from Flask and touches no database. Its seven functions take strings/numbers and return scores, lists and dictionaries. This makes the rules unit-testable in isolation and keeps the "AI" honest and inspectable — there is nowhere for a hidden model to live.
- **Server-rendered pages.** Every page is produced by a Flask route rendering a Jinja2 template. There is no JavaScript framework and no build step, so the behaviour seen in the browser maps directly to readable server code — an advantage in maintenance and in viva demonstration.
- **Single-file database.** SQLite stores all five tables in one file (`placement.db`), created and seeded automatically on first run. Deleting the file resets the demo data locally.
- **Defence in depth at the request boundary.** A `before_request` hook enforces CSRF tokens on every POST before any route runs; a `login_required` decorator enforces authentication and role; individual handlers additionally enforce object ownership.

**Deployment architecture.** The system is deployed live at https://ai-placement-career-system.vercel.app. The request path in production is: **Browser → Vercel (Flask `app.py`) → `db_layer.py` → Supabase `placement_state` table**. Vercel's Flask framework preset serves `app.py` directly, so no `vercel.json` configuration file is needed. Because the Vercel filesystem is ephemeral, `db_layer.py` persists the whole SQLite file as a blob in a Supabase table named `placement_state` (row-level security enabled, accessible only with the service-role key) and syncs it back on use; persistence across redeploys has been verified. This whole-file, last-writer-wins sync is deliberately simple and is appropriate at single-college demo scale (see Limitations). Locally, with no database environment variables set, the same code uses a plain local SQLite file. A Turso/libSQL mode is implemented in `db_layer.py` and would activate if `TURSO_DATABASE_URL` and `TURSO_AUTH_TOKEN` were set, but it is **not currently active**. If the app were run on Vercel with no database variables at all, SQLite would fall back to a `/tmp` file that resets on cold start — which is why the Supabase persistence is configured in production.

![Deployment Architecture](diagrams/deployment-architecture.png)

*Figure 5.1a — Deployment architecture: live Vercel + Supabase path, local SQLite mode, and the ready-but-inactive Turso/libSQL mode. File: `docs/diagrams/deployment-architecture.png`.*

### 5.2 Data Flow Diagrams

**Level 0 (context diagram).** The system is one process, "Placement & Career Management System", exchanging data with three external entities. The **Student** sends registration details, profile/resume data and applications, and receives recommendations, match/ATS/eligibility results, roadmap, mock-interview questions and application statuses. The **Company** sends registration details, drive postings and status updates, and receives applicant lists. The **TPO/Admin** receives statistics and recent-application information. All persistent data flows through the placement database.

![DFD Level 0](diagrams/dfd-level-0.png)

*Figure 5.1 — Data Flow Diagram, Level 0 (context diagram). File: `docs/diagrams/dfd-level-0.png`.*

**Level 1.** The single process is decomposed into the main sub-processes: (1) *Authenticate & Manage Roles*, reading/writing the users store; (2) *Manage Student Profile*, writing student profiles; (3) *Post & Browse Drives*, writing/reading jobs; (4) *Score & Guide (rule-based)*, reading profile skills/resume and job requirements and producing match percentage, ATS score, skill gap, roadmap, eligibility and mock-interview questions without writing to the database; (5) *Apply & Track*, writing applications with the computed ATS score; (6) *Shortlist Applicants*, reading applications joined with student profiles and writing status updates after an ownership check; and (7) *TPO Reporting*, reading aggregate counts and recent applications.

![DFD Level 1](diagrams/dfd-level-1.png)

*Figure 5.2 — Data Flow Diagram, Level 1. File: `docs/diagrams/dfd-level-1.png`.*

### 5.3 Entity-Relationship Diagram

The data model has five entities. **Users** is the central identity entity (one row per login, with a role). A user has at most one **Student Profile** or one **Company Profile**, depending on role (one-to-one, profile primary key = user id). A company user posts many **Jobs** (one-to-many). A student applies to many jobs and a job receives many applications; this many-to-many relationship is resolved by the **Applications** entity, which also carries the status and the ATS score captured at application time, with a unique constraint on (student, job) so a student cannot apply twice to the same drive.

![ER Diagram](diagrams/er-diagram.png)

*Figure 5.3 — Entity-Relationship diagram. File: `docs/diagrams/er-diagram.png`.*

### 5.4 Use Case Diagram

The actors are Visitor, Student, Company and TPO/Admin. The Visitor can browse drives, view job details, register and log in. The Student additionally manages a profile, views ranked recommendations, checks match/ATS/skill-gap/eligibility, applies to jobs, tracks applications and takes mock-interview questions. The Company posts drives, views applicants of its own jobs and updates statuses. The TPO/Admin views statistics and recent applications and can supervise restricted pages.

![Use Case Diagram](diagrams/use-case-diagram.png)

*Figure 5.4 — Use case diagram. File: `docs/diagrams/use-case-diagram.png`.*

### 5.5 Design Decisions

1. **Rule-based expert system instead of a trained model.** Justified in Sections 1.4 and 2.3: explainability, offline zero-cost operation, predictability, and absence of training data. The weights are explicit constants that a placement cell could tune.
2. **Flask + server rendering instead of a SPA.** Fewer moving parts, direct mapping from route to page, no build tooling; entirely adequate interactivity for forms and lists.
3. **SQLite instead of a database server.** Zero administration, single-file backup/reset, full SQL with constraints. The trade-off (single-writer concurrency) is acceptable at this scale. For the live Vercel deployment, where the filesystem is ephemeral, the same SQLite file is persisted through Supabase blob-sync via `db_layer.py`; a Turso/libSQL mode is implemented and ready in the same layer (not currently active), and the SQL used is standard enough to migrate to PostgreSQL later.
4. **Skills as comma-separated text** in both student profiles and job requirements, parsed by one shared function. This keeps the schema simple and the matching logic transparent; the cost is that matching is textual (see Limitations).
5. **ATS score stored at application time.** The score a company sees is the score of the resume as it stood when the student applied, even if the student later edits the profile — the same snapshot principle real ATS products use.
6. **Eligibility enforced on the server at apply time**, not merely displayed, so it cannot be bypassed by crafting a request; the same rule function produces both the displayed explanation and the enforcement decision, so the two can never disagree.

---

## 6. Module Description

### 6.1 Authentication and Role Management

Registration collects name, email, password and role (student or company). The server coerces any other role value to "student", so administrator access cannot be obtained through the registration form; the single admin (TPO) account is created by the seed data. Passwords must be at least 6 characters and are stored only as Werkzeug hashes. Email uniqueness is enforced by a database `UNIQUE` constraint, and a duplicate registration is reported gracefully. On registration, the matching profile row (student or company) is created and the user is logged in immediately. Login verifies the password against the stored hash and stores the user id in the session; logout clears the session. A `login_required` decorator guards restricted routes, optionally with a required role, redirecting anonymous users to the login page and returning HTTP 403 for the wrong role; the admin is permitted through role guards for supervision. A `before_request` hook issues a CSRF token into the session and rejects every POST whose form token does not match (constant-time comparison), before any route handler executes.

### 6.2 Student Module

- **Dashboard** (`/dashboard` for students): shows the student's profile summary, personal applications with status, and recommended jobs ranked by match percentage.
- **Profile** (`/profile`): edit name, roll number, department, year, CGPA, skills and resume text. If a student account somehow has no profile row, one is created automatically so the page never fails. CGPA is parsed and clamped server-side to 0–10.
- **Job browsing** (`/jobs`): all drives with company name; for a logged-in student each job carries the personal match percentage and the list is sorted by it.
- **Job detail** (`/jobs/<id>`): drive information plus, for students, the full guidance panel — match percentage, matched/missing skills, roadmap for missing skills, ATS score with suggestions, eligibility verdict with reasons, and whether the student has already applied.
- **Apply** (`POST /jobs/<id>/apply`): the drive deadline and eligibility are re-checked on the server; an expired drive is refused as closed, and if ineligible, the student is returned to the job page with the exact reasons. If eligible, the ATS score is computed and stored with the new application (status "Applied"); the unique (student, job) constraint turns a duplicate attempt into a friendly "already applied" message.
- **My Applications** (`/my-applications`): the student's applications with job title, company, CTC and current status, most recent first.
- **Mock interview** (`/jobs/<id>/interview`): five questions for the job, selected by rule from the question bank (Section 6.5).

### 6.3 Company Module

- **Dashboard**: the company's own drives, each with its applicant count.
- **Post a drive** (`/jobs/new`): title (required), role, description, CTC, minimum CGPA (parsed/clamped like student CGPA), required skills and deadline.
- **Applicants** (`/jobs/<id>/applicants`): for the company's own job only — an ownership check returns HTTP 403 to any other company. Applicants are listed with name, email, roll, department, CGPA, skills, stored ATS score and status, **sorted by ATS score descending** so the strongest resumes are reviewed first.
- **Status update** (`POST /applications/<id>/status`): status must be one of Applied, Shortlisted, Rejected, Placed (anything else → HTTP 400); the ownership of the underlying job is verified before the update, so a company cannot alter another company's applicants even by guessing application ids.

### 6.4 TPO/Admin Module

The admin dashboard presents five statistic cards — total students, companies, drives, applications and placed students (applications with status "Placed") — and the ten most recent applications with student name and job title. This gives the TPO an at-a-glance placement picture without compiling records manually. Deeper TPO functions (company approval, report export, drive moderation) are future scope.

### 6.5 Intelligent Assistance Module (`ai.py`)

This module is the "AI" of the title and is described here with complete honesty: it is a **rule-based expert system** of seven pure functions plus three curated knowledge tables (a learning-roadmap table, resume-section keywords with action verbs, and an interview question bank). It uses only Python's `re` module. There is no trained model, no statistics learned from data, and no external service.

1. **`parse_skills(text)`** — normalises a skills string: splits on commas, semicolons, pipes and slashes, trims, lower-cases and de-duplicates. Every other function works on this normalised form, so "Python, SQL" and "python;sql" behave identically.
2. **`match_percent(student_skills, required_skills)`** — the percentage of required skills that the student possesses, rounded to a whole number. Matching is by **exact whole tokens**, never substrings: "JavaScript" does not match "Java", "C++" does not match "C", and "Google Cloud" does not match "Go". A multi-word skill such as "Machine Learning" matches when its tokens appear together, in order, as whole tokens. A small synonym table normalises common aliases (JS = JavaScript, Golang = Go, ML = Machine Learning, Postgres = PostgreSQL, Node = Node.js, and similar), tokenisation keeps forms such as C++, C#, Node.js and B.Tech intact, and URL/HTML-encoded text is decoded first so encoded look-alikes cannot cheat the match. If a job lists no required skills, the match is 100%.
3. **`skill_gap(student_skills, required_skills)`** — returns the matched and missing required skills as two lists, using the same matching rule.
4. **`roadmap_for(missing)`** — attaches study guidance to each missing skill from a curated table covering common placement skills (Python, SQL, Flask, JavaScript, React, Git, Docker, data structures, aptitude, communication and others); for a skill not in the table, a sensible generic roadmap is generated ("study fundamentals, do a guided tutorial, build one small project").
5. **`ats_score(resume_text, required_skills)`** — scores the pasted resume text from 0 to 100 and returns improvement suggestions:
   - **Required-skill coverage — 60 points:** proportion of the job's required skills appearing in the resume text, scaled to 60. Missing skills are named in a suggestion.
   - **Resume sections — 25 points:** 5 points each for recognisable education, skills, projects, experience and contact content, detected by keyword sets (for example "education/bca/degree/college", "@ /github/linkedin" for contact). Each missing section produces a suggestion.
   - **Length and action verbs — 15 points:** up to 10 points for resume length (full points for roughly 150–800 words, partial credit below) and up to 5 points for distinct action verbs used (built, developed, created, designed, implemented, automated, improved, led).
   - Skill and section keywords are also matched as exact whole tokens, so a resume mentioning only "JavaScript" earns no skill credit for a "Java" job, and "intern" inside "international" does not count as experience.
   - **Anti keyword-stuffing rule:** if a resume would score above 70 but looks like a repeated list of keywords rather than a real resume — very low unique-word ratio over a long text, or no descriptive sentence at all — the score is capped at 59 with a suggestion to describe projects and experience in full sentences.
   - An empty resume scores 0 with a suggestion to add resume text. The total is clamped to 0–100.
6. **`mock_interview(required_skills, n=5)`** — selects questions from a curated bank keyed by skill (for example Python: lists vs tuples, decorators, exception handling; SQL: second-highest salary, JOIN types, normalisation), in the order of the job's required skills, without repetition, and fills any remaining places with general HR questions ("Tell me about yourself…", "Describe a difficult bug…"). It always returns five questions for a job with any skills listed, and general questions otherwise.
7. **`eligibility(student_cgpa, student_skills, job)`** — returns a boolean and human-readable reasons. The student is eligible when CGPA is at least the company's minimum **and** the skill match is at least 30% (the skill condition is waived if the job lists no required skills). The 30% threshold is a deliberate heuristic: it blocks hopeless applications while still allowing a student who has some of the required skills — and can show willingness to learn the rest — to apply. Reasons are phrased for direct display, e.g. "CGPA 6.2 is below the required 7.5."

Because every function is pure and deterministic, the same inputs always produce the same score, and any score can be traced to the exact rules that produced it. This explainability is the central design property of the module.

---

## 7. Database Design

The database is SQLite with foreign-key enforcement enabled on every connection. Five tables are created by `init_db()` in `app.py` using `CREATE TABLE IF NOT EXISTS`, so starting the application against an empty file produces a ready database, which is then seeded with demo data if the admin account is absent. Connections are obtained through `db_layer.py`, which selects one of the persistence modes below from environment variables; the schema and all SQL are identical in every mode.

**Persistence modes (`db_layer.py`).**

| Mode | When it applies | How data is stored |
|---|---|---|
| Local (default) | No database environment variables set | Plain SQLite file (`placement.db`) on disk; created and seeded on first run |
| Supabase blob-sync (**production, live**) | `SUPABASE_URL` + `SUPABASE_SERVICE_ROLE_KEY` set (as on Vercel) | The whole SQLite file is stored in the Supabase `placement_state` table (row-level security on, service-role access only) and synced back on use; survives redeploys and cold starts; last-writer-wins at demo scale |
| Turso/libSQL (ready, **not currently active**) | Only if `TURSO_DATABASE_URL` + `TURSO_AUTH_TOKEN` are set | Would connect to a hosted libSQL (SQLite-compatible) database; implemented and unit-tested for mode selection, but not active in the current deployment |
| `/tmp` fallback | On Vercel with no database variables | Temporary SQLite file under `/tmp`; resets on cold start — avoided in production by the Supabase configuration |

A half-configured setup (for example only one of the two Turso variables set) raises a clear error instead of silently falling back, so a misconfiguration cannot quietly lose data; this behaviour is covered by the database-layer tests (Chapter 9).

### 7.1 Tables and Fields

**Table 1: `users`** — one row per login account.

| Field | Type | Constraints | Description |
|---|---|---|---|
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT | Unique user id |
| `email` | TEXT | UNIQUE NOT NULL | Login email (stored lower-cased) |
| `password_hash` | TEXT | NOT NULL | Werkzeug password hash (never plain text) |
| `role` | TEXT | NOT NULL | `student`, `company` or `admin` |
| `name` | TEXT | NOT NULL | Display name |
| `created_at` | TEXT | DEFAULT CURRENT_TIMESTAMP | Registration time |

**Table 2: `student_profiles`** — academic profile of a student user.

| Field | Type | Constraints | Description |
|---|---|---|---|
| `user_id` | INTEGER | PRIMARY KEY, REFERENCES `users(id)` | Owning user (one-to-one) |
| `roll` | TEXT | | Roll number |
| `dept` | TEXT | | Department |
| `year` | TEXT | | Year of study |
| `cgpa` | REAL | DEFAULT 0 | CGPA, clamped to 0–10 on input |
| `skills` | TEXT | DEFAULT '' | Comma-separated skills |
| `resume_text` | TEXT | DEFAULT '' | Resume as pasted plain text |

**Table 3: `company_profiles`** — profile of a company user.

| Field | Type | Constraints | Description |
|---|---|---|---|
| `user_id` | INTEGER | PRIMARY KEY, REFERENCES `users(id)` | Owning user (one-to-one) |
| `company_name` | TEXT | | Company name shown on drives |
| `website` | TEXT | DEFAULT '' | Company website |
| `about` | TEXT | DEFAULT '' | Short company description |

**Table 4: `jobs`** — one row per placement drive.

| Field | Type | Constraints | Description |
|---|---|---|---|
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT | Unique job id |
| `company_user_id` | INTEGER | NOT NULL, REFERENCES `users(id)` | Company that posted the drive |
| `title` | TEXT | NOT NULL | Drive/job title |
| `role` | TEXT | DEFAULT '' | Role offered |
| `description` | TEXT | DEFAULT '' | Job description |
| `ctc` | TEXT | DEFAULT '' | CTC/package as displayed (e.g. "4.5 LPA") |
| `eligibility_cgpa` | REAL | DEFAULT 0 | Minimum CGPA required |
| `required_skills` | TEXT | DEFAULT '' | Comma-separated required skills |
| `deadline` | TEXT | DEFAULT '' | Application deadline (date text) |
| `created_at` | TEXT | DEFAULT CURRENT_TIMESTAMP | Posting time |

**Table 5: `applications`** — one row per student application to a job.

| Field | Type | Constraints | Description |
|---|---|---|---|
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT | Unique application id |
| `student_user_id` | INTEGER | NOT NULL, REFERENCES `users(id)` | Applicant |
| `job_id` | INTEGER | NOT NULL, REFERENCES `jobs(id)` | Job applied to |
| `status` | TEXT | DEFAULT 'Applied' | Applied / Shortlisted / Rejected / Placed |
| `ats_score` | INTEGER | | ATS score computed at application time |
| `applied_at` | TEXT | DEFAULT CURRENT_TIMESTAMP | Application time |
| — | — | UNIQUE(`student_user_id`, `job_id`) | One application per student per job |

### 7.2 Relationships and Integrity Constraints

- `student_profiles.user_id → users.id` and `company_profiles.user_id → users.id`: one-to-one profile extension; the profile's primary key is the user id, so a second profile row for the same user is impossible.
- `jobs.company_user_id → users.id`: one company posts many jobs. Applicant-management authorisation is derived from this column.
- `applications.student_user_id → users.id` and `applications.job_id → jobs.id`: resolves the many-to-many between students and jobs.
- `UNIQUE(student_user_id, job_id)` enforces the apply-once rule in the database itself, not only in application code.
- `UNIQUE(users.email)` enforces one account per email.
- Foreign keys are switched on per connection (`PRAGMA foreign_keys=ON`, required in SQLite), so orphaned profiles/jobs/applications cannot be inserted.
- All queries in the application are parameterised (`?` placeholders); no user input is ever concatenated into SQL.

### 7.3 Data Dictionary (summary)

Skills and required skills are stored as comma-separated text and normalised at read time by `parse_skills`. CGPA values are real numbers in the range 0–10. CTC is stored as display text because packages are announced in varied formats ("4.5 LPA", "3.0 LPA + benefits"). Dates (deadline, timestamps) are stored as ISO-style text, SQLite's conventional representation. Application status is a four-value enumeration enforced in application code.

---

## 8. Implementation Details

### 8.1 Technology Stack and Project Structure

| Component | Choice | Version / note |
|---|---|---|
| Language | Python | 3.12 |
| Web framework | Flask | 3.1.3 (pinned) |
| Templating | Jinja2 (with Flask) | Auto-escaping on |
| Password hashing | Werkzeug | 3.1.9 (pinned) |
| Database | SQLite via `sqlite3`, through `db_layer.py` | Standard library |
| Production persistence | Supabase (`placement_state` blob-sync, RLS on) | Live on Vercel deployment |
| Database (ready, not active) | Turso/libSQL mode in `db_layer.py` | Activates only if its two env vars are set |
| Frontend | HTML + plain CSS | One stylesheet, no build step |
| Hosting (live) | Vercel, Flask framework preset serving `app.py` | https://ai-placement-career-system.vercel.app |
| Production server (alternative) | gunicorn | 23.0.0 (pinned) |
| Tests | pytest | 9.2.0 (pinned); 26 tests |

```
placement-system/
├── app.py               # Flask app: routes, auth, CSRF, DB init + seed data
├── ai.py                # Rule-based expert system: ATS, matching, gap,
│                        # roadmap, eligibility, mock interview (pure functions)
├── db_layer.py          # Persistence modes: local SQLite / Supabase
│                        # blob-sync (live) / Turso-ready (not active)
├── requirements.txt     # Pinned dependencies
├── static/style.css     # Single stylesheet
├── templates/           # 15 Jinja2 templates
├── tests/               # pytest suite: test_app.py (23 application tests) +
│                        # test_db_layer.py (3 tests) = 26 tests
└── docs/                # Synopsis, this report, diagrams, screenshots
```

`app.py` is about 360 lines with 14 routes; `ai.py` is about 260 lines with 7 functions and 3 knowledge tables; `db_layer.py` selects and manages the persistence mode described in Section 7. The whole system is small enough for one developer to understand completely, which is a deliberate property for a final-year project.

### 8.2 Routing and Request Handling

| Route | Method | Access | Purpose |
|---|---|---|---|
| `/` | GET | Public | Home: statistics + latest 5 drives |
| `/register` | GET, POST | Public | Register as student/company |
| `/login` | GET, POST | Public | Log in |
| `/logout` | GET | Logged in | Clear session |
| `/dashboard` | GET | Logged in | Role-specific dashboard |
| `/profile` | GET, POST | Student | View/edit profile and resume text |
| `/jobs` | GET | Public | Browse drives (match % + sorting for students) |
| `/jobs/<id>` | GET | Public | Job detail (+ guidance panel for students) |
| `/jobs/new` | GET, POST | Company | Post a drive |
| `/jobs/<id>/apply` | POST | Student | Apply (eligibility enforced) |
| `/my-applications` | GET | Student | Track applications |
| `/jobs/<id>/applicants` | GET | Company (own job) | Applicants sorted by ATS |
| `/applications/<id>/status` | POST | Company (own job) | Update application status |
| `/jobs/<id>/interview` | GET | Student | Mock-interview questions |

Each request obtains a database connection stored on Flask's application-context object `g` and closed at teardown. A context processor injects the current user and CSRF token into every template. User feedback uses Flask flash messages. Unknown paths render a custom 404 template with status 404.

### 8.3 The Scoring Rules in Detail

The exact rules are specified in Section 6.5; this section records the reasoning for the constants, since they are heuristics chosen by the developer and not learned values:

- **ATS 60/25/15.** Required-skill coverage dominates real ATS screening, hence 60. Section presence (25) rewards a complete, parseable resume structure without overwhelming content. Length and action verbs (15) reward substance and achievement-oriented writing while remaining a minor factor. The three components are independently explainable to a student.
- **30% eligibility skill threshold.** A 0% threshold would let entirely unqualified applications through; a high threshold (e.g. 80%) would block students who could realistically prepare the remaining skills before the drive. 30% requires a genuine foundation in the job's skill set while keeping the door open, and the skill-gap roadmap tells the student exactly what to learn to raise the match.
- **Match percentage** is intentionally the simple proportion of required skills possessed — the most transparent possible definition, identical in the job list, recommendations, job detail and eligibility check, so the student sees one consistent number everywhere.

### 8.4 Security Implementation

Security was treated as a functional requirement, following standard OWASP guidance for web applications:

1. **Password storage:** Werkzeug `generate_password_hash` / `check_password_hash`; plain-text passwords are never stored or logged.
2. **CSRF protection:** a random per-session token (`secrets.token_hex`) is embedded in every POST form and verified with constant-time comparison in a `before_request` hook; a POST without a valid token is rejected with HTTP 400 before reaching any handler.
3. **Session cookies:** HttpOnly (not readable from JavaScript) and SameSite=Lax (not sent on cross-site POSTs, a second CSRF defence).
4. **SQL injection:** every query uses bound parameters; a login attempt with a classic `' OR '1'='1' --` payload is simply an unknown email (covered by a test).
5. **XSS:** Jinja2 auto-escaping is on for all templates, so user-supplied text (names, skills, resume) is rendered as text, not markup.
6. **Authorisation / IDOR:** role checks via decorator, plus per-object ownership checks — a company requesting another company's applicants, or posting a status change for another company's application, receives HTTP 403 (covered by a test). Status values are validated against a whitelist.
7. **Input handling:** minimum password length, safe CGPA parsing with clamping, required-field checks, role coercion at registration (no self-made admins).
8. **Deployment hardening:** Flask debug mode is off, the server binds to localhost by default, and the session secret key is read from the `SECRET_KEY` environment variable in any real deployment (the in-code fallback is a clearly marked development placeholder, and the seeded demo accounts must be changed/removed before real use — see Limitations).

### 8.5 Seed Data and Running the System

On first run the database is created and seeded with one TPO/admin account, three demo companies, five drives (for example Python Developer Trainee, Data Analyst Trainee, DevOps Intern, with varied CGPA cut-offs and required skills) three demo students with profiles, skills and resume text, and four seeded applications (including shortlisted and placed examples, with ATS scores computed by the same scoring function used live) so that company and TPO screens are populated on first run and recommendations, eligibility blocking and ATS differences are visible immediately in a demonstration. Seed accounts are for demonstration only.

To run locally:

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py                    # http://127.0.0.1:5000
python -m pytest tests/ -q       # run the automated tests
```

Environment variables `SECRET_KEY`, `DATABASE` and `PORT` configure local deployment; `SUPABASE_URL` and `SUPABASE_SERVICE_ROLE_KEY` enable the production Supabase persistence, and `TURSO_DATABASE_URL` with `TURSO_AUTH_TOKEN` would enable the ready Turso/libSQL mode (not currently active).

**Live deployment.** The system is deployed on Vercel at https://ai-placement-career-system.vercel.app. Vercel's Flask framework preset detects and serves `app.py` directly, so no `vercel.json` file is required. Production data persists through the Supabase `placement_state` blob-sync (Section 5.1), and persistence across redeploys has been verified. On a conventional server the application can alternatively be served by gunicorn (`gunicorn app:app`), optionally behind nginx with HTTPS.

---

## 9. Testing

### 9.1 Testing Approach

Testing combines automated tests with manual demonstration testing. The automated suite (pytest) has two files: `tests/test_app.py` (23 application tests) runs the real Flask application through its test client against a temporary throwaway database (the `DATABASE` environment variable is pointed at a temp file before the app is imported, so tests never touch real data) and unit-tests the pure functions of `ai.py` directly; `tests/test_db_layer.py` (3 database-layer tests) unit-tests the persistence-mode selection in `db_layer.py`. At the time of writing the suite contains **26 automated tests**, and all of them pass:

```bash
python -m pytest tests/ -q
# 26 passed
```

The suite is organised in four groups: (i) end-to-end flow tests through HTTP requests, (ii) security regression tests added after a security audit of the application, (iii) unit tests of the scoring rules, and (iv) unit tests of database-layer mode selection.

### 9.2 Automated Test Cases

| # | Test | What it verifies | Expected result |
|---|---|---|---|
| 1 | `test_home_and_login_page` | Home, login and job-list pages load | HTTP 200 for `/`, `/login`, `/jobs` |
| 2 | `test_admin_login_dashboard` | TPO/admin can log in and reach the dashboard | Dashboard content present |
| 3 | `test_wrong_password` | Login with a wrong password is refused | "Invalid email or password" message |
| 4 | `test_student_apply_flow` | Eligible student applies to a job; application appears under My Applications; applying again is blocked | "Applied successfully", job listed, then "already applied" |
| 5 | `test_eligibility_blocks_low_cgpa` | Student below the CGPA cut-off is blocked from applying | "Not eligible" with reasons |
| 6 | `test_company_shortlist_flow` | Company sees the applicant for its job | Applicant name present on applicants page |
| 7 | `test_register_new_student` | A new student can register | Registration succeeds |
| 8 | `test_404_page` | Unknown URL handling | HTTP 404 with custom page |
| 9 | `test_protected_pages_redirect_when_logged_out` | Dashboard, profile, my-applications, new-job, applicants and interview pages require login | HTTP 302 redirect to `/login` for each |
| 10 | `test_csrf_required_for_post` | POST without CSRF token is rejected and does not log the user in | HTTP 400; dashboard still redirects to login |
| 11 | `test_short_password_rejected` | Password shorter than 6 characters is refused at registration | "at least 6 characters" message |
| 12 | `test_sql_injection_login_fails` | Classic SQL-injection login payload | Treated as invalid credentials |
| 13 | `test_company_cannot_change_other_companys_application_status` | IDOR/ownership: another company cannot change the status; the owning company can | HTTP 403 for the other company; HTTP 200 for the owner |
| 14 | `test_ats_score` | A complete resume scores well; a one-word resume scores lower; empty resume scores 0 | Score ≥ 60 for good resume; ordering holds; empty = 0 |
| 15 | `test_matching_and_gap` | Match percentage and skill-gap lists | 100% and 50% cases; matched/missing lists exact |
| 16 | `test_mock_interview` | Mock-interview generation | Exactly 5 non-empty questions |
| 17 | `test_eligibility_unit` | Eligibility rule in isolation | Eligible case true; low-CGPA case false with reasons |
| 18 | `test_expired_deadline_job_rejects_application` | Applying to a drive past its deadline; closed label in list and detail | "Applications closed", no application row created |
| 19 | `test_deadline_today_is_still_open` | Deadline day itself | Application succeeds |
| 20 | `test_malformed_deadline_does_not_crash_or_close_job` | Empty/malformed/hostile deadline values | Treated as no deadline, no crash |
| 21 | `test_exact_token_skill_matching` | JavaScript≠Java, C++≠C, Google Cloud≠Go, encoded look-alikes; synonyms JS/Golang still match | Exact-token results as specified |
| 22 | `test_ats_exact_token_and_keyword_stuffing` | JavaScript-only resume gets no Java credit; keyword-stuffed resume is capped | Missing-skill suggestion; stuffed score ≤ 59 |
| 23 | `test_seeded_applications_and_demo_polish` | Seeded applications populate company/admin screens; status dropdown shows current status | Placed seed present; correct selected option |
| 24 | `test_local_mode_by_default` | With no database environment variables set, `db_layer` selects local mode and a real SQLite connection works (create/insert/select round-trip) | Mode is `local`; inserted value read back correctly |
| 25 | `test_turso_mode_when_both_vars_set` | With both `TURSO_DATABASE_URL` and `TURSO_AUTH_TOKEN` set, `db_layer` selects Turso mode (mode selection only; Turso is not active in the live deployment) | Mode is `turso` |
| 26 | `test_half_configured_raises` | With only one Turso variable set, the configuration is reported as partial and connecting fails loudly instead of silently falling back | Mode is `partial`; `connect()` raises `RuntimeError` |

### 9.3 Manual / Demonstration Testing

In addition to the automated suite, the three role flows were exercised manually end to end: a seeded student logs in, sees recommendations ranked by match, opens a high-match job (match percentage, ATS score, suggestions), opens a partial-match job (missing skills with roadmap), generates mock-interview questions, applies and tracks the status; a student below a drive's CGPA cut-off is blocked with reasons; the company logs in, sees applicants sorted by ATS score and shortlists one, and the new status is immediately visible to the student; the TPO dashboard shows updated totals and the recent application. Edge cases checked manually include duplicate application, wrong-password login, registering with an existing email, posting a job without a title, and opening a non-existent job id (404).

### 9.4 Test Results

All 26 automated tests pass, covering the principal happy paths (register, login, apply, shortlist), the principal refusal paths (ineligible, duplicate, expired deadline, wrong password, short password), the security properties (CSRF, SQL injection, IDOR ownership, login-required redirects, custom 404), the scoring rules (ATS ordering and anti-keyword-stuffing cap, exact-token match percentage, skill gap, mock interview, eligibility) and database-layer mode selection (local by default, Turso only when both variables are set, loud error when half-configured). Known testing limitations are recorded honestly: the tests share one seeded test database and are therefore somewhat order-dependent, and some secondary paths (profile update, job creation form, interview page content, admin statistics values) are covered manually rather than by dedicated automated tests. Expanding the suite with isolated databases per test is listed in future scope.

---

## 10. Screenshots

Screenshots of the running application are stored in `docs/screenshots/` and reproduced below.

| # | Screen | File |
|---|---|---|
| 1 | Home page — statistics and latest drives | `docs/screenshots/01-home.png` |
| 2 | Login page | `docs/screenshots/02-login.png` |
| 3 | Student dashboard — ranked recommendations and applications | `docs/screenshots/03-student-dashboard.png` |
| 4 | Job list with personal match percentages | `docs/screenshots/04-jobs-list.png` |
| 5 | Job detail — match %, ATS score and suggestions | `docs/screenshots/05-job-detail-ats-match.png` |
| 6 | Job detail — skill gap, roadmap and eligibility | `docs/screenshots/06-job-detail-skill-gap.png` |
| 7 | My Applications — status tracking | `docs/screenshots/07-my-applications.png` |
| 8 | Mock-interview questions for a job | `docs/screenshots/08-mock-interview.png` |
| 9 | Company dashboard — own drives with applicant counts | `docs/screenshots/09-company-dashboard.png` |
| 10 | Applicants sorted by ATS score, with status update | `docs/screenshots/10-company-applicants.png` |
| 11 | TPO/Admin dashboard — statistics and recent applications | `docs/screenshots/11-tpo-admin-dashboard.png` |

![Home page](screenshots/01-home.png)

*Figure 10.1 — Home page.*

![Login page](screenshots/02-login.png)

*Figure 10.2 — Login page.*

![Student dashboard](screenshots/03-student-dashboard.png)

*Figure 10.3 — Student dashboard with ranked recommendations.*

![Job list](screenshots/04-jobs-list.png)

*Figure 10.4 — Job list with personal match percentages.*

![Job detail — ATS and match](screenshots/05-job-detail-ats-match.png)

*Figure 10.5 — Job detail: match percentage, ATS score and suggestions.*

![Job detail — skill gap](screenshots/06-job-detail-skill-gap.png)

*Figure 10.6 — Job detail: matched/missing skills, learning roadmap and eligibility verdict.*

![My Applications](screenshots/07-my-applications.png)

*Figure 10.7 — My Applications with status tracking.*

![Mock interview](screenshots/08-mock-interview.png)

*Figure 10.8 — Mock-interview questions generated for a job.*

![Company dashboard](screenshots/09-company-dashboard.png)

*Figure 10.9 — Company dashboard.*

![Company applicants](screenshots/10-company-applicants.png)

*Figure 10.10 — Applicants sorted by ATS score.*

![TPO/Admin dashboard](screenshots/11-tpo-admin-dashboard.png)

*Figure 10.11 — TPO/Admin dashboard with placement statistics.*

---

## 11. Limitations

The limitations below are stated plainly; several are conscious scope decisions for a one-semester, single-developer project, and each maps to an item in Future Scope.

1. **Rule-based intelligence, with heuristic limits.** Scores come from fixed rules and developer-chosen weights (60/25/15, 30% threshold), not from data. They are indicative guidance, not predictions of hiring outcomes. Skill matching is textual and exact-token based, with a small synonym table; it cannot recognise every synonym or spelling variant a student might write, and the rules check presence of skills and sections, not depth of experience — although an anti-keyword-stuffing cap prevents a mere keyword list from scoring highly.
2. **Resume as pasted text.** There is no PDF/DOCX upload or parsing; the student pastes resume text into the profile. This keeps the system simple and the scoring transparent, but real placement workflows exchange files.
3. **Self-reported data.** CGPA and skills are entered by the student and not verified against college records; a student could overstate them. Verification would require integration with the college's academic records or TPO approval of profiles.
4. **Open company registration.** Any visitor can register as a company; there is no TPO approval/verification step in this version, so the TPO must supervise company accounts manually before real use.
5. **No notifications.** Students and companies are not emailed or messaged about new drives or status changes; they must log in to see updates. There is also no forgot-password flow.
6. **Drive management is basic.** Deadlines are enforced and expired drives are labelled closed, but there is no job editing/deletion and no search/filter on the job list yet.
7. **Single-instance SQLite with whole-file sync.** Suitable for one placement cell at demo scale, but concurrent write load is limited: locally there is one SQLite file, and in production that whole file is blob-synced through Supabase with last-writer-wins semantics, so simultaneous writers on different instances could overwrite each other's changes. There is no replication/backup automation. The Turso/libSQL mode implemented in `db_layer.py` is not currently active; a larger deployment should activate Turso or move to PostgreSQL.
8. **Demo credentials and development secret.** The seeded accounts and the fallback secret key exist for demonstration and local running. Before any real or public deployment, demo passwords must be changed/removed and a strong `SECRET_KEY` environment variable set; this is documented in the project README.
9. **Interface simplicity.** Pages are functional server-rendered HTML with one stylesheet; there are no charts, progress visualisations or a dedicated mobile layout beyond basic responsiveness.
10. **Test coverage is focused, not exhaustive** (Section 9.4): main flows and security regressions are automated; some secondary paths rely on manual testing.

---

## 12. Future Scope

1. **Resume file upload and parsing** (PDF/DOCX) with text extraction feeding the same scoring rules, so students submit the actual file companies expect.
2. **Smarter text matching** — a larger synonym/skill taxonomy beyond the present alias table, and statistical similarity (for example TF-IDF with cosine similarity between resume and job description) as a complement to the exact-token rules. A trained ranking model would become feasible only after the college accumulates labelled application–outcome data over several placement seasons; until then, explainable rules remain the right tool.
3. **Notifications** — email (and optionally WhatsApp) alerts for new drives, application receipt and status changes; forgot-password by email.
4. **TPO controls** — company verification/approval, student profile verification against college records, drive moderation, placement reports exportable to CSV/PDF, and statistics charts (branch-wise placement, package distribution, drive-wise conversion).
5. **Drive lifecycle** — edit/delete/close drive, placement calendar, and search/filter/sort on the job list (deadline enforcement already exists).
6. **Preparation features** — mock-interview answer practice with rule-based feedback, question rotation weighted by missing skills, aptitude-test module, and previous-year company question collections.
7. **Scale and robustness** — activate the ready Turso/libSQL mode (or add PostgreSQL support) to replace whole-file blob-sync with a true multi-writer database, login rate-limiting, audit log of status changes, automated backups, and a responsive/mobile-friendly interface with match/ATS visual indicators.
8. **Testing depth** — isolated database per test, coverage of profile update/job creation/interview/admin paths, and deadline/edge-case regression tests as those features are added.

---

## 13. Conclusion

The AI Powered Placement & Career Management System successfully digitises the campus-placement workflow for the three parties who live it — students, companies and the TPO — and adds the guidance layer that manual placement and plain record-keeping systems lack. A student can see, before applying, a personal match percentage, an ATS-style resume score with concrete suggestions, the exact skills missing for a drive with a roadmap to learn them, a clear eligibility verdict, and mock-interview questions for preparation. A company receives applicants in a uniform, ATS-sorted list and manages statuses for its own drives only. The TPO sees placement totals and recent activity at a glance.

The project's "AI" is, by open design, a rule-based expert system: transparent weighted heuristics with no trained model and no external AI service. For a college placement cell this is a strength — every score is explainable to the student who receives it, the system runs at zero recurring cost (free-tier Vercel hosting with Supabase persistence, and fully offline locally), and its behaviour is predictable and testable. The implementation follows standard web-security practice (hashed passwords, CSRF tokens, parameterised SQL, ownership checks, safe session cookies) and is verified by 26 automated tests covering the main flows, security regressions and database-layer mode selection, in addition to manual end-to-end testing of all three roles. The system is deployed live at https://ai-placement-career-system.vercel.app.

The known limitations — pasted-text resume, self-reported CGPA/skills, open company registration, no notifications, single-instance SQLite with whole-file Supabase sync — are documented with a concrete future-scope path for each. As it stands, the system is a complete, demonstrable and honestly-scoped final-year project that solves a real problem of its own college environment.

---

## 14. Bibliography

1. Flask Documentation — *Flask Web Development, One Drop at a Time* (routing, sessions, templates, testing). Pallets Projects. https://flask.palletsprojects.com/
2. Jinja Documentation — template designer documentation (auto-escaping, template inheritance). Pallets Projects. https://jinja.palletsprojects.com/
3. Werkzeug Documentation — `werkzeug.security` password hashing utilities. Pallets Projects. https://werkzeug.palletsprojects.com/
4. SQLite Documentation — SQL syntax, foreign keys, constraints, `PRAGMA foreign_keys`. https://www.sqlite.org/docs.html
5. Python Documentation — `sqlite3`, `secrets`, `re` standard library modules. Python Software Foundation. https://docs.python.org/3/
6. OWASP Foundation — *Cross-Site Request Forgery (CSRF) Prevention Cheat Sheet*. https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html
7. OWASP Foundation — *SQL Injection Prevention Cheat Sheet* and *Password Storage Cheat Sheet*. https://cheatsheetseries.owasp.org/
8. OWASP Foundation — *OWASP Top 10 Web Application Security Risks* (broken access control / IDOR, injection, XSS). https://owasp.org/www-project-top-ten/
9. pytest Documentation — test fixtures, test client usage patterns. https://docs.pytest.org/
10. gunicorn Documentation — deploying Python WSGI applications. https://docs.gunicorn.org/
11. Russell, S. and Norvig, P. — *Artificial Intelligence: A Modern Approach*, Pearson. (Background on expert systems and rule-based reasoning as a branch of AI.)
12. Pressman, R. S. and Maxim, B. R. — *Software Engineering: A Practitioner's Approach*, McGraw-Hill. (SRS, feasibility study, design and testing methodology followed in this report.)
13. Elmasri, R. and Navathe, S. B. — *Fundamentals of Database Systems*, Pearson. (ER modelling, relational schema design and integrity constraints.)
14. Vercel Documentation — deploying Flask applications with the Flask framework preset. https://vercel.com/docs
15. Supabase Documentation — Postgres database, row-level security (RLS) and service-role access. https://supabase.com/docs
16. Turso Documentation — libSQL, the SQLite-compatible hosted database (ready mode in `db_layer.py`, not currently active). https://docs.turso.tech/

---

**[Student Name]** &nbsp;|&nbsp; Roll No.: [Roll No.] &nbsp;|&nbsp; [Department], [College Name] &nbsp;|&nbsp; Guide: [Guide Name] &nbsp;|&nbsp; Academic Year: [Academic Year]
