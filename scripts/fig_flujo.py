"""Diagrama del flujo de trabajo para las diapositivas (inglés). Uso: python scripts/fig_flujo.py
Salida: results/figures/flujo_en.png. Solo texto y flechas; describe lo implementado en scripts/ y configs/."""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ROOT = Path(__file__).parents[1]
ACC, GRAY, LIGHT, WARN = "#257de0", "#666666", "#eef5fd", "#fef1ea"   # paleta de diapositiva (afmstruct.plots)


def box(ax, x, y, w, h, title, body, fc=LIGHT, ec=ACC):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.03", fc=fc, ec=ec, lw=1.6))
    ax.text(x + w / 2, y + h - 0.07, title, ha="center", va="top", fontsize=11, weight="bold", color="#1f2328")
    ax.text(x + w / 2, y + h - 0.20, body, ha="center", va="top", fontsize=8.3, color=GRAY, linespacing=1.3)


def arrow(ax, a, b):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=18, lw=1.6, color=GRAY))


fig, ax = plt.subplots(figsize=(11.5, 4.1))
ax.set_xlim(0, 5.6); ax.set_ylim(0.05, 1.82); ax.axis("off")
W, H, Y = 0.95, 0.62, 1.15
xs = [0.05, 1.17, 2.29, 3.41, 4.53]
items = [("Candidates", "SMILES of the skeleton\n+ 10 R groups at a site\n(H, CH$_3$, NH$_2$, OH, SH, …)"),
         ("Geometry", "GFN2-xTB (all)\nr$^2$SCAN-3c (DFT subset)\ngas phase"),
         ("Simulated AFM", "ppafm, CO probe\nk$_{lat}$ 0.25–0.5 N/m\n3 amplitudes, 2 faces"),
         ("Registration", "rotation, mirror,\nshift, height —\nsame for every candidate"),
         ("Score", "ZNCC per height\nat the site; differences\nvs R = H with SD")]
for x, (t, b) in zip(xs, items):
    box(ax, x, Y, W, H, t, b)
for x0, x1 in zip(xs[:-1], xs[1:]):
    arrow(ax, (x0 + W + 0.01, Y + H / 2), (x1 - 0.01, Y + H / 2))
box(ax, 1.17, 0.2, 2.07, 0.55, "Electronic-structure layer", "ωB97X-D4/def2-TZVP · QTAIM (Multiwfn): bond and ring CPs,\n∇$^2$ρ · DFT electrostatic potential → ppafm (dz$^2$ tip)",
    fc="#e6f8f4", ec="#00b894")
box(ax, 3.41, 0.2, 2.07, 0.55, "Validation before use", "simulation vs simulation · known molecules\n(PTCDA, H$_2$Pc, TOAT) · Δf(z) point spectra ·\ncriteria fixed before running",
    fc=WARN, ec="#f47230")
arrow(ax, (2.2, 0.76), (2.75, Y - 0.01))
arrow(ax, (4.45, 0.76), (4.95, Y - 0.01))
fig.savefig(ROOT / "results/figures/flujo_en.png", dpi=220, bbox_inches="tight")
print("escrita flujo_en.png")
