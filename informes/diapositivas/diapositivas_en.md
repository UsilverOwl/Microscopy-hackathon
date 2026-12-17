---
title: "From HR-AFM images to side groups"
subtitle: "A workflow that measures its own limits · Challenge 1.4"
author: "D. Aragón Giraldo$^{a}$ · Pedro A. Guzmán-Cacua$^{b}$"
institute: "$^{a}$Universidad del Quindío, Armenia, Colombia · $^{b}$GBQT, Universidad Industrial de Santander, Bucaramanga, Colombia · pedroguzmanchem@gmail.com"
date: "17 December 2026"
aspectratio: 169
fontsize: 10pt
mainfont: "DejaVu Sans"
sansfont: "DejaVu Sans"
---

## The problem

:::: columns
::: {.column width="48%"}
- CO-tip HR-AFM resolves the **skeleton** of flat aromatic molecules.
- **Side groups** (–CH₃, –OH, –NH₂…) sit slightly out of plane and give weak contrast.
- Goal: test candidate structures against the data, **measure how much the method can discriminate**, and report a tie when the data cannot decide.
- Data: Murchison HR-AFM (2042 images, 40 Δf(z) point spectra) + known molecules from BNL Box.
:::
::: {.column width="52%"}
![](../../results/figures/estructura_M4_sitio_en.png){width=88%}

\scriptsize Molecule 4 as proposed in the reference article; the site R is the one we test.

\tiny Gross et al., *Science* 2009; Frye-Jones et al., *PSJ* 2026.
:::
::::

## The workflow

\centering
**SMILES → geometry (xTB) → simulated image (ppafm, CO tip) → registration → score (ZNCC)**

\raggedright

- Same search space for every candidate (rotation, mirror, shift, height, amplitude).
- Site test: **10 R groups** (H, CH₃, C₂H₅, NH₂, OH, SH, CHO, COOH, OCH₃, CN) on one substituent.
- DFT (ωB97X-D4/def2-TZVP), QTAIM and ∇²ρ as an explanatory layer.
- **Every acceptance criterion written before running**; independent code and claim audits caught real errors (now fixed).

\vfill
\tiny GFN2-xTB: Bannwarth et al. 2019 · ppafm: Hapala et al. 2014; ppafm 2024 · ORCA 6: Neese 2025 · r²SCAN-3c: Grimme et al. 2021 · ωB97X-D4: Najibi & Goerigk 2020 · def2: Weigend & Ahlrichs 2005 · QTAIM: Bader 1990 · Multiwfn: Lu & Chen 2012

## How much can it discriminate? (simulation vs simulation)

:::: columns
::: {.column width="55%"}
![](../../results/figures/nb02_recuperacion_sintetica.png){width=100%}
:::
::: {.column width="45%"}
- Different (charged) tip: right group in **82 %** (chance 10 %).
- Different conformation: **64 %**, and probabilities are **no longer calibrated** (ECE 0.33).
- A substituent is never mistaken for H (180/180).

**→ we report no probabilities on the real molecule.**
:::
::::

## Point spectra Δf(z): an independent check

:::: columns
::: {.column width="50%"}
![](../../results/figures/p8b_diagnostico_calibracion.png){width=100%}

\scriptsize Simulation matches the repulsive part; measured attraction is 3.5–3.9× larger.
:::
::: {.column width="50%"}
![](../../results/figures/p9_senuelos_curvas.png){width=100%}

\scriptsize Against 18 decoys, the article's structure fits the spectra best (1st in 99.6 % of resamplings) — but so does its skeleton without COOH.
:::
::::

## Molecule 4: the side group

:::: columns
::: {.column width="55%"}
![](../../results/figures/nb02_sitio_M4_en.png){width=100%}

\scriptsize Difference from R = H at the site, mean ± SD over the 11 heights of the stack; number = heights where R beats H.
:::
::: {.column width="45%"}
- **No assignment.** H, NH₂ and OH tie: |ΔZNCC| ≤ 0.010, inside the spread between heights.
- SH, CN, CHO: tie on one face, below H on the other.
- CH₃, OCH₃, COOH lose to H at most heights, but by about one SD or less.
- Ethyl: clearly worse on one face only (−0.24 ± 0.20, 0 of 11).
- Honest answer: **{H, NH₂, OH, SH, CHO, CN} not excluded**.
:::
::::

## Is the tie a limit of the data?

:::: columns
::: {.column width="40%"}
![](../../results/figures/p14_detectabilidad_en.png){width=100%}

\scriptsize Molecule 4 site: difference between groups ÷ what the same group changes with tip and rotamer (contrast-normalised, as ZNCC sees it).
:::
::: {.column width="60%"}
![](../../results/figures/p15_sitio_conocidas_en.png){width=100%}

- **Partly.** 9 of 45 pairs are separable (OCH₃, COOH, H–CH₃); **NH₂–OH is not** (0.7); H–OH and H–NH₂ are marginal.
- Measured known molecules: the true atom ranks **1st in 12/12 poses**; S and sp³ CH₂ are clearly rejected, but O vs NH and N vs CH stay inside the spread between heights.
- Noise is not the limit; tip and conformation are. xTB charges give < ½ of the DFT potential.
:::
::::

## Known molecules: PTCDA, H$_2$Pc, TOAT

:::: columns
::: {.column width="52%"}
![](../../results/figures/p10_validacion_ptcda.png){width=100%}

\scriptsize PTCDA on Ag(111): 24 candidate structures, same method as molecule 4.
:::
::: {.column width="48%"}
- **PTCDA** ranks 3rd of 24 (criterion: top 3). Its skeleton without the anhydrides (perylene) scores higher on the full mask; on the molecule's interior PTCDA ranks 1st (a later check).
- **Atom type (H$_2$Pc, TOAT):** image Δf does **not** separate N/O from C (AUC 0.41–0.47); connectivity does.
- Δf **does** track the DFT electron density 3 Å above each atom ($\rho_s$ = 0.86, 18 symmetry classes).

**→ here the image follows density, not element** (H$_2$Pc, TOAT on Au(111), neutral-tip simulation; N/C contrast has been reported elsewhere, Lieske 2025).
:::
::::

## Limits and what would resolve them

- **Long-range attraction** missing in the probe-particle model → add tip-body van der Waals; test on known molecules.
- **Tip** → calibrate stiffness on a known molecule measured the same day; this is what limits the site (previous slide).
- **Element** → electrostatics: DFT Hartree potential in ppafm, or KPFM / two tips (Schulz et al. 2018; Oinonen et al. 2022). xTB point charges give < ½ of the DFT potential 3 Å above the site.
- **Conformation and chirality** → templates with both enantiomers and several distinct conformers.
- **Drift** (2.7 Å in 3.6 h) → point spectra on the site itself.
- **Substrate** omitted → Cu(111)/Ag(111) slab.

\vfill
\small Code, configs and notebooks: https://github.com/UsilverOwl/Microscopy-hackathon · every figure states the script that made it.

# Backup

## How the CO tip sees a molecule

:::: columns
::: {.column width="62%"}
![](../../results/figures/p2_primera_comparacion_M4.png){width=100%}
:::
::: {.column width="38%"}
- Close to the molecule the CO tip feels **Pauli repulsion** from the electron density; the CO bends, which sharpens bonds into lines.
- ppafm models this relaxation; images change strongly with height (top: measured, middle: molecule 4, bottom: control).
- A sharp line is **not** a bond path: the tilt creates lines where there is no bond.

\tiny Gross et al. 2009; Hapala et al. 2014; ppafm 2024.
:::
::::

## QTAIM as the explanatory layer

![](../../results/figures/p9_laplaciano_sitio.png){width=100%}

\small ∇²ρ < 0 (red) marks charge concentration: bonds and lone pairs. NH₂, OH and SH differ clearly in ∇²ρ, but the tip does not measure ∇²ρ: it feels ρ a few Å above the plane, and there the groups are not separable (detectability slide).

\tiny Bader 1990; Bader, *Chem. Rev.* 1991; Lu & Chen 2012 (Multiwfn); ωB97X-D4/def2-TZVP.

## QTAIM graph on the measured image

![](../../results/figures/p5_qtaim_sobre_M4.png){width=100%}

\small Ring critical points sit in the dark ring centres; three non-covalent bond paths (H···H, H···O) are predicted. Placement depends on the registration, which does not single out this structure from its closest decoys.

## Image versus electronic structure, atom by atom

![](../../results/figures/p13_descriptores_en.png){width=95%}

\small Known molecules H$_2$Pc and TOAT: measured Δf follows the DFT density 3 Å above each atom; heteroatoms are not separated from carbon (AUC ≈ chance), while connectivity alone does separate them.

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
