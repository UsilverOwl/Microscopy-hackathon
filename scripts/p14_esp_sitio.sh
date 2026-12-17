#!/usr/bin/env bash
# B1, capa DFT: potencial electrostático (ωB97X-D4/def2-TZVP, Multiwfn) en una caja de ±15 bohr (±7,9 Å; la extensión se da en bohr) centrada en el átomo del
# sitio R (índice de p14_detectabilidad.py --indices) de cada variante de sims/paquete3/orca. Salida: sims/paquete3/esp_sitio/esp_<g>.cub. Reanudable.
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
export OMP_NUM_THREADS=2 MULTIWFN_TIMEOUT=3600
OUT="$ROOT/sims/paquete3/esp_sitio"; mkdir -p "$OUT"
for g in "$@"; do
  [ -f "$OUT/esp_$g.cub" ] && continue
  wd="$ROOT/sims/paquete3/orca/$g"
  i=$(~/miniconda3/envs/afm/bin/python "$ROOT/scripts/p14_detectabilidad.py" --indices 2>/dev/null | awk -v g="$g" '$1==g {print $2}')
  read x y z <<< "$(sed -n "$((i + 3))p" "$wd/opt.xyz" | awk '{print $2,$3,$4}')"   # átomo del sitio (corrección 16-12: antes, el átomo 0)
  printf "5\n12\n6\n$x,$y,$z\n31,31,31\n15,15,15\n2\n0\nq\n" | "$ROOT/scripts/multiwfn_run.sh" "$wd/sp.wfx" > "$OUT/mwfn_$g.log" 2>&1
  [ -f "$wd/totesp.cub" ] && mv "$wd/totesp.cub" "$OUT/esp_$g.cub"
  echo "$g $(stat -c %s "$OUT/esp_$g.cub" 2>/dev/null) $(date +%H:%M)"
done
echo FIN
