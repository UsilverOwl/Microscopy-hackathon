---
name: orca-calculo
description: Cómo ejecutar ORCA en servidor-calculo para este proyecto (rutas, qué está verificado y qué no, convenciones de carpetas). Úsala antes de preparar cualquier cálculo DFT de candidatas.
---
# ORCA en servidor-calculo

## Verificado el 2026-12-15
- `~/soft/orca/orca` es **ORCA 6.1.1** y termina bien **en serie** (H2O, HF/def2-SVP, E = −75,961008949 Eh; `sims/orca_test/`).
- Hay otras instalaciones en `/usr/local/qc/` (5.0.4, 6.0.0, 6.0.1). La 6.0.1 arranca; no se probó más.
- `/usr/bin/orca` **no** es el programa de química (es un script de Python del sistema). Llama siempre a ORCA por su ruta completa.

## Paralelo: resuelto (2026-12-15)
- **Lanza siempre con `scripts/orca_run.sh <entrada.inp>`.** Corrige la ruta de bibliotecas de OpenMPI (el archivo `~/.openmpi/mca-params.conf` apunta a `lib` y están en `lib64`), pone prioridad baja y pasa `--bind-to none` para que varios trabajos no se pisen los núcleos. Comprobado: misma energía que en serie.
- **Reparto recomendado:** 4 procesos por trabajo (`%pal nprocs 4 end`), varios trabajos a la vez hasta 32 hilos en total. Escalado medido (r²SCAN-3c, 34 átomos, servidor con carga): eficiencia 0,90 con 4 y 0,78 con 8 respecto a 2. Tabla en `results/tables/p0_orca_escalado.csv`.
- `%maxcore` es memoria por proceso (3000 MB en `configs/orca.yaml`).

## Cadena ORCA → QTAIM y cubos: probada con fenol (2026-12-15, `sims/paquete0/cadena_fenol/`)
- `orca_2aim <base>` escribe `<base>.wfn` y `<base>.wfx` a partir del `.gbw`. Funciona.
- **Multiwfn**: lánzalo con `scripts/multiwfn_run.sh` (el binario necesita Motif, que viene del entorno conda `motif`).
  - Puntos críticos: respuestas `2, 2, 3, 7, 0, -10, q` → `CPprop.txt`. Fenol: 27 puntos críticos, 13 de enlace, como corresponde a 13 átomos, 13 enlaces y 1 anillo.
  - Cubos: respuestas `5, 12, 1, 2, 0, q` → `totesp.cub` (potencial electrostático, u.a.); `5, 1, 1, 2, 0, q` → `density.cub`. Malla «1» = paso de 0,38 bohr; el potencial tardó 29 s con 8 hilos.
- **`ppafm.io.loadCUBE` multiplica los valores del cubo por 27,2114 (hartree → eV)** y devuelve ejes (z, y, x). Es correcto para un cubo de potencial y absurdo para uno de densidad. Para tener los valores en unidades atómicas usa `afmstruct.cube.read_cube` (integra 48,5 de los 50 electrones del fenol). No es un fallo de ppafm: se anotó así por error y se corrigió en la auditoría del 2026-12-15.
- 🚫 **No conduzcas `orca_plot` por la entrada estándar sin límite de salida**: con un menú mal respondido repite el menú sin fin (escribió un log de 3,6 GB en 2 minutos). El tipo de gráfico 43 es el potencial electrostático y el 2 la densidad, pero la secuencia de respuestas correcta no está resuelta.

## Sin verificar (compruébalo antes de usarlo y actualiza esta skill)
- Convención de signo y unidades del potencial que espera ppafm (su código hace `potencial *= -1` con el comentario «eV → V»; los cubos de Multiwfn están en unidades atómicas).
- Coste por molécula del tamaño de las candidatas con un híbrido y base triple-zeta.

## Convenciones
- Un cálculo por carpeta: `sims/<fase>/orca/<molécula>/<candidata>/`. La entrada se genera con un script desde `configs/*.yaml` (funcional, base, dispersión, mallas); no se edita a mano.
- Nivel de teoría, versión de ORCA y la línea de palabras clave se guardan en los metadatos de la candidata.
- Comprueba `ORCA TERMINATED NORMALLY` y, en optimizaciones, la convergencia y la ausencia de frecuencias imaginarias si se calculan. Un cálculo que no terminó no produce números.
- Servidor compartido: sigue la skill `lanzar-lote` (`nprocs` cuenta para el límite de 32 hilos).
