"""DFD Level 1 — decomposition of process 0.0.

Processes map to app.py route groups + ai.py helpers; data stores are
the five SQLite tables. Run:  python3 dfd-level-1.py  ->  dfd-level-1.png
"""
from _style import canvas, save, entity, process, store, arrow

fig, ax = canvas(
    "Data Flow Diagram — Level 1",
    "AI Powered Placement & Career Management System  ·  "
    "processes = app.py routes + ai.py  ·  stores = SQLite tables")

# external entities (left)
entity(ax, 2, 70, 24, 17, "Student")
entity(ax, 2, 37, 24, 17, "Company")
entity(ax, 2, 6, 24, 16, "TPO / Admin")

# processes (middle column)
process(ax, 64, 82, 18, 6.2, "1.0", "Authentication\n& Profile")
process(ax, 64, 68.5, 18, 6.2, "2.0", "Job Posting\n& Browsing")
process(ax, 64, 55, 18, 6.2, "3.0", "AI Matching, ATS\n& Skill-Gap (ai.py)")
process(ax, 64, 41.5, 18, 6.2, "4.0", "Application &\nShortlisting")
process(ax, 64, 28, 18, 6.2, "5.0", "Mock Interview\nGenerator")
process(ax, 64, 14.5, 18, 6.2, "6.0", "TPO Monitoring\n& Reports")

# data stores (right)
store(ax, 114, 82, 44, 7, "D1", "users")
store(ax, 114, 73, 44, 7, "D2", "student_profiles")
store(ax, 114, 64, 44, 7, "D3", "company_profiles")
store(ax, 114, 55, 44, 7, "D4", "jobs")
store(ax, 114, 46, 44, 7, "D5", "applications")

# --- entity <-> process flows (labels kept clear of the lines) ---
arrow(ax, (26, 83), (46, 83), "register / login, profile + resume",
      label_pos=0.58, label_dy=2.8, fontsize=9)
arrow(ax, (26, 75), (47, 69.5), "browse job drives",
      label_pos=0.5, label_dy=3.0, fontsize=9)
arrow(ax, (48, 52), (26, 71.5), "match %, ATS score, skill-gap roadmap",
      label_pos=0.5, label_dy=3.6, fontsize=9)
arrow(ax, (26, 70.5), (47, 43.5), "apply for job / track status",
      label_pos=0.45, label_dy=-3.6, fontsize=9, both=True)
arrow(ax, (48, 26), (26, 70), "mock interview questions",
      label_pos=0.16, label_dy=-3.8, fontsize=9)
arrow(ax, (26, 51), (47, 66.5), "post job drive",
      label_pos=0.5, label_dy=3.2, fontsize=9)
arrow(ax, (26, 41.5), (46, 41.5), "applicants (ATS-ranked), status updates",
      label_pos=0.58, label_dy=-3.2, fontsize=9, both=True)
arrow(ax, (26, 14.5), (46, 14.5), "placement statistics, recent applications",
      label_pos=0.62, label_dy=3.2, fontsize=9, both=True)

# --- process <-> data store flows ---
arrow(ax, (82, 84), (114, 85.5), "credentials", label_dy=2.6, fontsize=9, both=True)
arrow(ax, (82, 80), (114, 76.5), "profile data", label_dy=-3.0, fontsize=9, both=True)
arrow(ax, (82, 70.5), (114, 67.5), "company profile", label_pos=0.32, label_dy=3.0, fontsize=9, both=True)
arrow(ax, (82, 66.5), (114, 58.5), "job details", label_dy=-3.0, fontsize=9, both=True)
arrow(ax, (80, 58), (114, 74), "skills, CGPA, resume text",
      label_pos=0.78, label_dy=3.6, fontsize=9, both=True)
arrow(ax, (82, 53), (114, 56), "required skills, eligibility CGPA",
      label_pos=0.38, label_dy=-3.6, fontsize=9, both=True)
arrow(ax, (82, 43.5), (114, 49.5), "application + ATS score, status",
      label_pos=0.68, label_dy=4.4, fontsize=9, both=True)
arrow(ax, (80, 31), (114, 55), "job skills for questions",
      label_pos=0.62, label_dy=-3.8, fontsize=9, both=True)
arrow(ax, (80, 17.5), (114, 47), "counts: students, companies, drives, placed",
      label_pos=0.42, label_dy=-6.8, fontsize=9, both=True)

# --- process -> process: eligibility gate before an application is saved ---
arrow(ax, (76, 49.2), (76, 47.4), "", fontsize=9)
ax.text(50, 48.3, "eligibility result (CGPA + 30% skill match)",
        ha="center", fontsize=9,
        bbox=dict(facecolor="white", edgecolor="none", pad=1.5), zorder=5)

ax.text(136, 36, "D1–D5 are the five tables\nof the SQLite database\n(see ER diagram).",
        ha="center", fontsize=10, color="#6b7280", linespacing=1.5)
ax.text(80, 3.2,
        "Apply flow: 2.0 browse → 3.0 eligibility + ATS check → 4.0 application saved in D5 → company shortlists in 4.0.",
        ha="center", fontsize=10.5, color="#6b7280")

save(fig, "dfd-level-1.png")
