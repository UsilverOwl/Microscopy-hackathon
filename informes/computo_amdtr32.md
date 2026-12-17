# Cómputo en el servidor servidor-calculo

**En resumen:** el servidor está prácticamente libre y tiene de sobra para este proyecto: 64 hilos, 251 GB de RAM y dos GPU NVIDIA con OpenCL. otro usuario y otro usuario también entran a menudo, así que lo usamos con prioridad baja y sin pasar de la mitad de la máquina.

## Estado medido (2026-12-15, 16:52)
| Recurso | Valor | Lectura |
|---|---|---|
| CPU | Threadripper PRO 5975WX, 32 núcleos / 64 hilos | carga media 0,5 → libre |
| RAM | 251 GB en total, 219 GB disponibles | libre |
| Disco `/home` | 2,4 TB libres | sobra |
| GPU 0 | RTX 2070 SUPER, 8 GB, uso 5 % | solo `llama-server` (tuyo, 166 MB) |
| GPU 1 | T400, 4 GB, uso 0 % | libre |
| Usuarios conectados | solo tú | |
| Usuarios que entran con frecuencia | otro usuario, otro usuario | no tenían procesos de cálculo activos |
| Gestor de colas (Slurm/PBS) | no hay | hay que autolimitarse |

## Reglas de convivencia (las aplico en todos los cálculos)
1. **Prioridad mínima**: todo se lanza con `nice -n 19 ionice -c3`, así cualquier proceso de otro usuario pasa delante.
2. **Tope de 32 hilos** (la mitad de la máquina), fijado con `OMP_NUM_THREADS` y con la cantidad de procesos en paralelo.
3. **Mirar antes de lanzar**: si la carga supera 32, se espera o se reduce el tamaño del lote.
4. **GPU**: se usa la T400 o la 2070 solo si no las está usando otro usuario. Hoy el `llama-server` en la 2070 es tuyo.
5. **Archivos**: solo dentro de `~/Hackathon/` del servidor.

## Qué hay montado
- Código copiado a `~/Hackathon/reto-1-4-afm/` (sin datos crudos ni PDF).
- Entorno `afm` creado con conda a partir del mismo `environment.yml` que el portátil.
- Detalle práctico: tu `.bashrc` del servidor imprime "GROMACS cargado" al entrar, y eso rompe `rsync`. Copio con `tar` por SSH, que sí funciona.

## Plan de uso
- **Portátil**: desarrollo, pruebas pequeñas y figuras.
- **servidor-calculo**: los lotes grandes (fase 3: barrido de parámetros de punta; fase 5: muchos candidatos por sitio), relajaciones con xtb en paralelo y, si compensa, ppafm por GPU.
- Los resultados vuelven al portátil y se versionan solo las tablas y figuras.
