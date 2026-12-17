---
title: "From HR-AFM images to side groups"
subtitle: "A workflow that measures its own limits · Challenge 1.4"
author: "D. Aragón Giraldo$^{a}$ · Pedro A. Guzmán-Cacua$^{b}$"
institute: "$^{a}$Universidad del Quindío, Armenia, Colombia · $^{b}$GBQT, Universidad Industrial de Santander, Bucaramanga, Colombia\\ pedroguzmanchem@gmail.com"
date: "17 December 2026"
aspectratio: 169
fontsize: 11pt
mainfont: "DejaVu Sans"
sansfont: "DejaVu Sans"
header-includes:
  - \definecolor{acc}{HTML}{2F6FB0}
  - \definecolor{ink}{HTML}{1F2328}
  - \setbeamertemplate{navigation symbols}{}
  - \setbeamercolor{frametitle}{fg=acc,bg=white}
  - \setbeamercolor{title}{fg=acc}
  - \setbeamercolor{normal text}{fg=ink}
  - \setbeamerfont{frametitle}{size=\large,series=\bfseries}
  - \setbeamertemplate{footline}{\hfill\scriptsize\color{gray}\insertframenumber\ \ \vspace{3pt}}
  - \newcommand{\srcnote}[1]{\par\vfill{\tiny\color{gray}#1}}
---

## The skeleton is visible; the side groups are the hard part

:::: columns
::: {.column width="55%"}
![](../../results/figures/m4_medida_2x2_en.png){height=80%}
:::
::: {.column width="45%"}
![](../../results/figures/estructura_M4_sitio_en.png){width=100%}

\small Molecule 4 of the Murchison sample, as proposed in the reference article. –CH$_3$, –OH, –NH$_2$ sit slightly out of plane and give weak contrast: we test the site R with 10 groups.

\srcnote{Frye-Jones et al., PSJ 2026 · data: Zenodo 18891055 · Δf at constant height, tip retracting}
:::
::::

## Every candidate goes through the same test

![](../../results/figures/flujo_en.png){height=72%}

\srcnote{GFN2-xTB: Bannwarth 2019 · ppafm: Hapala 2014; 2024 · ωB97X-D4: Najibi \& Goerigk 2020 · QTAIM: Bader 1990 · Multiwfn: Lu \& Chen 2012}

## The simulation reproduces what the CO tip sees

![](../../results/figures/m4_medida_simulada_en.png){height=78%}

\srcnote{Gross et al. 2009; Hapala et al. 2014}

## Electronic structure at the site: QTAIM molecular graphs

:::: columns
::: {.column width="58%"}
![](../../results/figures/qtaim_grafos_sitio_en.png){height=84%}
:::
::: {.column width="42%"}
\vspace{2em}

- Bond paths, bond (■) and ring (▲) critical points, ωB97X-D4/def2-TZVP.
- The C–R bond weakens from N to O to S: ρ at the BCP 0.309 → 0.292 → 0.197 a.u.
- The groups differ clearly in electron-density topology. **Does the tip, 3 Å above, see it?**

\srcnote{Bader 1990; Lu \& Chen 2012 · r$^2$SCAN-3c geometries}
:::
::::

## Atom by atom, the image follows the electron density

![](../../results/figures/p13_descriptores_en.png){height=66%}

Known molecules H$_2$Pc and TOAT on Au(111): measured Δf tracks the DFT density 3 Å above each atom; heteroatoms are not separated from carbon here (N/C contrast has been reported elsewhere, Lieske 2025).

## Known molecules: the true structure ranks first

:::: columns
::: {.column width="30%"}
![](../../results/figures/conocidas_sitio_en.png){height=84%}
:::
::: {.column width="70%"}
![](../../results/figures/p15_sitio_conocidas_en.png){width=100%}

\small True atom 1st in 12/12 face–amplitude combinations. S and sp$^3$ CH$_2$ are clearly rejected; O vs NH and N vs CH stay within the spread between heights.
:::
::::

## How much can be told apart at the site?

:::: columns
::: {.column width="52%"}
![](../../results/figures/p14_detectabilidad_en.png){width=100%}
:::
::: {.column width="48%"}
\vspace{1.5em}

- Separation between groups ÷ what one group changes with tip and rotamer.
- **NH$_2$–OH: 0.7 — not separable.** H–OH and H–NH$_2$ marginal.
- Noise is not the limit; tip and conformation are.
:::
::::

## Better physics separates the groups — in simulation

![](../../results/figures/fdbm_en.png){height=60%}

\small Full-density model (Pauli repulsion from the DFT electron density, as recommended by ppafm 2024) fits measured TOAT clearly better (0.84 vs 0.74). With it plus DFT electrostatics, all pairs at the molecule-4 site become separable in simulation (NH$_2$–OH 2.4, against the tip-stiffness spread; without electrostatics they are not).

\srcnote{ppafm 2024 (FDBM: A = 12, β = 1.2) · Ellner et al. 2019 · Lieske 2025}

## Molecule 4: no assignment

![](../../results/figures/nb02_sitio_M4_en.png){height=58%}

\small H, NH$_2$ and OH tie within the spread between heights. With the best model (full density + DFT electrostatics), H leads on both faces and OH stays within the spread; that electrostatic term also worsens the overall fit, so the tip is not calibrated. **Answer: H and OH most compatible, NH$_2$ less so — a distribution, not a single group.**

## Other molecules: the skeleton check comes first

:::: columns
::: {.column width="58%"}
![](../../results/figures/moleculas_en.png){width=100%}
:::
::: {.column width="42%"}
\vspace{1em}

- Same workflow, no code changes, on molecules 2, 13 and 1 of the article.
- Molecules 13 and 1: the proposed skeleton does not fit (ZNCC < 0.3) — the site is not interpreted.
- Molecule 2 fits best (0.43): its tentative OH is compatible but, again, not distinguishable from H.
:::
::::

## What would settle it

- **Calibrated tip:** a known molecule measured with the same tip on the same day.
- **Electrostatic contrast:** KPFM or two-tip maps (Schulz et al. 2018; Oinonen et al. 2022).
- **Adsorption geometry:** relax the molecule on Cu(111)/Ag(111).
- **Point spectra on the site itself**, free of the 2.7 Å drift of the stacks.

\vfill
\centering Code, data provenance and every figure's script: **github.com/UsilverOwl/Microscopy-hackathon**

# Backup

## Δf(z) point spectra: an independent check

:::: columns
::: {.column width="50%"}
![](../../results/figures/p8b_diagnostico_calibracion.png){width=100%}
:::
::: {.column width="50%"}
![](../../results/figures/p9_senuelos_curvas.png){width=100%}
:::
::::

The simulator matches the repulsive part; measured attraction is 3.5–3.9× larger. Against 18 decoys, the article's structure fits best, but so does its skeleton without COOH.

## PTCDA: a known molecule with functional groups

![](../../results/figures/p10_validacion_ptcda.png){height=66%}

PTCDA ranks 3rd of 24; its skeleton (perylene) scores higher on the full mask, PTCDA 1st on the interior mask (later check).

## How much can it discriminate? Simulation vs simulation

![](../../results/figures/nb02_recuperacion_sintetica.png){height=66%}

Different (charged) tip: right group 82 %; different conformation: 64 % and probabilities no longer calibrated (ECE 0.33).

## ∇²ρ at the site and the QTAIM graph on the measured image

![](../../results/figures/p9_laplaciano_sitio.png){width=100%}

![](../../results/figures/p5_qtaim_sobre_M4.png){width=75%}

## References

\tiny
- Frye-Jones, Aguilera, Zahl, Marshall, Rodgers (2026) *Planet. Sci. J.* 7, 213. doi:10.3847/PSJ/ae9a8d
- Gross, Mohn, Moll, Liljeroth, Meyer (2009) *Science* 325, 1110. doi:10.1126/science.1176210
- Hapala, Kichin, Wagner, Tautz, Temirov, Jelínek (2014) *Phys. Rev. B* 90, 085421. doi:10.1103/PhysRevB.90.085421
- ppafm: Probe-Particle Model (2024) *Comput. Phys. Commun.* 305, 109341. doi:10.1016/j.cpc.2024.109341
- Schulz, Ritala, Krejčí, Seitsonen, Foster, Liljeroth (2018) *ACS Nano*. doi:10.1021/acsnano.7b08997
- Oinonen et al. (2022) *ACS Nano*. doi:10.1021/acsnano.1c06840
- Alldritt et al. (2020) *Sci. Adv.* 6, eaay6913. doi:10.1126/sciadv.aay6913
- Kurki, Oinonen, Foster (2024) *ACS Nano* 18, 11130. doi:10.1021/acsnano.3c12654
- Bader (1990) *Atoms in Molecules: A Quantum Theory*, Oxford. ISBN 0-19-855168-1; Bader (1991) *Chem. Rev.* 91, 893. doi:10.1021/cr00005a013
- Lu & Chen (2012) *J. Comput. Chem.* 33, 580. doi:10.1002/jcc.22885
- Neese (2025) *WIREs Comput. Mol. Sci.* 15, e70019. doi:10.1002/wcms.70019
- Bannwarth, Ehlert, Grimme (2019) *J. Chem. Theory Comput.* 15, 1652. doi:10.1021/acs.jctc.8b01176
- Grimme et al. (2021) *J. Chem. Phys.* 154, 064103. doi:10.1063/5.0040021
- Najibi & Goerigk (2020) *J. Comput. Chem.* 41, 2562. doi:10.1002/jcc.26411
- Weigend & Ahlrichs (2005) *Phys. Chem. Chem. Phys.* 7, 3297. doi:10.1039/b508541a
- Hirshfeld (1977) *Theor. Chim. Acta* 44, 129. doi:10.1007/BF00549096
- Lieske (2025) PhD thesis, Univ. Regensburg. doi:10.5283/epub.77605
- Ellner, Pou, Pérez (2019) *ACS Nano* 13, 786. doi:10.1021/acsnano.8b08209
