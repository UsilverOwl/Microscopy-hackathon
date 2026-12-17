# CLAUDE.md: Reto 1.4, estructura molecular por HR-NC-AFM

## Quién y qué
- Trabajas con Peter en una hackathon. **Escribe siempre en español** (código, nombres de variables y docstrings pueden ir en inglés).
- Reto 1.4 (Eric Altman, Yale; Percy Zahl, BNL): determinar la estructura química de moléculas desconocidas a partir de imágenes HR-NC-AFM de desplazamiento de frecuencia (Δf) y mapas de corriente túnel (I), más información de contexto y reglas de la química. Enunciado completo: `docs/00_reto.md`.
- Entregables del reto: (1) un **workflow** reproducible, (2) **estructuras candidatas** con identidad atómica y conectividad, (3) foco en **grupos funcionales laterales ligeramente fuera del plano** (no solo el núcleo aromático), (4) **estimaciones de confianza estadística** para cada estructura propuesta.
- Antes de cualquier trabajo, lee `docs/02_metodologia_pipeline.md` y la sección de la fase actual en `docs/03_plan_fases.md`.

## Forma de trabajo
- **Una fase a la vez.** Haz solo lo que pide el prompt de la fase. Al terminar, escribe `NOTAS_FASE_N.md` (qué hiciste, resultados con números, figuras, dudas abiertas, decisiones que Peter debe tomar, coste aproximado si lo sabes) y **detente**. No empieces la fase siguiente sin que Peter lo pida.
- Si un paso es ambiguo, elige la interpretación más razonable, dila explícitamente y sigue. Pregunta solo cuando la decisión cambie el objetivo científico.
- Planifica antes de programar algo grande; propón el plan en 5 a 10 líneas.
- Commits pequeños con git al cerrar cada subtarea.

## Rigor científico (no negociable)
1. **No inventes.** Ninguna referencia, DOI, valor de parámetro, formato de archivo o resultado sin fuente o medición. Si citas algo, que esté en `docs/01_bibliografia.md` o verifícalo (DOI que resuelve, PDF o página oficial). Marca lo no verificado como `[SIN VERIFICAR]`.
2. **Separa observación de interpretación.** En las notas: "Observado:" (lo que dice el dato) frente a "Interpretación:" (hipótesis).
3. **Los datos crudos son de solo lectura.** `data/raw/` no se modifica nunca. Todo derivado va a `data/processed/` con el script que lo generó.
4. **Reproducibilidad.** Semillas fijas, versiones de paquetes en `environment.yml`/`requirements.txt`, parámetros en archivos de configuración (`configs/*.yaml`), no en el código. Cada figura indica el script y los parámetros que la produjeron.
5. **Valida el método antes de usarlo en lo desconocido.** El simulador (ppafm) y la puntuación deben reproducir primero moléculas de estructura conocida (fase 3) y pruebas sintéticas con respuesta conocida (fase 5) antes de afirmar algo sobre las moléculas problema.
6. **Incertidumbre siempre.** Ningún resultado sin su incertidumbre o sin explicar por qué no se puede estimar. Las probabilidades que reportes deben estar calibradas en pruebas sintéticas; si no lo están, dilo.
7. **Hipótesis alternativas.** Para cada estructura propuesta, lista las alternativas plausibles que no se pudieron descartar y qué medida las distinguiría.
8. **Nada de ajuste a ojo.** Las comparaciones imagen experimental frente a simulada usan métricas definidas y parámetros molestos (altura punta-muestra, rigidez lateral de la punta, carga de la punta) optimizados o marginalizados de forma explícita, igual para todos los candidatos.
9. **Límites honestos.** El artículo de referencia (PSJ, doi 10.3847/PSJ/ae9a8d) dice que –CH3, –OH y –NH2 son difíciles de distinguir; si tu método tampoco puede, la respuesta correcta es una distribución de probabilidad, no un único grupo.

## Convenciones del proyecto
```
data/raw/          # dataset original, solo lectura
data/processed/    # derivados
src/afmstruct/     # paquete Python (io, preprocess, features, hypotheses, simulate, score, report)
configs/           # YAML de parámetros
notebooks/         # exploración (no lógica principal)
results/figures/   results/tables/   results/candidates/
tests/             # pytest; cada módulo con al menos una prueba
NOTAS_FASE_N.md    # resumen de cada fase
```
- Estructuras candidatas: SMILES canónico (RDKit) + XYZ relajado + archivo de metadatos (molécula, sitio, probabilidad, evidencia).
- Unidades explícitas en nombres o metadatos (Hz, pm, Å, nm, pA, V).

## Herramientas
- Python, numpy/scipy, matplotlib, scikit-image, RDKit, ASE, ppafm (`pip install ppafm`; usa GPU/OpenCL si hay, si no, CPU), xtb (GFN2-xTB) para relajar geometrías rápido. Lectores de datos SPM: elige según el formato real que encuentres en la fase 1 (p. ej. Nanonis `.sxm`/`.3ds`, Createc `.dat`, Gwyddion `.gwy`, GXSM `.nc`); verifica el lector con los metadatos antes de confiar en él.
- Comprueba las APIs de las librerías en su documentación o en el código instalado; no las supongas.

## Coste
- Trabajas con créditos de API limitados. Evita leer archivos binarios grandes enteros en el contexto, resume salidas largas, no repitas corridas caras sin motivo, usa subconjuntos para depurar.

## Seguridad y privacidad
- No escribas claves ni credenciales en ningún archivo. No subas el dataset a servicios externos. No hagas push a repositorios remotos sin que Peter lo pida.

## Cómputo en servidor-calculo (copia principal del proyecto desde 2026-12-15)
- Este directorio en `servidor-calculo:~/Hackathon/reto-1-4-afm` es la **copia principal**. La del portátil queda como respaldo y para Zotero.
- Entorno: `conda activate afm` (o `~/miniconda3/envs/afm/bin/python`).
- Servidor **compartido** (otro usuario, otro usuario): todo cálculo con `nice -n 19 ionice -c3`, **máximo 32 hilos** en total (`OMP_NUM_THREADS`, número de procesos), mira `uptime` antes de lanzar lotes y no lances si la carga supera 32. GPU (OpenCL NVIDIA: RTX 2070 SUPER, T400) solo si nadie más la usa (`nvidia-smi`).
- Lotes largos: en segundo plano con registro en `sims/<fase>/log`, nunca en `/tmp`.
- Informes para Peter en `informes/` (lenguaje claro, conclusión primero) y bitácora en `informes/BITACORA.md`; detalle técnico en `NOTAS_FASE_N.md`.

## Harness del proyecto (desde 2026-12-15)
**Memoria, de más a menos duradera.** Cada cosa tiene un solo sitio:
- `CLAUDE.md`: reglas que no cambian. `docs/DECISIONES.md`: decisiones de Peter y pendientes (consúltalo antes de proponer algo ya decidido).
- `informes/ESTADO.md`: dónde estamos y qué está corriendo (máquina, PID, log). `informes/BITACORA.md`: historia. `NOTAS_FASE_N.md`: detalle técnico.
- Memoria automática de Claude (`~/.claude/projects/.../memory/`): solo preferencias de Peter y datos del entorno que no están en el repositorio. No dupliques ahí el estado del proyecto.

**Guardas automáticas** (`.claude/settings.json`): las herramientas de edición no pueden escribir en `data/raw/`; el hook `.claude/hooks/guardia_bash.py` deniega `pkill -f` y pide confirmación si una orden de shell parece escribir en `data/raw/`. El hook mira el texto completo de la orden: para escribir esa frase en un archivo usa la herramienta de edición, no un heredoc.

**Habilidades** (`.claude/skills/`): `cerrar-fase`, `lanzar-lote`, `orca-calculo`, `anadir-referencia`. Si una habilidad contiene algo "sin verificar" y lo compruebas, actualízala.

**Subagentes** (`.claude/agents/`): `auditor-rigor` (audita notas e informes), `revisor-codigo-cientifico` (revisa código que produce cifras), `bibliografo` (busca, verifica y extrae de artículos). Reglas de uso:
- Delega lo que es independiente y paralelizable, o lo que necesita una mirada que no esté anclada en la tuya (auditoría, revisión). No delegues una comprobación de dos órdenes.
- Al revisor y al auditor se les da el archivo, no tu conclusión.
- El encargo incluye siempre: objetivo, qué está ya descartado, qué archivos leer, la regla de no inventar y el formato de respuesta.
- **Lo que devuelve un subagente es un testimonio, no un dato.** Antes de escribir una cifra o una cita suya en notas o informes, comprueba la fuente (abre la tabla, resuelve el DOI, mira la página del PDF).
- Como mucho 3 subagentes a la vez; ninguno lanza cálculos pesados sin seguir `lanzar-lote`.

**MCP.** Ninguno configurado, a propósito: Zotero se maneja con los scripts `scripts/zotero_*.py` por el conector local, y no hay otro servicio externo que el proyecto necesite. No añadas un servidor MCP sin que Peter lo apruebe (regla de privacidad: el dataset y los nombres no salen a servicios externos).

**Trampas del entorno.** `grep` está redefinido en este shell (ugrep) y a veces no devuelve nada: busca texto con python o con la herramienta de búsqueda. `/usr/bin/orca` no es ORCA de química: usa `~/soft/orca/orca`.

## Al retomar una sesión
Si Peter saluda al empezar ("hola de nuevo", "hola", "sigamos", "Hola, arranquemos", "hola, continuemos"): ejecuta `python3 -I scripts/zotero_check.py`, lee `informes/ESTADO.md`, **`informes/PLAN_VIGENTE.md`** (qué toca ahora y qué está corriendo), `docs/DECISIONES.md`, la última entrada de `informes/BITACORA.md` y el último `NOTAS_FASE_N.md`. Comprueba lo que esté en curso (`git log -3 --oneline`, `uptime`, registros en `~/Hackathon/tools/` o `sims/`) y responde con un resumen breve: dónde quedamos, qué cambió y cuál es el siguiente paso. No le preguntes de qué va el proyecto.
Antes de terminar cualquier sesión, actualiza `informes/ESTADO.md` y la bitácora.

## Zotero (también abierto en servidor-calculo)
- La bibliografía del reto está en la colección **Hackathon** de Zotero (20 fichas, etiqueta `reto-1.4-AFM`), sincronizada por zotero.org entre el portátil y el servidor.
- Para revisar que esté al día: `python3 -I scripts/zotero_check.py`. Lee una copia de `~/Zotero/zotero.sqlite`, sin tocar la original, y compara con la lista esperada: fichas que faltan, PDF que faltan en disco y fichas nuevas.
- Para **añadir** referencias o PDF: `scripts/zotero_push.py` (añade la entrada a REFS y ejecútalo con una sola clave para no duplicar: `python3 -I scripts/zotero_push.py reference/papers C128 <clave>`), que usa el conector local de Zotero (`http://127.0.0.1:23119/connector/`, endpoints `saveItems`, `updateSession` con target `C128` y `saveAttachment`) con metadatos de Crossref. Después, añadir el DOI a `ESPERADOS` en `scripts/zotero_check.py`. Nunca escribir directamente en `zotero.sqlite`.
- Estado al 2026-12-15: las 20 fichas ya se sincronizaron con el servidor, pero los 13 PDF todavía no estaban en disco. Si siguen faltando después de pulsar "Sincronizar" en Zotero, lo probable es que se haya llenado la cuota de almacenamiento de zotero.org. En ese caso, avisa a Peter. Mientras tanto, los PDF están en `reference/papers/`.
