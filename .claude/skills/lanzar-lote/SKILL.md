---
name: lanzar-lote
description: Cómo lanzar un cálculo largo (lotes de ppafm, xTB, ORCA, entrenamiento) en el servidor compartido servidor-calculo sin molestar a otros usuarios y de forma que sobreviva a la desconexión. Úsala antes de cualquier corrida de más de un par de minutos.
---
# Lanzar un lote en servidor-calculo

El servidor es compartido (otro usuario, otro usuario). Límite del proyecto: **32 hilos en total**, prioridad mínima.

1. **Antes:** `uptime` (no lances si la carga a 1 min supera 32) y, si vas a usar GPU, `nvidia-smi` (solo si nadie más la usa; el `llama-server` de la GPU 0 es de Peter).
2. **Depura con un subconjunto** (1 a 3 casos) en primer plano. No lances el lote entero sin haber visto terminar bien un caso.
3. **Reparte hilos:** `n_procesos × OMP_NUM_THREADS ≤ 32`. Fija también `MKL_NUM_THREADS` y `OPENBLAS_NUM_THREADS`.
4. **Lanza desacoplado**, con el registro dentro del proyecto (nunca en `/tmp`):
   ```bash
   mkdir -p sims/<fase>
   OMP_NUM_THREADS=4 setsid nohup nice -n 19 ionice -c3 \
     ~/miniconda3/envs/afm/bin/python -u scripts/<script>.py configs/<cfg>.yaml \
     > sims/<fase>/<nombre>.log 2>&1 & disown; echo PID $!
   ```
   Sin `-u` el log sale vacío y parece que no arrancó.
5. **Comprueba que arrancó por tiempo de CPU**, no por el log: `ps -o pid,etime,time,pcpu,cmd -p <PID>`.
6. **Anota** en `informes/ESTADO.md` (sección "En curso"): máquina, PID, log, hora de lanzamiento y cómo saber que terminó. Los archivos viajan entre máquinas; los procesos no.
7. **Para detener:** `kill <PID>` de lo que tú lanzaste. Nunca `pkill -f`, y tampoco un bucle `for p in $(pgrep -f '<patrón>'); do kill $p; done`: el patrón aparece en la propia orden de shell, que también casa y se mata (ocurrió el 2026-12-16). Busca los PID con `ps -eo pid,args | awk '/patrón/ && !/awk/'`, revísalos y mátalos uno a uno.
8. El lote debe ser **reanudable**: cada caso escribe su salida al terminar y se salta si ya existe.
