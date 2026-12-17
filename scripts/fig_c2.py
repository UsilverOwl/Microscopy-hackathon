"""C2 para las diapositivas (inglés): efecto de la electrostática DFT (punta dz²) en la separación de grupos y en el
sitio de M4. Uso: python scripts/fig_c2.py → results/figures/c2_electrostatica_en.png
Entradas: results/tables/p18_separacion_detalle.csv y p18_sitio_M4.csv (scripts/p18_elec_dft_analisis.py, v3)."""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "src"))
from afmstruct import plots  # noqa: E402

plots.style()
t = pd.read_csv(ROOT / "results/tables/p18_separacion_detalle.csv")
s = pd.read_csv(ROOT / "results/tables/p18_sitio_M4.csv")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.0), gridspec_kw={"width_ratios": [1.2, 1]})
pairs = [("H", "NH2"), ("H", "OH"), ("NH2", "OH"), ("H", "SH"), ("NH2", "SH"), ("OH", "SH")]
lab = {"H": "H", "NH2": "NH$_2$", "OH": "OH", "SH": "SH"}
x = np.arange(len(pairs))
for k, (q, col, name) in enumerate([(0.0, "#9db7d5", "LJ only"), (-0.1, plots.ACCENT, "+ DFT potential, dz$^2$ tip")]):
    med = [t[(t.carga_e == q) & (t.A == A) & (t.B == B)].d.median() for A, B in pairs]
    lo = [t[(t.carga_e == q) & (t.A == A) & (t.B == B)].d.min() for A, B in pairs]
    hi = [t[(t.carga_e == q) & (t.A == A) & (t.B == B)].d.max() for A, B in pairs]
    a1.bar(x + (k - 0.5) * 0.38, med, width=0.36, color=col, label=name)
    a1.errorbar(x + (k - 0.5) * 0.38, med, yerr=[np.subtract(med, lo), np.subtract(hi, med)], fmt="none", ecolor="#333333", capsize=2)
a1.axhline(2, color="#3a8a3a", ls="--", lw=1); a1.text(5.6, 2.05, "separable", color="#3a8a3a", fontsize=9, ha="right")
a1.axhline(1, color="#d9534f", ls="--", lw=1); a1.text(-0.45, 0.9, "indistinguishable below", color="#d9534f", fontsize=9, ha="left")
a1.set_xticks(x, [f"{lab[A]}–{lab[B]}" for A, B in pairs]); a1.set_ylabel("separation / tip-stiffness spread")
a1.set_title("Simulation: electrostatics helps NH$_2$–OH a little", fontsize=11); a1.legend(fontsize=9, frameon=False, loc="upper left"); a1.grid(axis="x", visible=False)
G = ["NH2", "OH", "SH"]
for j, (face, mk) in enumerate([("arriba", "o"), ("abajo", "s")]):
    for k, (q, col) in enumerate([(0.0, "#9db7d5"), (-0.1, plots.ACCENT)]):
        h = s[(s.carga_e == q) & (s.cara == face)].set_index("grupo").zncc_sitio
        a2.scatter(np.arange(3) + (j - 0.5) * 0.3 + (k - 0.5) * 0.1, [h[g] - h["H"] for g in G], marker=mk, s=55, color=col, edgecolor="black", lw=0.5, zorder=3)
a2.axhline(0, color="#333333", lw=0.8)
a2.axhspan(-0.013, 0.013, color="#dddddd", zorder=0)
a2.text(2.45, 0.0145, "spread between heights (up to ±1 SD)", fontsize=8.5, color="#555555", ha="right")
a2.set_xticks(range(3), [lab[g] for g in G]); a2.set_ylabel("ZNCC(R) − ZNCC(H) at the site")
a2.set_title("Molecule 4: OH leads on both faces, within the spread", fontsize=11); a2.grid(axis="x", visible=False)
a2.scatter([], [], marker="o", color="#bbbbbb", edgecolor="black", label="face up"); a2.scatter([], [], marker="s", color="#bbbbbb", edgecolor="black", label="face down")
a2.legend(fontsize=9, frameon=False, loc="lower left")
fig.text(0.99, -0.02, "scripts/fig_c2.py · ωB97X-D4/def2-TZVP potential → ppafm; dz$^2$ coefficient −0.1 (ppafm units), k 0.25/0.5 N/m", ha="right", fontsize=7.5, color="#777777")
fig.savefig(ROOT / "results/figures/c2_electrostatica_en.png", dpi=200, bbox_inches="tight")
print("escrita c2_electrostatica_en.png")
