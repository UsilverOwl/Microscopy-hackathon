#!/usr/bin/env bash
# Fase 0: prueba mínima de ppafm con el ejemplo oficial PTCDA_single (ppafm v0.4.1).
# Uso (desde la raíz del repo): micromamba run -n afm bash scripts/fase0_ppafm_test.sh
# Parámetros = los del run.sh oficial: klat 0.5 N/m, carga punta -0.10 e, amplitudes 0.5 y 2.0 Å.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
WD="$ROOT/sims/fase0_ptcda"
URL="https://raw.githubusercontent.com/Probe-Particle/ppafm/v0.4.1/examples/PTCDA_single"
mkdir -p "$WD"; cd "$WD"
for f in PTCDA.xyz params.ini input_plot.xyz run.sh; do [ -f "$f" ] || curl -sfO "$URL/$f"; done
ppafm-generate-ljff -i PTCDA.xyz
ppafm-generate-elff-point-charges -i PTCDA.xyz --tip s
ppafm-relaxed-scan -k 0.5 -q -0.10
ppafm-plot-results -k 0.5 -q -0.10 --arange 0.5 2.0 2 --df --save_df --atoms --atomSize 0.15
python "$ROOT/scripts/fase0_plot_ppafm_test.py" "$WD/Q-0.10K0.50/Amp2.00/df" "$ROOT/results/figures/fase0_ppafm_test.png"
