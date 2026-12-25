"""Deployment architecture diagram.

Live path (top row): Browser -> Vercel (Flask app.py) -> db_layer.py
-> Supabase placement_state table (whole SQLite file, blob-sync).
Bottom row: local SQLite mode and the Turso/libSQL mode that is
implemented in db_layer.py but NOT currently active.
Style: shared helpers in _style.py (same palette/canvas as other diagrams).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _style import canvas, save, box, arrow, BLUE, INK, MUTED, LIGHT, BORDER, GREEN, AMBER
from matplotlib.patches import FancyBboxPatch

fig, ax = canvas(
    "Deployment Architecture",
    "Live demo: https://ai-placement-career-system.vercel.app",
)


def node(x, y, w, h, title, lines, face="white", edge=BORDER, title_color=INK):
    box(ax, x, y, w, h, face=face, edge=edge, lw=1.6)
    ax.text(x + w / 2, y + h - 4.2, title, ha="center", va="center",
            fontsize=12.5, fontweight="bold", color=title_color, zorder=3)
    ax.text(x + w / 2, y + h / 2 - 3.6, lines, ha="center", va="center",
            fontsize=9.5, color=MUTED, zorder=3, linespacing=1.45)


# --- Live production path (top row) ---
node(3, 60, 28, 24, "Web Browser",
     "Student / Company\nTPO / Visitor\nHTML + CSS, CSRF forms",
     face=LIGHT, edge=BLUE)
node(41, 60, 34, 24, "Vercel Hosting",
     "Flask framework preset\nserves app.py\n(+ ai.py rule engine)",
     face=LIGHT, edge=BLUE)
node(85, 60, 28, 24, "db_layer.py",
     "Chooses persistence\nmode from\nenvironment variables")
node(123, 60, 34, 24, "Supabase",
     "placement_state table\nwhole SQLite file\n(blob-sync, RLS on)",
     face="#f0fdf4", edge=GREEN)

arrow(ax, (31, 72), (41, 72), "HTTPS", label_dy=2.6)
arrow(ax, (75, 72), (85, 72), "connect()", label_dy=2.6)
arrow(ax, (113, 72), (123, 72), "sync", label_dy=2.6)

ax.text(80, 87.5, "PRODUCTION (live)", ha="center", va="center",
        fontsize=10, fontweight="bold", color=GREEN)

# --- Other persistence modes (bottom row) ---
node(28, 24, 40, 20, "Local Mode (default)",
     "SQLite file placement.db\ncreated + seeded on first run")

# Turso: dashed border = implemented, not active
ax.add_patch(FancyBboxPatch(
    (84, 24), 44, 20,
    boxstyle="round,pad=0,rounding_size=1.2",
    facecolor="#fffbeb", edgecolor=AMBER, linewidth=1.6,
    linestyle=(0, (4, 2)), zorder=2))
ax.text(106, 39.8, "Turso / libSQL — READY", ha="center", va="center",
        fontsize=12.5, fontweight="bold", color=AMBER, zorder=3)
ax.text(106, 31.4,
        "Activates only if TURSO_DATABASE_URL\n+ TURSO_AUTH_TOKEN are set\n(not currently active)",
        ha="center", va="center", fontsize=9.5, color=MUTED,
        zorder=3, linespacing=1.45)

arrow(ax, (92, 60), (56, 44), "no DB env vars", label_pos=0.45, label_dy=2.4)
arrow(ax, (103, 60), (106, 44), "both Turso vars", label_pos=0.5, label_dy=2.4)

ax.text(80, 16.5,
        "On Vercel without database variables, SQLite falls back to /tmp and resets on cold start —\n"
        "which is why production persistence uses the Supabase blob-sync above (demo scale, last-writer-wins).",
        ha="center", va="center", fontsize=9.5, color=MUTED, linespacing=1.5)

save(fig, "deployment-architecture.png")
