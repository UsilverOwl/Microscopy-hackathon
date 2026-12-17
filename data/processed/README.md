# data/processed

Derivados de `data/raw/`. No se versionan (se regeneran); cada archivo lleva al lado un `.json` con el script, la configuración y el commit que lo produjo.

| Carpeta | Contenido | Lo genera |
|---|---|---|
| `pilas/<M>_pila.npz` | Pila Δf (z, y, x) en Hz, alturas Z, corriente, ruido y nivel del sustrato por corte, números de barrido | `scripts/p1_construir_pilas.py` + `configs/pilas.yaml` |
| `descriptores/<M>_zmin.npz` | Mapa z* del mínimo de Δf(z), Δf en el mínimo, máscara de validez, incertidumbre, y z* con registro | ídem |

Lectura: `afmstruct.preprocess.Stack.load("data/processed/pilas", "M4")`.
