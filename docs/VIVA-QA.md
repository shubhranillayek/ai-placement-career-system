# Viva Q&A — AI Powered Placement & Career Management System

**Student:** [Student Name] · **Roll No.:** [Roll No.] · **College:** [College Name] · **Guide:** [Guide Name]

37 questions. Short, honest answers — say them in your own words. The one rule: never claim a
trained ML model or an LLM. The "AI" here is a rule-based expert system, and
that is a defensible design choice when explained plainly.

---

## 1. The AI question (most important)

### Q1. AI kahan hai? Kaunsa model train kiya?
Sir/Ma'am, is project mein koi ML model train nahi kiya gaya hai aur koi LLM
API bhi use nahi hoti. "AI" yahan rule-based expert system hai — `ai.py` mein
weighted heuristic rules hain jo ATS score, job matching, skill-gap aur mock
interview questions generate karte hain. Ye classical AI ki expert-system
category hai: domain rules ko code mein encode karke decision support dena.

### Q2. Then why call it "AI Powered"? Isn't that overclaiming?
Fair point, Sir/Ma'am. Title mein "AI" isliye hai kyunki system sirf records
store nahi karta — woh resume ko score karta hai, jobs ko rank karta hai aur
missing skills par roadmap suggest karta hai. Lekin main clearly state karta
hoon ki ye rule-based hai, trained model nahi. Agar title ko aur precise karna
ho to "Smart Placement System with Rule-Based Career Guidance" zyada accurate
hoga.

### Q3. Why rule-based instead of ML/LLM?
Teen reasons: (1) Training data nahi hai — college ke paas labelled placement
data available nahi tha, bina data ke model train karna meaningless hota.
(2) Explainability — student ko exact reason milta hai ki score kam kyun hai,
black-box model ye nahi de sakta. (3) Cost aur offline chalna — koi API key,
koi per-request cost nahi, poora system laptop par chalta hai.

### Q4. What exactly does `ai.py` contain?
Saat pure functions hain: `parse_skills`, `match_percent`, `skill_gap`,
`roadmap_for`, `ats_score`, `mock_interview` aur `eligibility`. Pure matlab —
input do, output lo, database ya session se koi lena-dena nahi. Isi liye inhe
unit-test karna easy hai.

### Q5. How are mock interview questions generated?
Job ki required skills ke against ek template question bank hai — jaise Python
ke liye "lists vs tuples", SQL ke liye "second highest salary query". System
pehle skill-based questions leta hai, phir general HR questions se total 5
poore karta hai. Ye generation hai, lekin template-based hai, LLM-based nahi.

---

## 2. Scoring, matching and eligibility

### Q6. ATS score ka formula kya hai? 60/25/15 weights kyun?
Total 100 points: required-skill coverage 60, resume sections
(education/skills/projects/experience/contact, 5 each) 25, aur length +
action verbs 15. Skill coverage sabse zyada isliye, kyunki real ATS aur
recruiter dono pehle ye dekhte hain ki job ki skills resume mein hain ya nahi.
Sections completeness dikhate hain, aur length/verbs presentation quality.
Weights hand-picked heuristics hain — ye main accept karta hoon — lekin code
mein ek jagah defined hain, to TPO chahe to easily tune kar sakta hai.

### Q7. Job match percentage kaise calculate hota hai?
Required skills mein se kitni student ki skills mein mili, usi ka percentage.
Example: job ko Python, Flask, SQL, Git chahiye aur student ke paas 3 hain to
match 75%. Dashboard par recommended jobs isi percentage ke descending order
mein sorted hain.

### Q8. Eligibility mein 30% skill threshold kyun? 50% ya 100% kyun nahi?
100% rakhne se woh student bhi block ho jayega jo ek skill seekh kar ready ho
sakta hai — placement drive learning ka mauka bhi hota hai. 0% rakhne se har
student har job par apply karega aur company ko irrelevant applications
milengi. 30% ek balance hai: basic relevance guarantee hoti hai, lekin growth
ka chance bhi rehta hai. CGPA criteria iske saath alag se check hota hai.
Ye threshold bhi ek tunable heuristic hai, data-validated number nahi.

### Q9. Skill matching kaise hoti hai? "Java" aur "JavaScript" alag hain kya?
Skills comma-separated text se parse hokar lowercase tokens bante hain, aur
matching exact-token hai — poora token barabar hona chahiye, substring nahi.
Isliye "JavaScript" kabhi "Java" requirement ko match nahi karta, "C++" "C" ko
nahi, aur "Google Cloud" "Go" ko nahi. Multi-word skill ("Machine Learning")
tab match hoti hai jab uske tokens saath-saath, sahi order mein aayein. Ek
chhota synonym map bhi hai — JS = JavaScript, ML = Machine Learning,
Postgres = PostgreSQL — taaki common short forms miss na hon.

### Q10. Can a student game the ATS score by stuffing keywords?
Pehle ye weakness thi, isliye anti-stuffing check add kiya: agar resume sirf
repeated keywords ki list lage — koi descriptive sentence nahi, ya unique-word
ratio bahut kam — to score 59 par cap ho jata hai aur suggestion milta hai ki
projects ko full sentences mein describe karo. Phir bhi system text hi check
karta hai, knowledge verify nahi karta, isliye score "guidance" hai, final
selection criteria nahi. Asli skill test company interview mein hota hai.

### Q11. Skill-gap aur roadmap kaise kaam karta hai?
`skill_gap` matched aur missing skills ki do lists deta hai. Har missing skill
ke liye `roadmap_for` ek learning suggestion deta hai — common skills
(Python, SQL, Flask, React, Docker aadi) ke liye ready roadmap text hai, baaki
ke liye ek generic "fundamentals seekho, tutorial karo, chhota project banao"
suggestion generate hota hai.

### Q12. Deadline kaise enforce hoti hai?
Job ki deadline ISO date (YYYY-MM-DD) mein store hoti hai. Apply route sabse
pehle `job_expired()` se check karta hai: deadline aaj se pehle ki hai to
"Applications closed" message ke saath apply block ho jata hai. Deadline wala
din khud open rehta hai — us din apply kar sakte hain. Expired drives listing
mein neeche chali jati hain aur expired mark hoti hain. Agar deadline empty ya
galat format mein ho to system crash nahi karta, use "no deadline" maanta hai.
Teeno cases ke automated tests hain: expired reject, deadline-today open,
malformed deadline safe.

---

## 3. Technology choices

### Q13. Why Flask and not Django / PHP / Node?
Flask lightweight hai aur is project ka scope — 14 routes, 3 roles — uske liye
perfect hai. Django ka admin/ORM overhead yahan zaroorat se zyada hota. Flask
mein routing, sessions aur Jinja templates clearly dikhte hain, jo seekhne aur
explain karne dono ke liye achha hai. PHP bhi chal sakta tha, lekin Python
meri primary language hai aur AI helpers bhi Python mein natural lage.

### Q14. Why SQLite and not MySQL/PostgreSQL?
Schema SQLite ka hai — ek college placement cell ka load chhota hota hai
(kuch sau students, kuch companies), SQLite zero-configuration hai aur local
demo bina database server setup ke chalta hai. Lekin production mein data
sirf local file mein nahi rehta: `db_layer.py` poori SQLite file ko Supabase
ki `placement_state` table mein blob-sync karta hai (RLS on), isliye Vercel
par redeploy ke baad bhi data bana rehta hai. Honest limitation ye hai ki ye
last-writer-wins, demo-scale setup hai — heavy concurrent writes ke liye
suitable nahi. Us scale ke liye Turso/libSQL mode code mein ready hai
(Q37 dekho), aur usse aage PostgreSQL migration future scope hai.

### Q15. Frontend mein kya use kiya? React kyun nahi?
Server-rendered Jinja2 templates aur plain CSS — koi build step nahi. Is
project mein pages form-based hain, heavy interactivity nahi chahiye thi.
Server rendering se auth aur CSRF handling simple rehta hai. React tab justify
hota jab rich dashboard/charts chahiye hote; woh future improvement hai.

### Q16. Application ka structure samjhao.
Teen main Python files: `app.py` — routes, auth, CSRF, database init aur seed
data; `ai.py` — saari scoring/matching logic; `db_layer.py` — persistence
(local SQLite / Supabase blob-sync / Turso-ready mode, env vars se select
hota hai).
`templates/` mein 15 Jinja templates, `static/style.css`, aur `tests/` mein
pytest suite. Logic aur web layer alag rakhne se testing aur viva explanation
dono easy hote hain.

### Q17. Sessions kaise handle hote hain?
Flask ka signed cookie session. Login par `session["user_id"]` set hota hai,
har request par `current_user()` database se user load karta hai. Cookie
HttpOnly hai (JavaScript access nahi kar sakta) aur SameSite=Lax hai. Logout
par poora session clear ho jata hai. Session cookie `SECRET_KEY` se sign hoti
hai, isliye user apna user_id khud badal nahi sakta.

---

## 4. Security

### Q18. Passwords kaise store hote hain? Encryption ya hashing?
Hashing, encryption nahi. Werkzeug ka `generate_password_hash` (scrypt-based)
use hota hai — password one-way hash mein store hota hai, wapas original
password nahi nikala ja sakta. Login par `check_password_hash` entered
password ko hash se verify karta hai. Database leak ho jaye tab bhi passwords
directly nahi milte. Minimum password length 6 characters bhi enforced hai.

### Q19. CSRF kya hai aur tumne kaise roka?
Cross-Site Request Forgery — attacker ki website logged-in user ke browser se
chupke se form submit karwa de. Har session mein ek random CSRF token
(`secrets.token_hex`) generate hota hai, har POST form mein hidden field ke
roop mein jata hai, aur server `before_request` mein `secrets.compare_digest`
se verify karta hai. Token missing ya galat ho to request 400 error ke saath
reject ho jati hai. Ye global gate hai — koi POST route isse bypass nahi
karta.

### Q20. IDOR kya hai? Tumhare system mein kahan check hai?
Insecure Direct Object Reference — URL mein ID badal kar dusre ka data access
karna. Example: Company A, Company B ki job ke applicants dekhne ki koshish
kare. Applicants page aur status-update dono par ownership check hai: agar
job ka `company_user_id` logged-in company se match nahi karta (aur user admin
nahi hai) to 403 Forbidden. Iske liye automated test bhi hai.

### Q21. SQL injection kaise roka?
Saari queries parameterised hain — values `?` placeholder se jaati hain, SQL
string mein kabhi concatenate nahi hoti. Database driver value ko hamesha
data samajhta hai, SQL code nahi. Test suite mein SQL-injection login attempt
(`' OR 1=1 --` type input) ka test hai jo fail hona verify karta hai.

### Q22. Role-based access kaise kaam karta hai? Koi student company ban sakta hai?
Teen roles hain: student, company, admin (TPO). `login_required(role)`
decorator har protected route par role check karta hai, galat role par 403.
Registration mein role whitelist hai — koi `role=admin` bhejkar admin nahi ban
sakta, woh student mein coerce ho jata hai. Limitation: company
self-registration par abhi approval/verification nahi hai — koi bhi company
account bana sakta hai. TPO approval flow future scope hai.

### Q23. XSS se protection hai?
Haan, Jinja2 templates by default autoescape karte hain — user input HTML ke
roop mein render nahi hota, text ke roop mein dikhta hai. Iske alawa Flask
debug mode off hai aur app localhost (127.0.0.1) par bind hoti hai.

### Q24. CGPA student khud bharta hai — koi 10.0 likh de to?
Server CGPA ko parse karke 0–10 range mein clamp karta hai, to 15 ya negative
value nahi ja sakti. Lekin self-reported CGPA verify nahi hota — ye ek honest
limitation hai. Real deployment mein TPO/college records se verification ya
marksheet upload chahiye hoga.

---

## 5. Database design

### Q25. Database mein kitni tables hain? Relations samjhao.
Paanch tables: `users` (email, password hash, role), `student_profiles`
(roll, dept, CGPA, skills, resume text), `company_profiles`, `jobs`
(company, title, CTC, minimum CGPA, required skills, deadline) aur
`applications` (student, job, status, ATS score). Profiles `users` se
one-to-one hain, jobs company se many-to-one, applications student aur job
dono se judi hain. Foreign keys ON hain.

### Q26. Ek student ek hi job par do baar apply kar de to?
`applications` table par `UNIQUE(student_user_id, job_id)` constraint hai.
Doosri baar apply karne par database IntegrityError deta hai, jise code catch
karke "You have already applied to this job" message dikhata hai. Ye check
application logic par nahi, database constraint par hai — isliye race
condition mein bhi duplicate nahi ban sakta.

### Q27. Application status ka flow kya hai?
Applied → Shortlisted / Rejected → Placed. Company apni job ke applicants ko
ATS score ke descending order mein dekhti hai aur status update karti hai.
Student ko updated status apne "My Applications" page par turant dikhta hai.
Status values whitelist se validate hoti hain, arbitrary status set nahi ho
sakta.

---

## 6. Testing

### Q28. Testing kaise ki? Kitne tests hain?
pytest se 26 automated tests hain, `python -m pytest tests/ -q` se chalte
hain aur sab pass hote hain. Inmein 3 tests `db_layer.py` ke hain: bina env
vars ke local SQLite mode, dono Turso env vars set hon to Turso mode select
hona, aur half-configured setup par silent fallback ki jagah error raise
hona. Baaki coverage: home/login pages, admin dashboard,
wrong password, student apply flow, low-CGPA eligibility block, company
shortlist flow, registration, 404 page, logged-out redirect, CSRF rejection,
short password, SQL-injection login, IDOR ownership check, deadline
enforcement (expired/today/malformed), exact-token matching, keyword-stuffing
cap, aur `ai.py` ke unit tests — ATS score, matching/skill-gap, mock
interview, eligibility.

### Q29. Tests ki limitations kya hain?
Tests ek shared test database use karte hain, isliye kuch order-dependence
hai. Profile update, job creation aur admin dashboard ke dedicated tests abhi
nahi hain. Ye main accept karta hoon — suite happy paths aur security
regressions prove karti hai, 100% coverage claim nahi karti.

---

## 7. Limitations and future scope

### Q30. PDF resume upload kyun nahi hai?
Scope decision tha: resume paste-text ke roop mein liya jata hai, taaki
parsing ki complexity ke bina scoring logic par focus rahe. Ye sabse expected
missing feature hai, main jaanta hoon. Future mein PyPDF2 se PDF upload +
text extraction add karke wahi ATS scoring reuse hogi.

### Q31. Email alerts kyun nahi hain?
Abhi notifications in-app hi hain — student dashboard par status dikhta hai.
Email ke liye SMTP setup aur credentials management chahiye, jo is phase ke
scope se bahar rakha. Future scope mein new drive aur status change par
email/WhatsApp notification plan hai.

### Q32. System ki sabse badi limitations batao.
(1) AI rule-based hai — score guidance hai, guarantee nahi. (2) Company
verification/approval nahi hai. (3) CGPA self-reported hai. (4) Production
database Supabase blob-sync hai — last-writer-wins, demo scale; heavy
concurrent writes ya bade scale ke liye nahi (Turso mode ready hai, active
nahi). (5) PDF upload aur email alerts nahi hain. (6) Synonym map chhota
hai — har skill ka har short form cover nahi hota.

### Q33. Future scope kya hai?
PDF resume upload + parsing, bada synonym/skill taxonomy, company approval
flow, email/WhatsApp notifications,
`db_layer.py` ko Turso/libSQL par switch karna (code ready hai, sirf env
vars set karne hain) ya PostgreSQL migration, TPO reports export (CSV/PDF),
placement statistics
charts, aur agar labelled data mile to TF-IDF/cosine-similarity based semantic
matching — jo rule-based system ko data-driven banayega.

### Q34. Agar 10,000 students ek saath use karein to kya hoga?
Current setup — Vercel par Flask + Supabase blob-sync (last-writer-wins) —
us load ke liye nahi hai; ek saath bahut saare writes ek dusre ko overwrite
kar sakte hain. Pehle `db_layer.py` ka ready Turso/libSQL mode on karna
hoga (proper row-level database), phir PostgreSQL, connection pooling aur
caching. Ek college ke placement cell (kuch sau users) ke liye current
design sufficient hai; scale karne ka raasta clear hai, lekin woh is
project ke scope se bahar hai.

---

## 8. Hosting and database persistence

### Q35. Host kahan hai? Live demo kaise chalega?
System Vercel par hosted hai — Vercel ka Flask preset `app.py` ko serve
karta hai, koi alag server maintain nahi karna padta. Live demo seedha
browser mein khulta hai: https://ai-placement-career-system.vercel.app —
wahan seeded student/company/TPO accounts se poora flow dikhaya ja sakta
hai (ranked jobs → ATS score → apply → company shortlist → TPO totals).
Internet na ho to wahi code laptop par local bhi chalta hai
(`python app.py`, local SQLite ke saath), to demo ke liye do raaste hain.

### Q36. Database kahan save hota hai, data reset hoga kya?
Local run mein data ek SQLite file (`placement.db`) mein rehta hai.
Production (Vercel) mein serverless filesystem permanent nahi hoti, isliye
`db_layer.py` poori SQLite file ko Supabase ki `placement_state` table mein
blob ke roop mein sync karta hai — table par RLS on hai, sirf service role
access kar sakta hai. Har commit par updated file wapas upload ho jati hai.
Isi liye data reset nahi hota: ye verify bhi kiya gaya hai — naya account
register karke redeploy karne ke baad bhi wahi login kaam karta raha.
Honest limit: ye last-writer-wins hai, matlab ek hi samay par do writes
aayein to baad wali jeetegi — demo scale ke liye theek hai, bade concurrent
load ke liye nahi.

### Q37. Supabase kyun use kiya, Turso kyun nahi?
Dono ke liye code `db_layer.py` mein ready hai. Turso/libSQL mode tab on
hota hai jab `TURSO_DATABASE_URL` aur `TURSO_AUTH_TOKEN` dono env vars set
hon — woh asal row-level SQLite-compatible database hai aur scale ke liye
behtar raasta hai. Lekin abhi active Supabase blob-sync hai, kyunki uske
credentials available the aur usi se persistence live verify ho gayi.
Turso live hai, ye main claim nahi karta — token milte hi sirf env vars set
karne se switch ho jayega, `app.py` ki SQL badalni nahi padegi. Half-set
configuration (sirf ek var) par code chup-chaap local fallback nahi leta,
error raise karta hai — iske tests bhi hain (Q28).

---

## Demo tips (for the student)

- Demo hamesha seeded student account se karo jiska profile/resume bhara ho —
  fresh registration par resume empty hoga, ATS 0 aayega aur eligibility block
  dikhega.
- Flow: Home stats → student login → ranked recommendations → job detail
  (match %, ATS score, skill-gap, roadmap) → mock interview → apply → company
  login → applicants ATS order mein → shortlist → student side status change →
  TPO dashboard.
- Viva day par pehle live link kholo
  (https://ai-placement-career-system.vercel.app); internet slow/na ho to
  laptop par local run (`python app.py`) backup rakho.
- Jo feature nahi hai (PDF upload, email, trained model), use seedha
  limitation bolo — examiner ko honesty zyada impress karti
  hai, bluff pakda jata hai.
