"""Use-case diagram — actors and use cases from app.py routes.

Student / Company / TPO-Admin. Run: python3 use-case-diagram.py
-> use-case-diagram.png
"""
from matplotlib.patches import Ellipse
from _style import canvas, save, box, line, actor, INK, BLUE, MUTED

fig, ax = canvas(
    "Use Case Diagram",
    "AI Powered Placement & Career Management System")

# system boundary
box(ax, 30, 4, 100, 86, face="white", edge=BLUE, lw=1.8, rounding=1.0, z=1)
ax.text(80, 87.5, "AI Powered Placement & Career Management System",
        ha="center", fontsize=12.5, fontweight="bold", color=BLUE, zorder=3)

STUDENT = [
    "Register / Login",
    "Manage Profile & Resume",
    "Browse Job Drives",
    "View Match % & ATS Score",
    "View Skill Gap & Roadmap",
    "Apply for Job",
    "Track My Applications",
    "Take Mock Interview",
]
COMPANY = [
    "Register / Login",
    "Post Job Drive",
    "View Applicants\n(ranked by ATS score)",
    "Shortlist / Reject /\nMark Placed",
]
TPO = [
    "Login",
    "View Placement\nStatistics",
    "View Recent\nApplications",
]


def use_case(cx, cy, label, rx=21, ry=4.2):
    ax.add_patch(Ellipse((cx, cy), rx * 2, ry * 2, facecolor="#eff4ff",
                         edgecolor=BLUE, linewidth=1.4, zorder=2))
    ax.text(cx, cy, label, ha="center", va="center", fontsize=10.5,
            color=INK, zorder=3, linespacing=1.3)
    return (cx, cy)


student_pts = [use_case(56, 81 - i * 9.8, u) for i, u in enumerate(STUDENT)]
company_pts = [use_case(104, 81 - i * 9.8, u) for i, u in enumerate(COMPANY)]
tpo_pts = [use_case(104, 36 - i * 9.8, u) for i, u in enumerate(TPO)]

# actors
actor(ax, 14, 52, "Student")
actor(ax, 146, 66, "Company")
actor(ax, 146, 22, "TPO / Admin", sub="(Training &\nPlacement Officer)")

for cx, cy in student_pts:
    line(ax, (18.5, 52), (cx - 21, cy), lw=1.1, color="#4b5563", z=1)
for cx, cy in company_pts:
    line(ax, (141.5, 66), (cx + 21, cy), lw=1.1, color="#4b5563", z=1)
for cx, cy in tpo_pts:
    line(ax, (141.5, 22), (cx + 21, cy), lw=1.1, color="#4b5563", z=1)

ax.text(80, 6.2,
        "Note: \u201cApply for Job\u201d <<include>> eligibility check "
        "(CGPA + 30% skill match) and ATS scoring.",
        ha="center", fontsize=10, color=MUTED)

save(fig, "use-case-diagram.png")
