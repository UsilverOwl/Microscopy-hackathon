Lee CLAUDE.md, NOTAS_FASE_3.md, NOTAS_FASE_4.md, docs/02_metodologia_pipeline.md (pasos [6] a [8] y sección 4) y la sección "Fase 5" de docs/03_plan_fases.md.

1. Antes de gastar cómputo, estima cuántas simulaciones harán falta y cuánto tiempo; propón el plan y espera mi OK si supera ~1 h de cómputo.
2. Implementa simulate.py y score.py: cribado con LJ, finalistas con LJ + electrostática; posterior por estructura y marginal por sitio P(R_k | D).
3. Calibración ciega sintética: ≥ 30 casos con respuesta conocida, θ y ruido realistas (incluida deriva e inclinación de punta). Exactitud top-1/top-3, matriz de confusión por sustituyente, diagrama de fiabilidad, ECE y Brier. Ajusta la temperatura en un subconjunto y evalúa en otro distinto.
4. Sensibilidad: prior, geometría de adsorción, σ_eff.
5. Aplica a las moléculas objetivo. Para cada una: top-N con probabilidad e intervalo (bootstrap), distribución por sitio, alternativas no descartadas y qué medida las distinguiría.
6. Sé explícito sobre los límites (p. ej. si –OH y –NH2 no se separan).
7. Tablas en results/tables/, figuras en results/figures/. NOTAS_FASE_5.md, commit y detente.
