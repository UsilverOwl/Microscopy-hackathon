"""Figuras de B1 v2 y B3 para las diapositivas (inglés).

Uso: python scripts/fig_limites_sitio.py
Entradas: results/tables/p14_detectabilidad_v3.csv (scripts/p14_detectabilidad.py) y p15_sitio_conocidas.csv
(scripts/p15_sitio_conocidas.py). Salidas: results/figures/p14_detectabilidad_en.png, p15_sitio_conocidas_en.png.
B1: matriz de min(d_ruido, d_molesto) por pareja; < 1 indistinguible, 1–2 marginal, ≥ 2 distinguible (criterio previo).
B3: diferencia verdad − candidata en el sitio, media ± sd entre los 8 cortes, en la pose primaria (mejor global de p12)
y, en gris, las otras cinco combinaciones de cara y amplitud.
"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yaml
from matplotlib.colors import BoundaryNorm, ListedColormap

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "src"))
from afmstruct import plots  # noqa: E402

plots.style()
G = yaml.safe_load(open(ROOT / "configs/validacion.yaml"))["biblioteca_R"]

# B1
d = pd.read_csv(ROOT / "results/tables/p14_detectabilidad_v3.csv")
M = np.full((len(G), len(G)), np.nan)
for r in d.itertuples():
    i, j = G.index(r.A), G.index(r.B)
    M[i, j] = M[j, i] = r.d_min
fig, ax = plt.subplots(figsize=(4.6, 4.0))
cmap = ListedColormap(["#d9534f", "#f0ad4e", "#5cb85c"]); norm = BoundaryNorm([0, 1, 2, 10], 3)
im = ax.imshow(M, cmap=cmap, norm=norm)
for i in range(len(G)):
    for j in range(len(G)):
        if i != j and np.isfinite(M[i, j]):
            ax.text(j, i, f"{M[i, j]:.1f}", ha="center", va="center", fontsize=6.5, color="white" if M[i, j] < 1 else "#222222")
ax.set_xticks(range(len(G)), G, rotation=45, ha="right"); ax.set_yticks(range(len(G)), G); ax.grid(False)
cb = fig.colorbar(im, ax=ax, ticks=[0.5, 1.5, 6], fraction=0.046)
cb.ax.set_yticklabels(["indistinguishable\n(< 1)", "marginal\n(1–2)", "distinguishable\n(≥ 2)"], fontsize=7)
ax.set_title("Site of molecule 4: separation between groups\nrelative to tip and rotamer variation (same core fold, contrast-normalised)", fontsize=8.5)
fig.text(0.99, 0.005, "scripts/p14_detectabilidad.py (v3) · ppafm, A = 1.25 Å", ha="right", fontsize=6, color="#777777")
fig.savefig(ROOT / "results/figures/p14_detectabilidad_en.png", dpi=200, bbox_inches="tight"); plt.close(fig)

# B3
t = pd.read_csv(ROOT / "results/tables/p15_sitio_conocidas.csv")
reg = pd.read_csv(ROOT / "results/tables/p12_registro_conocidas.csv").sort_values("zncc_local", ascending=False)
LAB = {"S": "C=S", "NH": "C=NH", "CH2_exo": "C=CH₂", "CH2_sp3": "CH₂ (sp³)", "CH": "CH (meso)"}
TITLE = {"TOAT": "TOAT on Au(111): true C=O vs\nsubstituted carbonyl", "H2Pc": "H₂Pc on Au(111): true meso N vs CH"}
fig, axs = plt.subplots(1, 2, figsize=(7.0, 3.1), gridspec_kw={"width_ratios": [4, 1.6]})
for ax, mol in zip(axs, ["TOAT", "H2Pc"]):
    b = reg[reg.molecula == mol].iloc[0]
    g = t[(t.molecula == mol) & ~t.candidata.str.endswith("verdad")]
    cands = list(dict.fromkeys(g.candidata))
    for k, c in enumerate(cands):
        h = g[g.candidata == c]
        for r in h.itertuples():
            prim = (r.cara == b.cara) and (r.amplitud_A == b.amplitud_A)
            if not prim:
                ax.plot(k + np.random.default_rng(hash((c, r.cara, r.amplitud_A)) % 2**32).uniform(-0.18, 0.18), r.verdad_menos_candidata,
                        "o", ms=3, color="#b0b7c3", zorder=2)
        p = h[(h.cara == b.cara) & (h.amplitud_A == b.amplitud_A)].iloc[0]
        ax.bar(k, p.verdad_menos_candidata, width=0.6, color=plots.ACCENT, zorder=1)
        ax.errorbar(k, p.verdad_menos_candidata, yerr=p.sd_entre_cortes, fmt="none", ecolor="#333333", capsize=3, zorder=3)
        ax.text(k, -0.02, f"{int(p.cortes_a_favor_verdad)}/{int(p.n_cortes)}", ha="center", va="top", fontsize=7, color="#555555")
    ax.axhline(0, color="#333333", lw=0.8)
    ax.set_xticks(range(len(cands)), [LAB[c] for c in cands]); ax.set_ylim(-0.06, 0.5)
    ax.set_title(TITLE[mol], fontsize=8.5); ax.grid(axis="x", visible=False)
axs[0].set_ylabel("ZNCC(true) − ZNCC(candidate) at the site\nmean ± SD over 8 heights")
fig.text(0.01, -0.06, "bar: primary pose (best global registration); grey: other face/amplitude; number: heights where the truth wins",
         fontsize=6.5, color="#555555")
fig.text(0.99, -0.06, "scripts/p15_sitio_conocidas.py", ha="right", fontsize=6, color="#777777")
fig.savefig(ROOT / "results/figures/p15_sitio_conocidas_en.png", dpi=200, bbox_inches="tight"); plt.close(fig)
print("escritas p14_detectabilidad_en.png, p15_sitio_conocidas_en.png")
