Lee CLAUDE.md, docs/00_reto.md, docs/02_metodologia_pipeline.md y la sección "Fase 0" de docs/03_plan_fases.md.

Ejecuta solo la Fase 0:
1. Inicializa git y la estructura de carpetas de CLAUDE.md, con .gitignore (data/raw/ y resultados pesados fuera del control de versiones).
2. Crea el entorno reproducible (environment.yml con conda-forge, o requirements.txt + venv si no hay conda). Dime qué comandos vas a ejecutar antes de instalar. Detecta mi sistema operativo y si hay GPU/OpenCL.
3. Instala y prueba ppafm con un ejemplo oficial pequeño; guarda la figura en results/figures/fase0_ppafm_test.png. Comprueba xtb y RDKit.
4. Verifica las referencias marcadas [C] en docs/01_bibliografia.md (que el DOI resuelva y coincida título/autores/año). Corrige o marca. Descarga a reference/papers/ solo PDFs de acceso abierto.
5. Escribe NOTAS_FASE_0.md con lo hecho, versiones instaladas, problemas y decisiones pendientes. Haz commit y detente.
