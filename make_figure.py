"""
make_figure.py – generate cycles.pdf: two-panel nuclear-chart figure
showing the Bi-Pb-Po s-process cycle and the Pu-240 actinide cycle.
Run with: python make_figure.py
"""

import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.lines as mlines
from matplotlib.patches import FancyArrowPatch

# ── colour scheme ──────────────────────────────────────────────────────────
C_CAPTURE = "#2171b5"   # blue   – neutron capture
C_BETA    = "#e6550d"   # orange – beta-minus decay
C_ALPHA   = "#31a354"   # green  – alpha decay

# ── line styles per reaction type ──────────────────────────────────────────
LS_CAPTURE = "-"    # solid
LS_BETA    = "--"   # dashed
LS_ALPHA   = ":"    # dotted

RECT_W = 0.72   # nuclide box width  (in N-units)
RECT_H = 0.72   # nuclide box height (in Z-units)


def draw_nuclide(ax, N, Z, label, fission=False):
    """Draw a labelled rectangle at (N, Z)."""
    lw = 1.5 if fission else 1.0
    ec = "#d73027" if fission else "#555555"
    ls = "--" if fission else "solid"
    rect = mpatches.FancyBboxPatch(
        (N - RECT_W/2, Z - RECT_H/2), RECT_W, RECT_H,
        boxstyle="round,pad=0.04",
        linewidth=lw, edgecolor=ec, linestyle=ls,
        facecolor="#dce9f5",
        zorder=3,
    )
    ax.add_patch(rect)
    ax.text(N, Z, label, ha="center", va="center",
            fontsize=7.5, zorder=4)


def arrow(ax, N0, Z0, N1, Z1, color, linestyle="-"):
    """Draw a straight arrow between two nuclide centres."""
    dx, dy = N1 - N0, Z1 - Z0
    dist = math.hypot(dx, dy)
    if dist == 0:
        return
    ux, uy = dx/dist, dy/dist
    xs = N0 + ux * RECT_W/2
    ys = Z0 + uy * RECT_H/2
    xe = N1 - ux * RECT_W/2
    ye = Z1 - uy * RECT_H/2

    ax.annotate(
        "", xy=(xe, ye), xytext=(xs, ys),
        arrowprops=dict(
            arrowstyle="-|>",
            color=color,
            lw=1.6,
            linestyle=linestyle,
            connectionstyle="arc3,rad=0.0",
            mutation_scale=10,
        ),
        zorder=5,
    )


# ══════════════════════════════════════════════════════════════════════════════
# Panel (a): Bi-Pb-Po s-process cycle
# ══════════════════════════════════════════════════════════════════════════════
nuclides_a = {
    "\u00b2\u2070\u2079Bi": (126, 83),
    "\u00b2\u00b9\u2070Bi": (127, 83),
    "\u00b2\u00b9\u2070Po": (126, 84),
    "\u00b2\u2070\u2076Pb": (124, 82),
    "\u00b2\u2070\u2077Pb": (125, 82),
    "\u00b2\u2070\u2078Pb": (126, 82),
    "\u00b2\u2070\u2079Pb": (127, 82),
}

transitions_a = [
    ("\u00b2\u2070\u2079Bi", "\u00b2\u00b9\u2070Bi", C_CAPTURE, LS_CAPTURE),
    ("\u00b2\u00b9\u2070Bi", "\u00b2\u00b9\u2070Po", C_BETA,    LS_BETA),
    ("\u00b2\u00b9\u2070Po", "\u00b2\u2070\u2076Pb", C_ALPHA,   LS_ALPHA),
    ("\u00b2\u2070\u2076Pb", "\u00b2\u2070\u2077Pb", C_CAPTURE, LS_CAPTURE),
    ("\u00b2\u2070\u2077Pb", "\u00b2\u2070\u2078Pb", C_CAPTURE, LS_CAPTURE),
    ("\u00b2\u2070\u2078Pb", "\u00b2\u2070\u2079Pb", C_CAPTURE, LS_CAPTURE),
    ("\u00b2\u2070\u2079Pb", "\u00b2\u2070\u2079Bi", C_BETA,    LS_BETA),
]

# ══════════════════════════════════════════════════════════════════════════════
# Panel (b): Pu-240 actinide cycle (via Cm-242 alpha-decay to Pu-238)
# ══════════════════════════════════════════════════════════════════════════════
nuclides_b = {
    "\u00b2\u00b3\u2078Pu": (144, 94),
    "\u00b2\u00b3\u2079Pu": (145, 94),
    "\u00b2\u2074\u2070Pu": (146, 94),
    "\u00b2\u2074\u00b9Pu": (147, 94),
    "\u00b2\u2074\u00b9Am": (146, 95),
    "\u00b2\u2074\u00b2Am": (147, 95),
    "\u00b2\u2074\u00b2Cm": (146, 96),
}

transitions_b = [
    ("\u00b2\u2074\u2070Pu", "\u00b2\u2074\u00b9Pu", C_CAPTURE, LS_CAPTURE),
    ("\u00b2\u2074\u00b9Pu", "\u00b2\u2074\u00b9Am", C_BETA,    LS_BETA),
    ("\u00b2\u2074\u00b9Am", "\u00b2\u2074\u00b2Am", C_CAPTURE, LS_CAPTURE),
    ("\u00b2\u2074\u00b2Am", "\u00b2\u2074\u00b2Cm", C_BETA,    LS_BETA),
    ("\u00b2\u2074\u00b2Cm", "\u00b2\u00b3\u2078Pu", C_ALPHA,   LS_ALPHA),
    ("\u00b2\u00b3\u2078Pu", "\u00b2\u00b3\u2079Pu", C_CAPTURE, LS_CAPTURE),
    ("\u00b2\u00b3\u2079Pu", "\u00b2\u2074\u2070Pu", C_CAPTURE, LS_CAPTURE),
]


# ── shared axis extent ────────────────────────────────────────────────────────
# Panel (a): N=124..127 (4 wide), Z=82..84 (3 tall)
# Panel (b): N=144..147 (4 wide), Z=94..96 (3 tall)
# Equalise to 4 N-units wide, 3 Z-units tall for both.
SHARED_PAD = 1.1
N_RANGE = 4  # shared N span
Z_RANGE = 3  # shared Z span

PANEL_A_N_CENTER = (124 + 127) / 2  # 125.5
PANEL_A_Z_CENTER = (82 + 84) / 2    # 83.0
PANEL_B_N_CENTER = (144 + 147) / 2  # 145.5
PANEL_B_Z_CENTER = (94 + 96) / 2    # 95.0


def build_panel(ax, nuclides, transitions, n_center, z_center,
                fission_nuclides=None, title=""):
    """Populate one axis with nuclide boxes and transition arrows."""
    if fission_nuclides is None:
        fission_nuclides = []
    for name, (N, Z) in nuclides.items():
        draw_nuclide(ax, N, Z, name, fission=(name in fission_nuclides))

    # fission labels
    for fn in fission_nuclides:
        if fn in nuclides:
            N, Z = nuclides[fn]
            ax.text(N, Z - RECT_H/2 - 0.18, "fission", fontsize=5.5,
                    color="#d73027", ha="center", va="top", zorder=6,
                    style="italic")

    for src, dst, color, ls in transitions:
        N0, Z0 = nuclides[src]
        N1, Z1 = nuclides[dst]
        arrow(ax, N0, Z0, N1, Z1, color, linestyle=ls)

    # axis limits — same range for both panels
    half_n = N_RANGE / 2 + SHARED_PAD
    half_z = Z_RANGE / 2 + SHARED_PAD
    ax.set_xlim(n_center - half_n, n_center + half_n)
    ax.set_ylim(z_center - half_z, z_center + half_z)

    ax.set_xlabel("Neutron number  $N$", fontsize=9)
    ax.set_ylabel("Proton number  $Z$",  fontsize=9)
    ax.tick_params(labelsize=8)
    ax.set_aspect("equal")
    ax.set_title(title, fontsize=10, fontweight="bold", pad=6)

    # light grid
    Ns = [v[0] for v in nuclides.values()]
    Zs = [v[1] for v in nuclides.values()]
    ax.set_xticks(range(min(Ns), max(Ns) + 1))
    ax.set_yticks(range(min(Zs), max(Zs) + 1))
    ax.tick_params(length=0)
    ax.grid(True, color="#dddddd", linewidth=0.5, zorder=0)


# ── build figure ──────────────────────────────────────────────────────────────
fig, (ax_a, ax_b) = plt.subplots(
    1, 2, figsize=(12, 5.2),
    gridspec_kw={"wspace": 0.38},
)

build_panel(ax_a, nuclides_a, transitions_a,
            n_center=PANEL_A_N_CENTER, z_center=PANEL_A_Z_CENTER,
            title="(a)  Bi\u2013Pb\u2013Po  s-process cycle")

build_panel(ax_b, nuclides_b, transitions_b,
            n_center=PANEL_B_N_CENTER, z_center=PANEL_B_Z_CENTER,
            fission_nuclides=["\u00b2\u2074\u00b9Pu", "\u00b2\u00b3\u2079Pu"],
            title="(b)  Pu-240  actinide cycle")

# ── shared legend (3 items: line-based handles with colour + line style) ─────
legend_handles = [
    mlines.Line2D([], [], color=C_CAPTURE, linestyle=LS_CAPTURE, lw=1.6,
                  label="Neutron capture"),
    mlines.Line2D([], [], color=C_BETA, linestyle=LS_BETA, lw=1.6,
                  label=r"$\beta^-$ decay"),
    mlines.Line2D([], [], color=C_ALPHA, linestyle=LS_ALPHA, lw=1.6,
                  label=r"$\alpha$ decay"),
]
fig.legend(
    handles=legend_handles,
    loc="lower center",
    ncol=3,
    fontsize=8,
    frameon=True,
    bbox_to_anchor=(0.5, 0.02),
)

fig.tight_layout(rect=[0, 0.04, 1, 1])
fig.savefig("cycles.pdf", bbox_inches="tight")
print("Wrote cycles.pdf")
