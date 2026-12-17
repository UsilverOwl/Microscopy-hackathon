"""N6: DFT y QTAIM de una variante de la molécula 4 (niveles de D9, en configs/simulacion.yaml → orca).

Uso: python -u scripts/p5_orca_qtaim.py <grupo>
Cadena: geometría xTB de variantes_v3 → optimización r2SCAN-3c → punto único wB97X-D4/def2-TZVP → orca_2aim →
Multiwfn (puntos críticos). Reanudable: se salta los pasos ya terminados con normalidad.
"""
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).parents[1]
cfg = yaml.safe_load(open(ROOT / "configs/simulacion.yaml"))
O = cfg["orca"]
g = sys.argv[1]
src = ROOT / cfg["variantes"]["salida"] / g / "xtb" / "xtbopt.xyz"
wd = ROOT / "sims/paquete3/orca" / g; wd.mkdir(parents=True, exist_ok=True)
ORCA_DIR = Path.home() / "soft/orca"


def ok(out):
    return out.exists() and "ORCA TERMINATED NORMALLY" in out.read_text(errors="ignore")


def run(name, keywords, xyz_file):
    inp, out = wd / f"{name}.inp", wd / f"{name}.out"
    if ok(out):
        print(g, name, "ya hecho", flush=True); return
    inp.write_text(f"! {keywords}\n%maxcore {O['maxcore_MB']}\n%pal nprocs {O['nprocs_por_trabajo']} end\n* xyzfile 0 1 {xyz_file}\n")
    subprocess.run([str(ROOT / "scripts/orca_run.sh"), str(inp)], check=False)
    if not ok(out):
        sys.exit(f"{g} {name}: ORCA no terminó con normalidad (ver {out})")
    print(g, name, "hecho", flush=True)


(wd / "inicio.xyz").write_text(src.read_text())
run("opt", O["geometria"], "inicio.xyz")
run("sp", O["densidad"], "opt.xyz")
if not (wd / "sp.wfx").exists():
    env = {"LD_LIBRARY_PATH": f"{Path.home()}/soft/openmpi/lib64:{ORCA_DIR}:{ORCA_DIR}/lib", "PATH": "/usr/bin:/bin"}
    subprocess.run([str(ORCA_DIR / "orca_2aim"), "sp"], cwd=wd, env=env, stdout=open(wd / "orca_2aim.log", "w"), stderr=subprocess.STDOUT)
if (wd / "sp.wfx").exists() and not (wd / "CPprop.txt").exists():
    p = subprocess.run([str(ROOT / "scripts/multiwfn_run.sh"), str(wd / "sp.wfx")], input="2\n2\n3\n7\n0\n-10\nq\n", text=True,
                       capture_output=True)
    (wd / "multiwfn.log").write_text(p.stdout[-200000:])
print(g, "FIN", "CPprop" if (wd / "CPprop.txt").exists() else "sin CPprop", flush=True)
