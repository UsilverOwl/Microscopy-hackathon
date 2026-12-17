# Reto 1.4: estructura molecular a partir de imágenes HR-NC-AFM

Flujo reproducible para poner a prueba estructuras químicas candidatas frente a pilas de imágenes de AFM sin contacto con punta CO (desplazamiento de frecuencia Δf y corriente túnel) y frente a curvas puntuales Δf(z). El foco está en los grupos funcionales laterales. Cada resultado va con su incertidumbre, o con la razón por la que no se puede estimar.

Reto propuesto por Eric Altman (Yale) y Percy Zahl (BNL). Enunciado: `docs/00_reto.md`.

## Qué se puede decir y qué no (molécula 4 del artículo de referencia)

- El flujo completo funciona y se reproduce: SMILES → geometría (xTB) → imagen simulada (ppafm) → registro y puntuación frente a la pila medida, con el mismo espacio de búsqueda para todas las candidatas y criterios fijados antes de correr.
- **En el sitio estudiado no se asigna grupo.** H, NH2 y OH quedan a 0,011 de ZNCC o menos entre sí; no se descartan {H, NH2, OH, SH, CHO, CN}. Los grupos voluminosos puntúan peor.
- En pruebas simulación contra simulación, el grupo se recupera en un 82 % de los casos con una punta cargada y en un 64 % con otra conformación; en ese caso las probabilidades no quedan calibradas, así que no se dan probabilidades sobre la molécula real.
- Con una molécula conocida (PTCDA, datos de BNL Box), el método la pone 3.ª de 24; su esqueleto sin los grupos anhídrido (perileno) puntúa algo por encima, así que no ha demostrado distinguir esos grupos de su ausencia.
- Las curvas puntuales Δf(z) muestran que el simulador acierta en la parte repulsiva y se queda corto en la atracción (×3,5–3,9). Aun así, la estructura del artículo es la que mejor encaja de 19 candidatas, sin distinguirse de su esqueleto sin COOH.
- Amplitud: ppafm usa amplitud pico a pico; la del instrumento (50–70 pm, Percy Zahl), si es cero a pico, corresponde a la simulación de 1,25 Å.

Resumen de 2 páginas: `informes/resumen_2paginas.pdf` (español) y `informes/summary_2pages_en.pdf` (inglés). Detalle con cifras, criterios y errores corregidos: `NOTAS_FASE_2.md`; resultados con figuras: `notebooks/02_metodo_y_resultados_M4.ipynb`.

## Datos

Dataset HR-AFM de Murchison (Zenodo 18891055, CC-BY), en formato GXSM (`.nc`, `.vpdata`). **No se incluye en el repositorio.** Para reproducir, descárgalo en `data/raw/zenodo_18891055/` y verifica las sumas con `python scripts/fase1_manifest.py` (compara con `data/raw/MANIFEST.csv`).

Datos de los organizadores en BNL Box (carpeta «2026-SPM-Hackaton», con moléculas conocidas: PTCDA, H2Pc, TOAT): se descomprimen en `data/raw/bnlbox_2026/`; sumas en `data/processed/bnlbox_2026_MANIFEST.csv`.

## Instalación

```bash
conda env create -f environment.yml   # entorno «afm»: numpy, scipy, RDKit, ASE, xTB, ppafm 0.4.1, pytest
conda activate afm
pytest -q tests
```
ORCA 6.1.1 y Multiwfn (solo para la parte DFT/QTAIM) se instalan aparte; ver `.claude/skills/orca-calculo/`.

## Estructura

| Carpeta | Contenido |
|---|---|
| `src/afmstruct/` | Paquete: lectura GXSM (`io`, `vpdata`), pilas Δf(x, y, z) (`preprocess`), simulación (`simulate`), registro y métricas (`score`), cubos DFT (`cube`), figuras (`plots`) |
| `configs/` | Todos los parámetros (`simulacion.yaml`, `validacion.yaml`, `pilas.yaml`…); ninguno en el código |
| `scripts/` | Un script por paso, numerado por paquete (`fase1_*`, `p1_*` … `p9_*`); cada uno dice en su cabecera qué hace y qué escribe |
| `notebooks/` | `01_pilas_y_mapa_de_alturas.ipynb`, `02_metodo_y_resultados_M4.ipynb` |
| `results/` | Tablas (`tables/`) y figuras (`figures/`); cada figura lleva el script y la configuración que la produjeron |
| `informes/`, `NOTAS_FASE_*.md` | Informes para el equipo y notas técnicas, con observación e interpretación separadas |
| `docs/` | Enunciado, bibliografía, metodología, registro de decisiones (`DECISIONES.md`) |
| `tests/` | Pruebas de los módulos |

## Orden de ejecución

1. `scripts/fase1_inventario.py`: inventario de barridos.
2. `scripts/p1_construir_pilas.py`: pilas Δf(x, y, z).
3. `scripts/p2_senuelos.py`: molécula del artículo frente a señuelos.
4. `scripts/p2_variantes_sitio.py`, `p3_recuperacion_sintetica.py`: biblioteca de grupos y prueba sintética.
5. `scripts/p4_aplicacion_sitio.py`: el sitio en la pila real.
6. `scripts/p7_vpdata_M4.py`, `p8_calibracion_curvas.py`, `p9_isodensidad.py`, `p9_senuelos_curvas.py`: curvas puntuales.
7. `scripts/p10_validacion_ptcda.py`: validación con PTCDA.
8. `scripts/p5_orca_qtaim.py`, `p8_cubos_densidad.sh`, `p9_figura_laplaciano.py`: DFT, QTAIM y laplaciano (opcional).

Semilla fija en `configs/simulacion.yaml`. Los cálculos largos se lanzaron con prioridad baja en un servidor compartido; los tiempos están en las notas.

## Licencia

Código bajo licencia MIT (archivo `LICENSE`). Los datos de Murchison (Zenodo 18891055) y de BNL Box no se redistribuyen aquí; consúltense sus fuentes y licencias.

## Autores

D. Aragón Giraldo (Grupo de Investigación en Fisicoquímica Aplicada y Computacional, Universidad del Quindío, Armenia, Colombia) y Pedro A. Guzmán-Cacua (Grupo de Bioquímica Teórica, GBQT, Escuela de Química, Universidad Industrial de Santander, Bucaramanga, Colombia).
