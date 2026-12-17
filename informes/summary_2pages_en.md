---
title: "Side groups on unknown molecules from HR-NC-AFM: a workflow that measures its own limits"
subtitle: "Challenge 1.4 · summary"
author: "D. Aragón Giraldo$^{a}$ and Pedro A. Guzmán-Cacua$^{b,*}$"
date: "17 December 2026"
---

\footnotesize $^{a}$Grupo de Investigación en Fisicoquímica Aplicada y Computacional, Programa de Química, Facultad de Ciencias Básicas y Tecnologías, Universidad del Quindío, Armenia, Colombia. $^{b}$Grupo de Bioquímica Teórica (GBQT), Escuela de Química, Facultad de Ciencias, Universidad Industrial de Santander, Carrera 27 Calle 9, Bucaramanga, Colombia. $^{*}$Contact: pedroguzmanchem@gmail.com
\normalsize


## Problem

Non-contact AFM with a CO tip resolves the skeleton of planar aromatic molecules, and the reference article (PSJ, doi 10.3847/PSJ/ae9a8d) uses such images to propose structures for molecules from the soluble organic matter of the Murchison meteorite. **But** side groups, slightly out of plane, give weak contrast, and the article itself notes that –CH3, –OH and –NH2 are hard to tell apart. **Therefore** we built a workflow that tests candidate structures with defined metrics, measures how much it can discriminate before applying it to unknowns, and returns a tie when the data cannot decide.

## Data

Murchison HR-AFM dataset (Zenodo 18891055): 2042 images of Δf and current and 40 Δf(z) point spectra. We work on molecule 4 of Figure 10 of the article (a stack of 11 heights), with one pilot site: the substituent on the terminal benzene ring. For validation, PTCDA, H2Pc and TOAT, known molecules shared by the organisers.

We measured the noise (0.20–0.25 Hz per pixel) and the drift: the molecule moved 2.7 Å in 3.6 h, the largest error source we identified, and it is not bounded. Percy Zahl (BNL) confirmed the current in nA and an amplitude of 50–70 pm; if zero-to-peak (not confirmed), it matches the 1.25 Å peak-to-peak simulation.

## Workflow

SMILES → geometry (GFN2-xTB, gas phase) → simulated image (ppafm 0.4.1, CO tip) → registration onto the measurement (rotation, mirror, shift and height, the same for every candidate) → normalised cross-correlation (ZNCC) of the filtered image within the molecule. For the site, ten variants of the R group: H, CH3, C2H5, NH2, OH, SH, CHO, COOH, OCH3 and CN; four of them also with DFT (ωB97X-D4/def2-TZVP), QTAIM and the Laplacian of the density as an explanatory layer. Every acceptance criterion was written before running, and independent reviewers audited the code and notes of the main steps. They found real errors, now fixed.

## Validation: how much the method can discriminate

**Simulation against simulation** (10 groups, 200 cases per condition, 95 % intervals by resampling over groups). With a charged tip, the group is recovered in 0.825 [0.60–0.98] of cases, against 0.10 by chance. With a different conformation, in 0.635 [0.37–0.87], and then the probabilities are no longer calibrated (ECE 0.33 against a threshold of 0.15). A substituent is never mistaken for H (180 of 180).

**Known molecule (PTCDA on Ag(111), one image, 24 candidates).** PTCDA ranks 3rd and meets the preset criterion (top 3). But first is perylene, its skeleton without the two anhydride groups, 0.030 higher (no noise estimate: a single image). The order depends on the mask: restricting it to the molecule's interior (15 px erosion, about 2 Å; a later check, not preset) puts PTCDA 1st, 0.035 ahead of perylene. The method recognises the skeleton but has not robustly shown that it can tell the functional groups from their absence.

**Decoys, images.** The article's structure ranks 2nd of 19, behind the same molecule without COOH (0.012, indistinguishable from zero).

**Δf(z) point spectra.** They take a minute each, free of the hours-long drift of the stacks. The simulator reproduces the repulsive part, but the measured attraction between 2 and 4 Å is 3.5–3.9 times the simulated one. Even so, the article's structure fits best of 19 candidates (3.40 Hz against 3.50 for the runner-up) (99.6 % of resamplings, optimistic because placement is fixed). The runner-up is again the molecule without COOH: the result is consistent with the proposed skeleton and says nothing about the carboxyl group.

## Result for molecule 4

**We do not assign a group at the studied site.** H, NH2 and OH lie within 0.011 ZNCC of each other, also with per-slice drift, with a per-slice standard error of 0.002–0.004. SH, CN and CHO do not separate from H in one of the two orientations. CH3 (−0.03 ± 0.02 and −0.04 ± 0.02), OCH3 and COOH score somewhat lower, short of two standard errors for CH3. Ethyl fits clearly worse (−0.24 ± 0.06) in one orientation. Since the probabilities are not calibrated, we do not report them. **Not excluded: {H, NH2, OH, SH, CHO, CN}.**

## Is the tie a limit of the data?

**Largely, yes.** Using the simulations of the ten groups at the site, we compared the difference between two groups with how much the image of one group changes with tip stiffness and rotamer, with contrast normalised as ZNCC sees it. Of 45 pairs, 9 separate (OCH3, COOH, H–CH3), 23 are marginal and 13 do not. **NH2 vs OH does not separate** (0.68, threshold 1); H vs OH and NH2 are marginal. Measured noise is not the limit. The xTB charges that ppafm uses for a charged tip give one fifth to one half of the ωB97X-D4 electrostatic potential 3 Å from the site: simulated electrostatics is not reliable.

**On measured molecules of known structure** (TOAT and H2Pc on Au(111)) we changed one atom at a site and applied the same method: the true structure ranks 1st in all 12 face/amplitude combinations. It clearly rejects C=S and sp3 CH2, but C=O vs C=NH and meso N vs CH stay within the spread between heights at the main pose. Atom by atom, Δf follows the DFT electron density 3 Å above (Spearman 0.86 over 18 symmetry classes) but does not separate heteroatoms from carbon. **In these two molecules on Au(111) the image follows shape and density, not element**; N/C contrast has been seen in other systems (Lieske 2025, thesis, p. 49), which our simulator, lacking reliable electrostatics, would not reproduce. We found no public Δf(z) stacks of aromatics with –OH, –NH2 or –CH3 to validate further.

## Limits and what would resolve them

- **Long-range attraction.** The tip-body van der Waals term is missing.
- **Geometry and substrate.** Gas phase, no metal underneath; an Ag(111) or Cu(111) slab would test it.
- **Tip and element.** Calibrate the tip on a known molecule measured the same day; for the element, electrostatics (DFT potential in ppafm, or KPFM / two tips).
- **Conformation and chirality.** Molecule 4 has an unfixed stereocentre: both enantiomers and truly distinct conformers are needed (xTB falls into 2–3 minima per group).
- **Drift.** We cannot tell whether any point spectrum falls on the substituent (nearest 0.7 or 2–3 Å, depending on the correction); spectra on the site would settle it.

**Code and reproducibility:** https://github.com/UsilverOwl/Microscopy-hackathon · pinned versions and seeds; every figure states its script.
