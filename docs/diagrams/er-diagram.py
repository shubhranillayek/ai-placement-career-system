"""ER diagram — generated from the actual SQLite schema in app.py (init_db).

Tables: users, student_profiles, company_profiles, jobs, applications.
Run:  python3 er-diagram.py   ->   er-diagram.png
"""
from _style import canvas, save, box, line, BLUE, INK, MUTED, LIGHT, BORDER

# (name, x, top_y, width, [(field, type, tag), ...])
TABLES = [
    ("student_profiles", 2, 90, 46, [
        ("user_id", "INTEGER", "PK, FK"),
        ("roll", "TEXT", ""),
        ("dept", "TEXT", ""),
        ("year", "TEXT", ""),
        ("cgpa", "REAL", ""),
        ("skills", "TEXT", ""),
        ("resume_text", "TEXT", ""),
    ]),
    ("users", 57, 90, 46, [
        ("id", "INTEGER", "PK"),
        ("email", "TEXT", "UNIQUE"),
        ("password_hash", "TEXT", ""),
        ("role", "TEXT", "student/company/admin"),
        ("name", "TEXT", ""),
        ("created_at", "TEXT", ""),
    ]),
    ("company_profiles", 112, 90, 46, [
        ("user_id", "INTEGER", "PK, FK"),
        ("company_name", "TEXT", ""),
        ("website", "TEXT", ""),
        ("about", "TEXT", ""),
    ]),
    ("applications", 14, 46, 52, [
        ("id", "INTEGER", "PK"),
        ("student_user_id", "INTEGER", "FK -> users.id"),
        ("job_id", "INTEGER", "FK -> jobs.id"),
        ("status", "TEXT", "Applied/Shortlisted/\nRejected/Placed"),
        ("ats_score", "INTEGER", ""),
        ("applied_at", "TEXT", ""),
    ]),
    ("jobs", 94, 52, 58, [
        ("id", "INTEGER", "PK"),
        ("company_user_id", "INTEGER", "FK -> users.id"),
        ("title", "TEXT", ""),
        ("role", "TEXT", ""),
        ("description", "TEXT", ""),
        ("ctc", "TEXT", ""),
        ("eligibility_cgpa", "REAL", ""),
        ("required_skills", "TEXT", ""),
        ("deadline", "TEXT", ""),
        ("created_at", "TEXT", ""),
    ]),
]

HEADER_H = 5.2
ROW_H = 3.55


def draw_table(ax, name, x, top, w, fields):
    h = HEADER_H + ROW_H * len(fields)
    y = top - h
    box(ax, x, y, w, h, face="white", edge=BORDER, lw=1.5, rounding=0.8)
    # header band
    from matplotlib.patches import Rectangle
    ax.add_patch(Rectangle((x + 0.3, top - HEADER_H), w - 0.6, HEADER_H - 0.3,
                           facecolor=BLUE, edgecolor="none", zorder=3))
    ax.text(x + w / 2, top - HEADER_H / 2, name, ha="center", va="center",
            fontsize=13, fontweight="bold", color="white", zorder=4)
    for i, (field, typ, tag) in enumerate(fields):
        ry = top - HEADER_H - ROW_H * (i + 0.5)
        if i % 2 == 1:
            box(ax, x + 0.4, ry - ROW_H / 2, w - 0.8, ROW_H, face=LIGHT,
                edge="none", rounding=0.2, z=2)
        bold = "PK" in tag or "FK" in tag
        ax.text(x + 2, ry, field, ha="left", va="center", fontsize=10.5,
                fontweight="bold" if bold else "normal", color=INK, zorder=4)
        ax.text(x + w * 0.44, ry, typ, ha="left", va="center", fontsize=9.5,
                color=MUTED, zorder=4)
        if tag:
            ax.text(x + w - 2, ry, tag, ha="right", va="center", fontsize=8.2, linespacing=1.15,
                    color=BLUE, zorder=4)
    return y  # bottom


def rel(ax, p1, p2, card1, card2, label, label_xy):
    line(ax, p1, p2, color=INK, lw=1.5)
    ax.text(p1[0] + (3 if p2[0] > p1[0] else -3), p1[1] + 2.4, card1,
            ha="center", fontsize=11, fontweight="bold", color=INK)
    ax.text(p2[0] + (-3 if p2[0] > p1[0] else 3), p2[1] + 2.4, card2,
            ha="center", fontsize=11, fontweight="bold", color=INK)
    ax.text(label_xy[0], label_xy[1], label, ha="center", va="center",
            fontsize=10, style="italic", color=INK,
            bbox=dict(facecolor="white", edgecolor="none", pad=1.5), zorder=5)


fig, ax = canvas(
    "Entity-Relationship Diagram",
    "AI Powered Placement & Career Management System  ·  SQLite schema (app.py)")

bottoms = {}
for name, x, top, w, fields in TABLES:
    bottoms[name] = draw_table(ax, name, x, top, w, fields)

# users 1-1 student_profiles / company_profiles
for gx in (52.5, 107.5):
    line(ax, (gx - 4.5, 78), (gx + 4.5, 78), lw=1.5)
    ax.text(gx - 2.6, 79.6, "1", fontsize=11, fontweight="bold", ha="center")
    ax.text(gx + 2.6, 79.6, "1", fontsize=11, fontweight="bold", ha="center")
    ax.text(gx, 72.5, "has\nprofile", fontsize=9, style="italic",
            ha="center", va="center", linespacing=1.25)
# users (company) 1-N jobs : from users bottom down to jobs top
line(ax, (95, bottoms["users"]), (95, 57), lw=1.5)
line(ax, (95, 57), (123, 57), lw=1.5)
line(ax, (123, 57), (123, 52), lw=1.5)
ax.text(91.5, bottoms["users"] - 3, "1", fontsize=11, fontweight="bold")
ax.text(126.5, 54, "N", fontsize=11, fontweight="bold")
ax.text(109, 59.5, "posts (company)", ha="center", fontsize=10,
        style="italic", bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
# users (student) 1-N applications
line(ax, (65, bottoms["users"]), (65, 51), lw=1.5)
line(ax, (65, 51), (40, 51), lw=1.5)
line(ax, (40, 51), (40, 46), lw=1.5)
ax.text(68.5, bottoms["users"] - 3, "1", fontsize=11, fontweight="bold")
ax.text(43.5, 48.2, "N", fontsize=11, fontweight="bold")
ax.text(52.5, 53.5, "submits (student)", ha="center", fontsize=10,
        style="italic", bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
# jobs 1-N applications
rel(ax, (94, 34), (66, 34), "1", "N", "receives", (80, 37.5))

ax.text(40, bottoms["applications"] - 4.5,
        "UNIQUE (student_user_id, job_id) — one application per student per job",
        ha="center", fontsize=10, color=BLUE)
ax.text(80, 2.5,
        "PK = Primary Key   ·   FK = Foreign Key   ·   role decides which profile table a user has",
        ha="center", fontsize=10.5, color=MUTED)

save(fig, "er-diagram.png")
