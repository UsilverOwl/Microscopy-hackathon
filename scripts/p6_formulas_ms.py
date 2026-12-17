"""¿Qué variantes de la molécula 4 tienen una fórmula presente en la tabla de masas del extracto de acetona?

Uso: python -I scripts/p6_formulas_ms.py
La tabla `Formulas-CnHnNnOn-DBE-Acetone.txt` (Zenodo 18891055) lista C, H, N, O y DBE. El 69 % de sus filas tiene
H impar, lo que indica iones; por eso se busca la fórmula neutra de cada variante con un H más (protonada) y con
un H menos (desprotonada). Solo cubre C, H, N, O: las variantes con S no pueden cotejarse aquí.
Cotejo por composición elemental; que una fórmula esté en la tabla no prueba que sea esta molécula.
"""
import re
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).parents[1]
g = pd.read_csv(ROOT / "results/tables/p2_variantes_v3_geometria.csv").drop_duplicates("grupo")
rows = [l.split() for l in open(ROOT / "data/raw/zenodo_18891055/Formulas-CnHnNnOn-DBE-Acetone.txt", errors="ignore").read().split("\n")[1:] if l.strip()]
T = np.array([r[:5] for r in rows if len(r) >= 5], float)
have = {tuple(map(int, r[:4])) for r in T}


def formula(smi):
    from rdkit import Chem
    from rdkit.Chem.rdMolDescriptors import CalcMolFormula
    m = Chem.MolFromSmiles(smi)
    f = CalcMolFormula(m)
    c = {el: int(n or 1) for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", f)}
    return f, c


out = []
for _, r in g.iterrows():
    f, c = formula(r.smiles)
    C, H, N, O, S = (c.get(k, 0) for k in "CHNOS")
    row = {"grupo": r.grupo, "formula_neutra": f, "con_S": S > 0}
    if S == 0:
        row["M+H_en_tabla"] = (C, H + 1, N, O) in have
        row["M-H_en_tabla"] = (C, H - 1, N, O) in have
        row["M_en_tabla"] = (C, H, N, O) in have
        row["n_formulas_mismos_C_N_O"] = int(sum((a, n, o) == (C, N, O) for a, _, n, o in have))
    out.append(row)
t = pd.DataFrame(out)
t.to_csv(ROOT / "results/tables/p6_formulas_ms_variantes.csv", index=False)
print(len(T), "fórmulas en la tabla")
print(t.to_string(index=False))
