#!/usr/bin/env bash
# Ejecuta ORCA 6.1.1 (serie o paralelo) en servidor-calculo con el entorno correcto y prioridad baja.
# Uso: scripts/orca_run.sh <entrada.inp>      (el nº de procesos se fija en la entrada: %pal nprocs N end)
# La salida va a <entrada>.out, en la carpeta de la entrada.
#
# Por qué hace falta este envoltorio (diagnóstico del 2026-12-15):
#   ~/.openmpi/mca-params.conf fija mca_base_env_list con LD_LIBRARY_PATH=~/soft/openmpi/lib, pero las
#   bibliotecas están en lib64; mpirun impone ese valor a los procesos hijos y no encuentran libmpi.so.40.
#   Aquí se sobrescribe con la variable OMPI_MCA_mca_base_env_list, que tiene prioridad sobre ese archivo.
# --bind-to none: por defecto mpirun fija los procesos a los primeros núcleos; con varios trabajos ORCA a la
#   vez todos caerían sobre los mismos núcleos. Sin fijación, el planificador los reparte.
set -euo pipefail
ORCA_DIR="${ORCA_DIR:-$HOME/soft/orca}"
OMPI_DIR="${OMPI_DIR:-$HOME/soft/openmpi}"
inp="$(realpath "$1")"
export PATH="$OMPI_DIR/bin:$ORCA_DIR:$PATH"
export LD_LIBRARY_PATH="$OMPI_DIR/lib64:$ORCA_DIR:$ORCA_DIR/lib:${LD_LIBRARY_PATH:-}"
export OMPI_MCA_mca_base_env_list="LD_LIBRARY_PATH=$LD_LIBRARY_PATH"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1   # ORCA paraleliza por MPI, no por hilos
cd "$(dirname "$inp")"
exec nice -n 19 ionice -c3 "$ORCA_DIR/orca" "$(basename "$inp")" "--bind-to none" > "${inp%.inp}.out" 2>&1
