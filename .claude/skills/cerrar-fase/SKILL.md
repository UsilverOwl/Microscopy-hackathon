---
name: cerrar-fase
description: Lista de comprobación para cerrar una fase del proyecto (NOTAS_FASE_N.md, auditoría, sumas de data/raw, pruebas, ESTADO, bitácora, commit). Úsala cuando se termine el trabajo de una fase y antes de detenerse.
---
# Cerrar una fase

Hazlo en este orden. Si un paso falla, se arregla o se declara en las notas; no se salta en silencio.

1. **Datos crudos intactos:** `~/miniconda3/envs/afm/bin/python -I scripts/fase1_manifest.py verificar` debe dar `faltan 0 | nuevos 0 | alterados 0`. Copia la línea a las notas.
2. **Pruebas:** `PYTHONPATH=src ~/miniconda3/envs/afm/bin/python -m pytest -q tests`. Cada módulo nuevo de `src/afmstruct` tiene al menos una prueba.
3. **Criterios de aceptación:** relee la sección de la fase en `docs/03_plan_fases.md` y marca cada criterio como cumplido, no cumplido o cumplido en parte, con la evidencia.
4. **`NOTAS_FASE_N.md`:** qué se hizo; resultados con números, separados en "Observado:" e "Interpretación:"; figuras con el script y la configuración que las generó; dudas abiertas; decisiones para Peter; coste.
5. **Auditoría independiente:** lanza el subagente `auditor-rigor` sobre las notas y, si hubo código que produce cifras, `revisor-codigo-cientifico` sobre ese código. Corrige lo que bloquea; lo demás va a "dudas abiertas".
6. **Informe para Peter** en `informes/faseN_*.md`: conclusión primero, lenguaje llano, lo que tiene que decidir.
7. **Decisiones:** si Peter decidió algo durante la fase, regístralo en `docs/DECISIONES.md`.
8. **Estado:** actualiza `informes/ESTADO.md` y añade la entrada a `informes/BITACORA.md`. Si queda algo corriendo, anota máquina, PID, log y hora.
9. **Commit** pequeño y descriptivo. Sin push.
10. **Detente.** No empieces la fase siguiente sin que Peter lo pida.
