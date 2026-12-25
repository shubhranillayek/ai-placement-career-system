"""DFD Level 0 (context diagram) — whole system as one process.

Actors/flows match app.py routes: Student, Company, TPO/Admin.
Run:  python3 dfd-level-0.py   ->   dfd-level-0.png
"""
from _style import canvas, save, entity, process, arrow, BLUE, INK

fig, ax = canvas(
    "Data Flow Diagram — Level 0 (Context Diagram)",
    "AI Powered Placement & Career Management System")

# central process
process(ax, 80, 50, 27, 15, "0.0",
        "AI Powered Placement\n& Career Management\nSystem")

# external entities
entity(ax, 4, 66, 30, 13, "Student")
entity(ax, 4, 22, 30, 13, "Company")
entity(ax, 126, 44, 30, 13, "TPO / Admin")

# Student <-> system (parallel pair, no crossing)
arrow(ax, (34, 76), (60, 60), "profile, resume text,\nskills, job applications",
      label_pos=0.38, label_dy=5.0)
arrow(ax, (55, 54), (34, 68.5),
      "recommended jobs, match %,\nATS score, skill-gap roadmap,\napplication status, mock questions",
      label_pos=0.5, label_dy=-7.0)

# Company <-> system (parallel pair, no crossing)
arrow(ax, (34, 33), (58, 45), "job postings (title, CTC,\nrequired skills, deadline),\nstatus updates",
      label_pos=0.22, label_dy=5.0)
arrow(ax, (54, 40), (34, 26),
      "applicant list ranked\nby ATS score",
      label_pos=0.52, label_dy=-5.5)

# TPO/Admin <-> system
arrow(ax, (126, 54), (107, 54), "login,\nmonitoring request",
      label_pos=0.5, label_dy=4.2)
arrow(ax, (107, 46), (126, 46),
      "placement statistics,\nrecent applications",
      label_pos=0.5, label_dy=-4.6)

ax.text(80, 6,
        "One process = the complete Flask + SQLite web application. "
        "Level 1 decomposes it into its sub-processes.",
        ha="center", fontsize=10.5, color="#6b7280")

save(fig, "dfd-level-0.png")
