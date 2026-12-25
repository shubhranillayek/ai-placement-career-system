"""Shared drawing helpers for the placement-system diagrams.

Palette matches static/style.css (blue #1d4ed8, ink #1f2937).
All diagrams are drawn on a 160 x 100 coordinate canvas and saved
at 200 dpi, so text stays readable when printed in the project report.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Ellipse, Circle, FancyArrowPatch
import os

BLUE = "#1d4ed8"
INK = "#1f2937"
MUTED = "#6b7280"
LIGHT = "#eff4ff"
BORDER = "#b9c8e8"
GREEN = "#15803d"
AMBER = "#b45309"

HERE = os.path.dirname(os.path.abspath(__file__))


def canvas(title, subtitle=""):
    fig, ax = plt.subplots(figsize=(16, 10))
    ax.set_xlim(0, 160)
    ax.set_ylim(0, 100)
    ax.axis("off")
    fig.patch.set_facecolor("white")
    ax.text(80, 97.5, title, ha="center", va="top", fontsize=21,
            fontweight="bold", color=INK)
    if subtitle:
        ax.text(80, 93.6, subtitle, ha="center", va="top", fontsize=11.5, color=MUTED)
    return fig, ax


def save(fig, name):
    path = os.path.join(HERE, name)
    fig.savefig(path, dpi=200, facecolor="white")
    plt.close(fig)
    print("wrote", path)


def box(ax, x, y, w, h, face="white", edge=BORDER, lw=1.4, rounding=1.2, z=2):
    p = FancyBboxPatch((x, y), w, h,
                       boxstyle=f"round,pad=0,rounding_size={rounding}",
                       facecolor=face, edgecolor=edge, linewidth=lw, zorder=z)
    ax.add_patch(p)
    return p


def arrow(ax, p1, p2, label="", color=INK, lw=1.3, style="-", rad=0.0,
          label_pos=0.5, label_dy=1.6, fontsize=9.5, both=False, z=1):
    a = FancyArrowPatch(p1, p2, arrowstyle="<|-|>" if both else "-|>",
                        mutation_scale=13, color=color, linewidth=lw,
                        linestyle=style, zorder=z,
                        connectionstyle=f"arc3,rad={rad}",
                        shrinkA=0, shrinkB=0)
    ax.add_patch(a)
    if label:
        lx = p1[0] + (p2[0] - p1[0]) * label_pos
        ly = p1[1] + (p2[1] - p1[1]) * label_pos + label_dy
        ax.text(lx, ly, label, ha="center", va="center", fontsize=fontsize,
                color=color, zorder=z + 2,
                bbox=dict(facecolor="white", edgecolor="none", pad=1.2))


def line(ax, p1, p2, color=INK, lw=1.3, style="-", z=1):
    ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=color, linewidth=lw,
            linestyle=style, zorder=z, solid_capstyle="round")


def entity(ax, x, y, w, h, label, sub=""):
    """External entity (DFD): plain rectangle."""
    box(ax, x, y, w, h, face=LIGHT, edge=BLUE, lw=1.6, rounding=0.6)
    ax.text(x + w / 2, y + h / 2 + (2.2 if sub else 0), label, ha="center",
            va="center", fontsize=13, fontweight="bold", color=INK, zorder=3)
    if sub:
        ax.text(x + w / 2, y + h / 2 - 3.4, sub, ha="center", va="center",
                fontsize=9.5, color=MUTED, zorder=3)


def process(ax, cx, cy, rx, ry, number, label):
    """DFD process: ellipse with number on top line."""
    ax.add_patch(Ellipse((cx, cy), rx * 2, ry * 2, facecolor="white",
                         edgecolor=BLUE, linewidth=1.8, zorder=2))
    lines = label.count("\n") + 1
    ax.text(cx, cy + 3.4, number, ha="center", va="center",
            fontsize=11, fontweight="bold", color=BLUE, zorder=3)
    ax.text(cx, cy - 2.0, label, ha="center", va="center",
            fontsize=10.5, color=INK, zorder=3, linespacing=1.35)


def store(ax, x, y, w, h, code, label):
    """DFD data store: open-ended rectangle (two horizontal lines + left bar)."""
    box(ax, x, y, w, h, face="#f8fafc", edge=INK, lw=1.3, rounding=0.2)
    line(ax, (x + 7, y), (x + 7, y + h), lw=1.3, z=3)
    ax.text(x + 3.5, y + h / 2, code, ha="center", va="center", fontsize=10,
            fontweight="bold", color=INK, zorder=3)
    ax.text(x + 7 + (w - 7) / 2, y + h / 2, label, ha="center", va="center",
            fontsize=10.5, color=INK, zorder=3)


def actor(ax, cx, cy, label, sub=""):
    """Use-case stick figure actor centred on (cx, cy)."""
    ax.add_patch(Circle((cx, cy + 6.5), 2.6, facecolor="white",
                        edgecolor=INK, linewidth=1.8, zorder=3))
    line(ax, (cx, cy + 3.9), (cx, cy - 3.5), lw=1.8, z=3)          # body
    line(ax, (cx - 4.2, cy + 1.2), (cx + 4.2, cy + 1.2), lw=1.8, z=3)  # arms
    line(ax, (cx, cy - 3.5), (cx - 3.8, cy - 9.5), lw=1.8, z=3)     # legs
    line(ax, (cx, cy - 3.5), (cx + 3.8, cy - 9.5), lw=1.8, z=3)
    ax.text(cx, cy - 12.5, label, ha="center", va="top", fontsize=13,
            fontweight="bold", color=INK, zorder=3)
    if sub:
        ax.text(cx, cy - 16.2, sub, ha="center", va="top", fontsize=9.5,
                color=MUTED, zorder=3)
