"""Figuras de B1 v3 y B3 para las diapositivas (inglés), con el estilo de diapositiva de `afmstruct.plots`.

Uso: python scripts/fig_limites_sitio.py
Entradas: results/tables/p14_detectabilidad_v3.csv (scripts/p14_detectabilidad.py) y p15_sitio_conocidas.csv
(scripts/p15_sitio_conocidas.py). Salidas: results/figures/p14_detectabilidad_en.png, p15_sitio_conocidas_en.png.
B1: triángulo inferior de la matriz de separación (mediana de d_molesto; < 1 no separable, 1–2 marginal, ≥ 2
separable, criterio previo), escala secuencial de un solo tono en tres tramos y el valor en cada celda.
B3: diferencia verdad − candidata en el sitio, media ± sd entre los 8 cortes, en la pose primaria (mejor registro
global de p12); puntos grises = las otras cinco combinaciones de cara y amplitud; «n/8» = cortes en que gana la verdad.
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

G = yaml.safe_load(open(ROOT / "configs/validacion.yaml"))["biblioteca_R"]
LAB = {"H": "H", "CH3": "CH$_3$", "C2H5": "C$_2$H$_5$", "NH2": "NH$_2$", "OH": "OH", "SH": "SH", "CHO": "CHO",
       "COOH": "COOH", "OCH3": "OCH$_3$", "CN": "CN"}


def matriz():
    d = pd.read_csv(ROOT / "results/tables/p14_detectabilidad_v3.csv")
    M = np.full((len(G), len(G)), np.nan)
    for r in d.itertuples():
        i, j = sorted((G.index(r.A), G.index(r.B)), reverse=True)
        M[i, j] = r.d_min                                   # solo triángulo inferior: cada pareja una vez
    M = M[1:, :-1]                                          # sin la fila y la columna vacías
    fig, ax = plt.subplots(figsize=(6.0, 5.0))
    cols = [plots.S_SEQ(0.15), plots.S_SEQ(0.42), plots.S_SEQ(0.85)]
    im = ax.imshow(np.ma.masked_invalid(M), cmap=ListedColormap(cols), norm=BoundaryNorm([0, 1, 2, 10], 3))
    for i in range(M.shape[0]):
        for j in range(i + 1):
            v = M[i, j]
            ax.text(j, i, f"{v:.1f}", ha="center", va="center", fontsize=9, color="white" if v >= 2 else plots.S_TEXT)
    ax.set_xticks(range(len(G) - 1), [LAB[g] for g in G[:-1]], rotation=45, ha="right")
    ax.set_yticks(range(len(G) - 1), [LAB[g] for g in G[1:]])
    ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    cb = fig.colorbar(im, ax=ax, ticks=[0.5, 1.5, 6], fraction=0.045, pad=0.02)
    cb.ax.set_yticklabels(["not separable\n(< 1)", "marginal\n(1–2)", "separable\n(≥ 2)"])
    cb.outline.set_visible(False); cb.ax.tick_params(length=0)
    ax.set_title("Separation ÷ spread from tip and rotamer", fontsize=12)
    fig.savefig(ROOT / "results/figures/p14_detectabilidad_en.png", bbox_inches="tight")
    plt.close(fig)


def barras():
    t = pd.read_csv(ROOT / "results/tables/p15_sitio_conocidas.csv")
    reg = pd.read_csv(ROOT / "results/tables/p12_registro_conocidas.csv").sort_values("zncc_local", ascending=False)
    lab = {"S": "C=S", "NH": "C=NH", "CH2_exo": "C=CH$_2$", "CH2_sp3": "CH$_2$ (sp$^3$)", "CH": "CH"}
    orden = {"TOAT": ["NH", "CH2_exo", "S", "CH2_sp3"], "H2Pc": ["CH"]}
    title = {"TOAT": "TOAT: true C=O vs …", "H2Pc": "H$_2$Pc: true N vs …"}
    fig, axs = plt.subplots(1, 2, figsize=(7.6, 3.6), gridspec_kw={"width_ratios": [4, 1.3]}, sharey=True)
    rng = np.random.default_rng(0)
    for ax, mol in zip(axs, ["TOAT", "H2Pc"]):
        b = reg[reg.molecula == mol].iloc[0]
        g = t[t.molecula == mol]
        for k, c in enumerate(orden[mol]):
            h = g[g.candidata == c]
            prim = (h.cara == b.cara) & (h.amplitud_A == b.amplitud_A)
            p = h[prim].iloc[0]
            ax.bar(k, p.verdad_menos_candidata, width=0.6, color=plots.S_BLUE, zorder=2)
            ax.errorbar(k, p.verdad_menos_candidata, yerr=p.sd_entre_cortes, fmt="none", ecolor=plots.S_TEXT, elinewidth=1.2,
                        capsize=3, zorder=3)
            o = h[~prim]
            ax.scatter(k + rng.uniform(-0.17, 0.17, len(o)), o.verdad_menos_candidata, s=16, color=plots.S_NEUTRAL,
                       edgecolor="white", lw=0.5, zorder=4)
            ax.text(k, 0.48, f"{int(p.cortes_a_favor_verdad)}/{int(p.n_cortes)}", ha="center", va="bottom", fontsize=9,
                    color=plots.S_TEXT2)
        ax.axhline(0, color=plots.S_TEXT2, lw=0.8, zorder=1)
        ax.set_xticks(range(len(orden[mol])), [lab[c] for c in orden[mol]])
        ax.set_xlim(-0.6, len(orden[mol]) - 0.4); ax.set_ylim(-0.06, 0.53); ax.grid(axis="x", visible=False)
        ax.set_title(title[mol], fontsize=11)
    axs[0].set_ylabel("ZNCC(true) − ZNCC(candidate)\nat the site, mean ± SD")
    fig.text(0.01, -0.05, "Bars: main pose · grey dots: other face/amplitude · n/8: heights where the truth wins",
             fontsize=9, color=plots.S_TEXT2)
    fig.savefig(ROOT / "results/figures/p15_sitio_conocidas_en.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    plots.slide_style()
    matriz(); barras()
    print("escritas p14_detectabilidad_en.png, p15_sitio_conocidas_en.png")
