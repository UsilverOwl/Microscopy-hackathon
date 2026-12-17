# Plan por fases

Cada fase termina con `NOTAS_FASE_N.md` y una pausa para que Peter revise. Los tiempos son orientativos para una hackathon.

## Fase 0: entorno y verificación (≈1 h)
**Tareas**
- `git init`, estructura de carpetas de `CLAUDE.md`, `.gitignore` (excluir `data/raw/`, resultados pesados).
- Entorno (`environment.yml` o `requirements.txt`): numpy, scipy, matplotlib, scikit-image, pandas, pyyaml, rdkit, ase, ppafm, xtb (conda-forge), pytest, más lectores SPM según formato (se ajusta en la fase 1).
- Prueba mínima de ppafm (ejemplo oficial, p. ej. una molécula pequeña) para comprobar que funciona en CPU o GPU.
- Verificar las referencias **[C]** de `docs/01_bibliografia.md`; descargar PDF de acceso abierto a `reference/papers/`.

**Criterios de aceptación**
- `python -c "import ppafm, rdkit, ase"` funciona; xtb responde a `xtb --version`.
- Un ejemplo de ppafm produce una figura en `results/figures/fase0_ppafm_test.png`.
- Todas las referencias marcadas [V] o con nota de por qué no se pudieron verificar.

## Fase 1: reconocimiento del dataset (≈1 a 2 h) · SOLO LECTURA
**Tareas**
- Descargar el dataset a `data/raw/` (o confirmar que Peter lo colocó). Registrar fecha, URL, tamaño y suma SHA-256 de cada archivo en `data/raw/MANIFEST.csv`.
- Inventario: tipos de archivo, número de moléculas, canales (Δf, I, z), alturas disponibles por molécula, metadatos clave, documentos/README incluidos.
- Relacionar cada imagen con las moléculas del artículo PSJ (cuáles tienen grupos R pendientes).
- Galería de vistas rápidas (una figura por molécula con todos sus canales y alturas).

**Criterios de aceptación**
- `results/tables/inventario.csv` completo; `results/figures/galeria/`.
- Respuesta escrita a: ¿hay pilas en z? ¿hay mapas I alineados con Δf? ¿hay metadatos físicos? ¿cuántas moléculas tienen R pendientes?
- Lista priorizada de 2 a 4 **moléculas objetivo** con justificación. Ningún archivo de `data/raw/` modificado (verificar con las sumas).

## Fase 2: preprocesado y extracción del núcleo (≈3 h)
**Tareas**
- `src/afmstruct/io.py`, `preprocess.py`, `features.py` con pruebas.
- Fondo, deriva, alineamiento, estimación de ruido por imagen.
- Extracción del grafo del núcleo y detección de sitios periféricos candidatos a R, con su perfil de intensidad frente a z.

**Criterios de aceptación**
- Para las moléculas con estructura publicada, el grafo del núcleo extraído coincide con el publicado (anillos y conectividad); discrepancias explicadas.
- Ruido σ estimado para cada imagen objetivo.
- Figura por molécula objetivo: imagen procesada + grafo superpuesto + sitios R numerados.

## Fase 3: validación del simulador (≈3 h)
**Tareas**
- Pipeline RDKit → xTB → ppafm para moléculas **conocidas** del dataset (o del artículo).
- Ajustar parámetros de punta y alturas en esas moléculas; elegir política para θ.
- Prueba de discriminación: para cada conocida, simular variantes con un R cambiado y comprobar si la métrica prefiere la correcta.
- Estimar el error de modelo (σ_eff) a partir de los residuos en las conocidas.

**Criterios de aceptación**
- Figuras lado a lado exp/sim en varias alturas, con métricas.
- Tabla: en cuántas conocidas la estructura correcta gana a sus variantes, con margen.
- Valor de σ_eff y rango de θ documentados en `configs/`.
- Si ppafm no reproduce las conocidas razonablemente, parar y discutir con Peter antes de seguir.

## Fase 4: generación de hipótesis (≈2 h)
**Tareas**
- `hypotheses.py`: núcleo(s) × sitios × biblioteca de sustituyentes (`configs/sustituyentes.yaml`), filtros RDKit, compatibilidad con fórmulas de MS, prior.
- Rotámeros/conformaciones como sub-hipótesis.
- Conteo de candidatos y estrategia (enumeración completa o por sitio + haz).

**Criterios de aceptación**
- Para cada molécula objetivo: lista de candidatos válidos (SMILES, fórmula, DBE, compatibilidad MS) y número total.
- La estructura publicada (si existe) está entre los candidatos.

## Fase 5: puntuación, posterior y calibración (≈4 h)
**Tareas**
- `simulate.py`, `score.py`: simular candidatos (LJ para cribar, LJ+electrostática para finalistas), comparar, posterior por estructura y por sitio.
- Prueba sintética ciega: ≥ 30 casos con respuesta conocida y ruido/θ realistas → exactitud, matriz de confusión por sustituyente, diagrama de fiabilidad, ECE/Brier; ajuste de temperatura en un subconjunto y evaluación en otro.
- Sensibilidad al prior, a la geometría de adsorción y a σ_eff.
- Aplicar a las moléculas objetivo.

**Criterios de aceptación**
- Tabla final por molécula: top-N con P, intervalo por bootstrap, alternativas no descartadas.
- Matriz de confusión sintética (–H/–CH3/–OH/–NH2/…) que cuantifique los límites.
- Calibración reportada honestamente.

## Fase 6 (opcional): contraste con ML (≈3 h)
**Tareas**
- Probar modelos preentrenados publicados (p. ej. del grupo de Alldritt/Oinonen; buscar el repositorio oficial y su licencia) sobre nuestros datos y sobre los sintéticos.
- Comparar sus hipótesis con las de la fase 5.

**Criterios de aceptación**
- Tabla de concordancia ML frente a análisis por síntesis; discrepancias analizadas. Sin reentrenamientos costosos sin consultar.

## Fase 7: informe y presentación (≈2 h)
**Tareas**
- `results/INFORME.md` (y PDF si se pide): workflow, validación, candidatos con probabilidades, límites, medidas recomendadas.
- Figuras finales; diagrama del pipeline; instrucciones para reproducir con un comando (`make all` o script).
- Borrador de 5 a 8 diapositivas para la presentación.

**Criterios de aceptación**
- Cada afirmación del informe enlaza a una figura/tabla o referencia [V].
- Un tercero puede reproducir resultados desde `data/raw/` con las instrucciones.
