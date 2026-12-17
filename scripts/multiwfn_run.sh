#!/usr/bin/env bash
# Ejecuta Multiwfn sin interfaz, con las respuestas del menú por la entrada estándar.
# Uso: printf '2\n2\n3\n7\n0\n-10\nq\n' | scripts/multiwfn_run.sh molecula.wfx > multiwfn.log
# - El binario necesita libXm.so.4 (Motif), que no está en el sistema: se toma del entorno conda `motif`
#   (creado con `conda create -n motif -c conda-forge openmotif`).
# - La salida se corta a 1 MB y el tiempo a MULTIWFN_TIMEOUT s: un menú mal respondido puede repetirse sin fin.
set -euo pipefail
MW="${MULTIWFN_DIR:-$HOME/soft/multiwfn/Multiwfn_2026.9.20_bin_Linux}"
ulimit -s unlimited 2>/dev/null || true   # sin esto, el potencial con def2-TZVP se cae (SIGSEGV en LIBRETA, 16-12)
export Multiwfnpath="$MW" OMP_STACKSIZE=1000M OMP_NUM_THREADS="${OMP_NUM_THREADS:-4}"
export LD_LIBRARY_PATH="$HOME/miniconda3/envs/motif/lib:${LD_LIBRARY_PATH:-}"
cd "$(dirname "$(realpath "$1")")"
timeout "${MULTIWFN_TIMEOUT:-600}" nice -n 19 "$MW/Multiwfn" "$(basename "$1")" 2>&1 | head -c 1000000
