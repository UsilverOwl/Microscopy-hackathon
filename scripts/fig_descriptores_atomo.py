"""Figura de A9 para las diapositivas: la imagen sigue a la densidad DFT, no al elemento.

Uso: python scripts/fig_descriptores_atomo.py
Entradas: results/tables/p13_clases_simetria.csv (medias por clase de simetría) y p13_separacion_elemento.csv
(de scripts/p13_descriptores_atomo.py). Salida: results/figures/p13_descriptores_en.png (inglés, para las diapositivas).
Izquierda: Δf en el corte central frente a la densidad ωB97X-D4/def2-TZVP a 3 Å sobre el átomo, ambos estandarizados
dentro de cada molécula, una marca por clase de átomos equivalentes por simetría (n = 18).
Derecha: AUC de heteroátomo frente a carbono, entrenando en una molécula y probando en la otra; barras = IC 95 %
por bootstrap por átomo (optimista: los átomos de una clase no son independientes).
"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import spearmanr

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "src"))
from afmstruct import plots  # noqa: E402

plots.style()
c = pd.read_csv(ROOT / "results/tables/p13_clases_simetria.csv")
a = pd.read_csv(ROOT / "results/tables/p13_separacion_elemento.csv")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.5), gridspec_kw={"width_ratios": [1.1, 1]})
col = {"H2Pc": plots.ACCENT, "TOAT": "#d9822b"}
mk = {"C": "o", "N": "s", "O": "^"}
for (m, e), g in c.groupby(["molecula", "elem"]):
    ax1.scatter(g.rhoz, g.dfz, s=18 + 8 * g.n, color=col[m], marker=mk[e], edgecolor="white", linewidth=0.8,
                label=f"{m}, {e}", zorder=3)
rho, p = spearmanr(c.rhoz, c.dfz)
ax1.set_xlabel("DFT electron density 3 Å above the atom (z-score)")
ax1.set_ylabel("measured Δf at the atom (z-score)")
ax1.set_title(f"Δf follows density: ρ_s = {rho:.2f} (18 symmetry classes)", fontsize=9)
ax1.legend(fontsize=7, frameon=False, loc="lower right")
lab = {"df_mid_Hz_z+log_mid_z": "image (Δf, −LoG)", "vecinos_pesados_z": "connectivity\n(heavy neighbours)", "dist_centroide_A_z": "distance to\ncentroid"}
order = ["df_mid_Hz_z+log_mid_z", "vecinos_pesados_z"]
x = 0
for v in order:
    for i, (_, r) in enumerate(a[a.variables == v].iterrows()):
        ax2.bar(x, r.auc, width=0.8, color=col[r.prueba])
        ax2.errorbar(x, r.auc, yerr=[[r.auc - r.auc_ic_inf], [r.auc_ic_sup - r.auc]], fmt="none", ecolor="#333333", capsize=3)
        ax2.text(x, 0.03, f"test:\n{r.prueba}", ha="center", fontsize=7, color="white")
        x += 1
    x += 0.6
ax2.axhline(0.5, color="#333333", lw=0.8, ls="--"); ax2.text(-0.45, 0.52, "chance", fontsize=7, color="#555555", ha="left")
ax2.set_xticks([0.5, 3.1], [lab[v] for v in order]); ax2.set_ylim(0, 1.05); ax2.set_ylabel("AUC, heteroatom vs carbon")
ax2.set_title("Element not separated (H2Pc, TOAT)", fontsize=9); ax2.grid(axis="x", visible=False)
fig.text(0.99, 0.005, "scripts/fig_descriptores_atomo.py · data: H2Pc, TOAT (BNL Box) · ωB97X-D4/def2-TZVP", ha="right", fontsize=6, color="#777777")
fig.tight_layout()
fig.savefig(ROOT / "results/figures/p13_descriptores_en.png", dpi=200)
print("escrita p13_descriptores_en.png")
