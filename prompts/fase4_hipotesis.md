Lee CLAUDE.md, NOTAS_FASE_2.md, NOTAS_FASE_3.md, docs/02_metodologia_pipeline.md (paso [4]) y la sección "Fase 4" de docs/03_plan_fases.md.

1. Crea configs/sustituyentes.yaml (al menos –H, –CH3, –OH, –NH2, –CHO, –COOH, –C2H5, –OCH3; justifica cada inclusión con la química del extracto y la bibliografía).
2. Implementa src/afmstruct/hypotheses.py: núcleo(s) de la fase 2 × sitios × sustituyentes; filtros RDKit (valencia, carga, DBE) y compatibilidad con las fórmulas de FT-ICR MS del artículo cuando estén disponibles (usa su error de masa).
3. Prior: uniforme dentro de lo permitido como base, más una variante informada; ambos en configs/.
4. Rotámeros/conformaciones como sub-hipótesis.
5. Cuenta los candidatos por molécula; si son demasiados para simular, implementa puntuación local por sitio + búsqueda en haz y justifícalo.
6. Comprueba que, para las moléculas conocidas, la estructura publicada está entre los candidatos.
7. Guarda results/candidates/<molecula>.csv (SMILES, fórmula, DBE, compatibilidad MS, prior). NOTAS_FASE_4.md, commit y detente.
