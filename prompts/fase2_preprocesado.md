Lee CLAUDE.md, NOTAS_FASE_1.md, docs/02_metodologia_pipeline.md (pasos [1] a [3]) y la sección "Fase 2" de docs/03_plan_fases.md. Trabaja con las moléculas objetivo acordadas en NOTAS_FASE_1.md (y las conocidas que sirvan de control).

1. Propón primero un plan breve (5 a 10 líneas) y luego implementa src/afmstruct/io.py, preprocess.py y features.py, con pruebas en tests/.
2. Preprocesado: fondo con la molécula enmascarada, deriva/alineamiento entre canales y alturas, estimación de ruido σ por imagen. Parámetros en configs/preprocess.yaml.
3. Extracción del núcleo: grafo de anillos/enlaces y sitios periféricos candidatos a grupo R; para cada sitio, perfil de intensidad frente a z (si hay varias alturas).
4. Control: compara el grafo extraído con las estructuras publicadas de las moléculas conocidas; reporta coincidencias y discrepancias.
5. Figuras por molécula: procesada + grafo + sitios numerados; perfiles en z.
6. NOTAS_FASE_2.md (con Observado / Interpretación separados), commit y detente.
