Lee CLAUDE.md, NOTAS_FASE_2.md, docs/02_metodologia_pipeline.md (pasos [5] a [7]) y la sección "Fase 3" de docs/03_plan_fases.md.

Objetivo: demostrar que el simulador y la métrica funcionan en moléculas de estructura CONOCIDA antes de usarlos en las desconocidas.
1. Pipeline SMILES → RDKit (ETKDG) → GFN2-xTB → ppafm (punta CO). Revisa la documentación/código instalado de ppafm para la API real; no la supongas.
2. Barridos en z que cubran el rango experimental. Primero solo Lennard-Jones; luego, si es viable, con electrostática.
3. Registro exp/sim y métricas (ZNCC, SSIM, residuo en Hz con escala/offset libre) sobre toda la pila en z. Define la política para θ (perfil o marginalización) y aplícala igual a todo.
4. Prueba de discriminación: para cada conocida, variantes con un sustituyente cambiado; ¿gana la correcta? ¿con qué margen?
5. Estima σ_eff (ruido + error de modelo) desde los residuos; guárdalo con el rango de θ en configs/.
6. Si ppafm no reproduce razonablemente las conocidas, detente y explícame por qué antes de seguir.
7. NOTAS_FASE_3.md con figuras lado a lado y tabla de discriminación, commit y detente.
