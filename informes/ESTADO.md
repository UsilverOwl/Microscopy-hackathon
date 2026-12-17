# Estado actual del proyecto

*Se actualiza al final de cada sesión.*

## Dónde estamos
*Última actualización: 2026-12-16, 10:50, en servidor-calculo (revisión al retomar).*

**Qué hacer ahora: la «Cola autónoma» de `informes/PLAN_VIGENTE.md`** (A1–A8 con su estado). Entregables del jueves en su sección «Entregables».

Lo esencial de hoy (detalle en `NOTAS_FASE_2.md`):
- Amplitud: 50–70 pm (Percy Zahl). ppafm usa pico a pico, así que la fila del instrumento es 1,25 Å (D18, D19; que sean cero a pico es un supuesto sin confirmar).
- Calibración con curvas (P1b): no cumple. El simulador no reproduce la atracción (la medida es 3,5–3,9 veces mayor); las curvas prefieren 1,2 Å, compatible con el instrumento.
- Señuelos frente a curvas (P2d): la estructura del artículo es 1.ª de 19 por el residuo (99,6 % de los remuestreos); compatible con el esqueleto, no separa el COOH.
- Sitio de la molécula 4: sin asignación; H, NH2 y OH en cabeza.
- Validación con PTCDA (P2e): 3.ª de 24, cumple en la letra; el perileno (su esqueleto sin anhídridos) puntúa 0,030 por encima.
- Entregables: README, resúmenes ES/EN (2 páginas cada uno, coherentes con la auditoría de P2e), cuaderno 02 ejecutado sin errores, borrador de diapositivas (falta la diapositiva de PTCDA y la frase del guion).

**Corriendo (12:20):** nada. A9 hecha y revisada: la imagen de Δf no separa el tipo de átomo en H2Pc y TOAT; Δf sí sigue a la densidad DFT a 3 Å (ρ_s = 0,86 por clases de simetría). P2e-máscara: con máscara interior PTCDA pasa a 1.ª. Diapositivas: borrador completo (8, con PTCDA y A9). **B1–B5 hechos (19:10).** B1 v3: 9/23/13 parejas, NH2–OH indistinguible; B2 retirado por fuga; B3: verdad 1.ª en 12/12, sin separar O/NH ni N/CH; resúmenes y 15 diapositivas al día con la URL del repositorio. **17-12, 14:30.** Hechos: D1 (z\*: no distingue), E1/E2 (moléculas 13 y 1 no encajan; la 2 encaja, OH compatible pero no distinguible de H), A-FDBM v2 (densidad completa: mejora TOAT 0,84 frente a 0,74; en simulación separa todas las parejas; en la pila real de M4 sin asignación). Entregables actualizados (resúmenes en 2 págs., mazo `diapositivas_v2_en` de 18 págs., guion v2, guía). Revisión de código de FDBM v2/E1/E2 en curso; después, publicar en GitHub (`scripts/publicar_instantanea.sh`). Pendiente de Peter: revisar el mazo y grabar el video.

Revisión al retomar (10:50): pruebas 17/17; `data/raw` verificado con los datos de BNL Box incluidos (5701 archivos, ninguno alterado; el verificador ahora lee también su manifiesto); cuadernos 01 y 02 sin errores; resúmenes de 2 páginas. Corregidas horas del plan posteriores a sus commits.

### Resumen del bucle para Peter
Hecho (cola en `informes/COLA_NOCHE.md`, detalle en `NOTAS_FASE_2.md`):
- **N1 señuelos:** la molécula 4 del artículo supera a 17 de 18 señuelos, pero el margen no se distingue de cero y el puesto depende de la amplitud.
- **N2 simulador:** recupera los anillos de coroneno y perileno en imagen simulada, mejor con rigidez de punta 0,5 N/m.
- **N3 variantes:** diez grupos R en un sitio, todos con el mismo enantiómero. En simulación la diferencia entre pares supera al ruido.
- **N4 prueba sintética:** con otra punta acierta el grupo en 0,825–1,00; con otra conformación, 0,635 (0,49 en los grupos que de verdad cambian) y las probabilidades no quedan calibradas.
- **N5 sitio real:** sin asignación. H, NH2 y OH empatan; CH3, OCH3 y COOH quedan algo por debajo; el etilo hacia la punta, bastante por debajo (una sola orientación).
- **N6 DFT + QTAIM:** H, NH2, OH y SH calculados con ORCA; O y S en el plano del anillo, NH2 piramidal (sus H a ~0,3 Å; corregido por la auditoría A8); tres caminos de enlace no covalentes.
- **N7:** cuaderno 02 e informe.
- **N9 (parte):** con punta cargada, H y OH siguen empatando.

- **N13 curvas puntuales (06:50):** los mapas de corriente están en nA (no pA); el cero de Δf está en +3,4 Hz; la deriva de M4 es de 2,7 Å en 3,6 h, mucho mayor de lo supuesto. Ninguna curva cae sobre el sitio estudiado.
- **N11 figura QTAIM** (`results/figures/p5_qtaim_sobre_M4.png`; el grafo no sigue las crestas a la vista) y **N12 fórmulas de masas** (no discriminan).
- **N16 deriva entre cortes:** dejar que cada corte se recoloque hasta ±1,6 Å no cambia el resultado del sitio.

Segunda parada (06:50), por qué: lo que queda de la segunda tanda es la electrostática con potencial DFT (N15), que pide una comprobación de signo y unidades y del orden de una hora de cálculo por molécula, la corriente en el sitio (N14), la bibliografía y la red. Ninguna cabe con garantías antes de que revises, y prefiero que decidas con lo que hay. No saltó ninguna regla de parada automática.

No hecho: N8 (red preentrenada; PyTorch ya está instalado en el entorno `afm-ml`), la geometría aplanada de N9, N10 (deriva de M1 y bibliografía). Sin auditar: las secciones N6 y N9 de las notas.

Por qué paré antes de las 07:30: lo que quedaba aporta poco al entregable de mañana y cada iteración relee una conversación ya muy larga. No se cumplió ninguna regla de parada automática.

Errores detectados por las revisiones y corregidos durante la noche: restricción de giro que penalizaba a la molécula del artículo; lectura errónea de las alturas de N2; prueba sintética tautológica; variantes en enantiómeros distintos; altura ajustada solo para un candidato en N5; informe que afirmaba más que las notas.

## Lo que ya sabemos de los datos
- 13 carpetas, 337 barridos, 2042 `.nc` de GXSM; tablas en `results/tables/` (`inventario.csv`, `inventario_barridos.csv`, `pilas_z.csv`, `mapeo_carpetas_fig10.csv`).
- Cada imagen es un mosaico: la ventana recién medida es donde `Topo == z_setpoint`. 219 barridos con ventana completa.
- Pilas en z (alturas con ventana completa): M5 26, M3 25, M1 21, M11 18, M2 16, M10 16, M4 15, M9 14, M7 12.
- Carpeta ↔ Figura 10 del PSJ: M1 = 13, M4 = 4, M7 = 2, M3 = 1, M0 = 5 (confianza alta); M5 = 6 (media). El resto, sin asignar.
- Corriente túnel en la misma malla que Δf en 287 barridos; está en nA (N13, confirmado por Percy Zahl).
- Amplitud de oscilación: 50–70 pm según Percy Zahl (D18, D19).

## Decisiones pendientes de Peter
Ver «Decisiones que siguen pendientes de Peter» en `informes/PLAN_VIGENTE.md`.

## Pendientes técnicos
- **Primera comparación simulación–experimento hecha (molécula 4, exploratoria):** ZNCC media 0,830 frente a 0,790 de una molécula de control distinta. La métrica sobre la ventana completa casi no discrimina; hay que restringirla al interior de la molécula o filtrar. Detalle y figura en `NOTAS_FASE_2.md`.
- SMILES de las moléculas 4, 6 y 13 verificados contra los gráficos vectoriales del PDF y aprobados por Peter (D6).
- Para ver figuras por SSH desde kitty: `python3 scripts/ver.py <archivo.png>`.
- Paquete 0, hecho: ORCA en paralelo, QTAIM con Multiwfn (`scripts/multiwfn_run.sh`), cubos de potencial y densidad. Falta: lector propio de cubos para ppafm (el de ppafm los lee mal), PyTorch, abrir datos de alcanfor.
- Entornos conda: `afm` (trabajo) y `motif` (solo aporta la biblioteca que necesita Multiwfn).
- Paquete 1, falta: modelo de deriva; SMILES de las estructuras 4, 6 y 13 del PSJ (necesita a Peter); el grafo del núcleo automático NO funciona en los datos reales (sí en la prueba sintética); auditorías en curso.
- Cadena de simulación probada: xTB 0,5 s y ppafm 33 s por candidata (4 hilos). Umbrales de validación fijados en `configs/validacion.yaml`.
- Hallazgo abierto: la deriva domina el error del mapa de alturas. Lateral: 0,7–1 Å por pila en M1, unos 2 Å en M5. Hay además deriva vertical sin cuantificar. Hoy no hay una incertidumbre defendible de z*.
- Auditorías hechas (2026-12-15): ambas encontraron errores, ya corregidos; lista en `NOTAS_FASE_2.md`, «Qué estaba mal» y «No corregido todavía».
- Ruido por píxel corregido: 0,20–0,25 Hz (antes 0,09, subestimado). M5 pierde sus tres cortes más cercanos por un salto de nivel.
- 16 referencias nuevas verificadas, sin pasar aún a `docs/01_bibliografia.md` ni a Zotero; 3 correcciones a la bibliografía sin aplicar (§9 de la ruta).
- PDF: en `reference/papers/` hay 26. Faltan por descarga manual Kaiser 2022, Oinonen 2022 *MRS Bull.*, Schuler 2013, van der Heijden 2016, Schuler 2017 y Zahl 2021. En Zotero del servidor siguen sin sincronizarse los PDF.

## En curso
- **servidor-calculo**, desde las 10:43: `sims/paquete2/p10b_mascara.sh` (ver «Dónde estamos»).
- Entornos conda: `afm` (trabajo), `motif` (biblioteca para Multiwfn), `afm-ml` (PyTorch 2.5.1 con CUDA, sin usar).

## Siguiente paso
La cola autónoma A1–A7 de `informes/PLAN_VIGENTE.md`; después, lo que depende de Peter (diapositivas, video, GitHub).
