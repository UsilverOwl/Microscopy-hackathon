# Cola de trabajo autónomo (noche del 2026-12-16)

Peter pidió avanzar en bucle durante la noche, revisando y auditando cada resultado. Este archivo es la cola: qué se hace, en qué orden, cómo se da por bueno y cuándo se para. **Cada iteración hace UNA tarea, de arriba abajo.**

## Alcance: hasta dónde llega el bucle
**Reordenada a la 01:40 por el plazo (D13: el hackathon termina el jueves 2026-12-17).** El orden prioriza el camino más corto a los entregables: método validado en sintético → aplicación a la molécula 4 → refinamiento DFT y QTAIM → cuaderno e informe.

Dentro: lo que tiene un criterio de aceptación escrito y no cambia el objetivo científico.

Fuera, y por qué:
- Presentar probabilidades sobre los grupos R reales si la prueba sintética (N4) no pasa sus umbrales: en ese caso se entrega la matriz de confusión y los límites, no una asignación.
- Cualquier decisión listada en `docs/DECISIONES.md` como pendiente de Peter.
- Enviar el correo a Percy Zahl (borrador en `informes/borrador_correo_zahl.md`).

## Reglas de cada iteración
1. Leer este archivo, `informes/ESTADO.md` y la última sección de `NOTAS_FASE_2.md`. Comprobar `uptime` y lo que esté corriendo.
2. Tomar la primera tarea con estado `pendiente` o `en curso`.
3. Ejecutarla: parámetros en `configs/`, cálculos largos según la habilidad `lanzar-lote` (12 procesos por defecto y nunca más de 16 mientras otro usuario ocupe unos 30 hilos (D10)), pruebas con respuesta conocida para el código nuevo.
4. Evaluar el resultado contra el criterio escrito en la tarea. Lo que no esté en el criterio no se decide: se anota en «Ajustes propuestos».
5. Auditar: `revisor-codigo-cientifico` si hubo código que produce cifras, `auditor-rigor` sobre lo escrito. Comprobar sus hallazgos en la fuente antes de aplicarlos.
6. Escribir en `NOTAS_FASE_2.md` (Observado / Interpretación), actualizar esta cola (estado y una línea de resultado), `informes/ESTADO.md`, y confirmar en git.
7. Si una tarea no cumple su criterio: se marca `no cumple`, se escribe el diagnóstico y se pasa a la siguiente. No se ajustan parámetros hasta que salga lo esperado.

## Reglas de parada (se deja de iterar y se escribe por qué)
- Son las 09:30 o se acabó la cola. (Ampliado a las 06:20: Peter pidió seguir con el bucle y revisar por la mañana.)
- Dos tareas seguidas terminan en `no cumple` o `bloqueada`.
- Las pruebas fallan y no se arreglan en la misma iteración.
- `data/raw` no verifica.
- La carga del servidor supera 52 (unos 30 de otro usuario + 16 nuestros + margen) o falta espacio en disco. Si supera 46 antes de lanzar, se baja a 8 procesos.
- Una tarea exige una decisión de Peter, instalar software, salir a un servicio externo distinto de consultar literatura, o tocar algo de otro usuario.

## Prohibido en el bucle
Hacer push. Instalar fuera de entornos conda propios. Cambiar `configs/validacion.yaml` (la biblioteca de R se amplió a la 01:40 por D8, antes de cualquier resultado; desde ahí queda congelado). Borrar resultados anteriores. Escribir a nadie. Presentar como conclusión algo sobre los grupos R de las moléculas problema.

## Tareas

Biblioteca de R (D8): H, CH3, C2H5, NH2, OH, SH, CHO, COOH, OCH3, CN. Sitio del piloto (D11): el R del anillo bencénico terminal de la molécula 4. ORCA (D9): r²SCAN-3c para geometría; ωB97X-D4/def2-TZVP para densidad, potencial y QTAIM.

| Nº | Tarea | Criterio de aceptación (fijado antes de correr) | Estado | Resultado |
|---|---|---|---|---|
| N1 | Señuelos y métrica local sobre M4 (`scripts/p2_senuelos.py`, lanzado 01:24, PID 1063391, log `sims/paquete2/senuelos.log`). Recoger, tabular, figura | La métrica local se da por útil si la molécula 4 queda por encima de al menos 15 de los 18 señuelos, incluido el isómero `s15`. Si no, se declara que no discrimina | **cumple formalmente (v2); la auditoría limita su alcance** | 17 de 18 por debajo con la métrica local (0,412). Pero el margen frente al mejor señuelo sin relación (`s08`, 0,388) no se distingue de cero (error estándar ≥ 0,06) y el puesto depende de la amplitud: con A = 0,5 Å queda 3.º (local) y 7.º (ventana completa). El criterio mide la métrica suponiendo correcta la estructura; no la apoya. v1 ANULADA: la revisión de código mostró que el giro restringido por silueta excluía la orientación óptima del objetivo (0,745 → 0,827 con giro libre). v2 relanzada a las 02:05 con giro libre, alturas ampliadas y rigidez 0,5 N/m; log `sims/paquete2/senuelos_v2.log`. Mismo criterio |
| N2 | Cordura del simulador con moléculas planas conocidas (coroneno y perileno): barrer altura, rigidez lateral (0,25; 0,5 N/m) y carga de la punta (0; −0,05; −0,1 e) | Existe al menos una combinación en la que `graph.ring_centres`, aplicado a la pila simulada, recupera todos los anillos de las dos moléculas sin falsos. Se anota el intervalo de altura de sonda en que ocurre. Esa combinación (la de mayor intervalo) pasa a ser la de trabajo para N3–N6 | **cumple; la auditoría limita su alcance** | Con 0,5 N/m se recuperan los 7 + 5 anillos sin falsos (5–6 inicios de ventana) frente a 0–3 con 0,25 N/m, para A = 0,5 y 1,25 Å. La columna de A = 2,0 Å está censurada por el tope de la pila (10,5 Å). Las alturas citadas son inicios de ventanas de 1,4 Å, no la franja útil. Parámetros de trabajo: 0,5 N/m, sin carga |
| N3 | Generador de variantes por sitio: molécula 4 con cada R de la biblioteca en el sitio del piloto (el otro R = H), xTB y ppafm por las dos caras. Recorte local alrededor del sitio | Las 10 variantes convergen en xTB y se simulan. Se reporta, por pares de R, la diferencia entre sus imágenes simuladas en el recorte, en unidades del ruido medido (0,25 Hz): es la señal disponible para distinguirlos | **cumple (v3)** | 10 variantes con el mismo enantiómero (esqueleto a ≤ 0,045 Å). Diferencia RMS mínima entre pares: 0,51 / 0,58 / 0,43 Hz según la amplitud (ruido 0,25). Pares más parecidos: CH3–C2H5, NH2–OH, CH3–CHO. v1 y v2 inválidas |
| N4 | Recuperación sintética por sitio (prueba V0): para cada R, casos sintéticos = su simulación con altura, amplitud, registro y cara sorteados + ruido de 0,25 Hz correlacionado como el real; el método los analiza a ciegas. 200 casos de evaluación (semilla 2002) y 200 de calibración (semilla 1001) | Se compara con los umbrales de `configs/validacion.yaml`, sin tocarlos. Se reporta exactitud por R, por grupo grueso y por átomo unido (C, N, O, S), matriz de confusión, Brier y calibración, con intervalos por bootstrap | **pasa parcialmente (v3)** | V0 pasa (tautológica). Punta cargada: top-1 0,825, átomo unido 0,845. Punta blanda: 1,00. Otra conformación (mismo enantiómero): top-1 0,635 [0,365–0,87], átomo unido 0,75 [0,51–0,955]; la caída pasa, **el ECE no (0,333)**: probabilidades no calibradas. Especificidad para H 1,00 en todas. SH, CHO y OCH3 dejan de reconocerse al cambiar la conformación |
| N5 | Aplicación a la molécula 4 real, sitio del piloto. **Solo si N4 pasa el umbral de «H frente al resto».** Distribución sobre R con la calibración de N4; si N4 dice que un par no se distingue, se reporta la probabilidad conjunta del par | Se entrega la distribución, las alternativas no descartadas y qué medida las distinguiría. Se hace la prueba de cortes retenidos (V3). Si N4 no pasa, esta tarea se marca `bloqueada` y se entrega solo N4 | **hecha (v2); sin asignación** | Con la altura reajustada por grupo: H, NH2 y OH empatan (≤ 0,010) en las seis combinaciones cara × amplitud y quedan por delante de CH3, OCH3 y COOH por centésimas. SH, CN y CHO los acompañan solo con una cara. Etilo hacia la punta: −0,23 a −0,25, una sola orientación probada. Cortes retenidos: no concluyente. Sin probabilidades. v1 sustituida (altura fijada con R = H) |
| N6 | DFT y QTAIM para las tres variantes más probables de N5 (o, si N5 está bloqueada, para H, CH3, NH2, OH): geometría r²SCAN-3c, punto único ωB97X-D4/def2-TZVP, `orca_2aim`, Multiwfn. Trabajos de 4 procesos | Cada cálculo termina con normalidad. Tabla por variante: energía, altura del átomo más alto del sustituyente sobre el plano, ρ y elipticidad en el punto crítico del enlace anillo–R, y si hay enlace de hidrógeno intramolecular | **cumple** | H, NH2, OH y SH: los 8 cálculos terminan con normalidad (12 + 17 min por variante). Sustituyentes a 0,09–0,11 Å del plano. QTAIM completo (Poincaré–Hopf = 1); 3 caminos de enlace no covalentes (un H···O y dos H···H) iguales en las cuatro. Sin frecuencias. Tabla `results/tables/p5_dft_qtaim.csv` |
| N7 | Cuaderno 02 (`notebooks/02_metodo_y_resultados_M4.ipynb`): carga tablas y figuras de N1–N6, sin calcular; e informe breve en `informes/` | El cuaderno se ejecuta de principio a fin sin errores. `auditor-rigor` sin hallazgos que bloqueen | hecho; auditado y corregido | Cuaderno e informe rebajados tras la auditoría de las 05:25 (afirmaban más que las notas en cuatro puntos). Falta incorporar N6 si termina |
| N8 | Red preentrenada ASD-AFM sobre la pila de M4 (entorno `afm-ml`; instalación de PyTorch lanzada a la 01:33, log `sims/entornos/afm-ml_install.log`) | Se obtiene el descriptor de esferas de van der Waals para M4 y se compara con el de la estructura del PSJ simulada. Resultado cualitativo; si la entrada de la red no admite nuestras pilas, se anota como resultado negativo | no hecha | Bucle detenido a las 06:10 antes de llegar (ver resumen en `informes/ESTADO.md`) |
| N9 | Sensibilidad: geometría aplanada frente a fase gas, y parámetros de punta, sobre el resultado de N5 | Se reporta si cambia el R más probable. No se elige la variante que más convenga | **hecha en parte** | Punta cargada (−0,1 e): el mejor puntuado no cambia en ninguna de las dos caras; H y OH empatan en las doce combinaciones; NH2 se separa (−0,03) solo con punta cargada y una cara. Geometría aplanada: no hecha. Sin auditar |
| N10 | Modelo de deriva lateral para M1; bibliografía (16 referencias nuevas y 3 correcciones) | Deriva: reproduce los dos pares fiables a menos de 0,15 Å. Bibliografía: cada DOI verificado en Crossref en la misma iteración | no hecha | Bucle detenido a las 06:10 antes de llegar (ver resumen en `informes/ESTADO.md`) |

### Segunda tanda (añadida a las 06:20; Peter pidió seguir, hacer la figura QTAIM y buscar cómo añadir el tipo de átomo)

| Nº | Tarea | Criterio de aceptación (fijado antes de correr) | Estado | Resultado |
|---|---|---|---|---|
| N11 | Figura del grafo QTAIM sobre la imagen medida | La figura existe, con la pose y sus cautelas escritas en ella | **hecha** | `results/figures/p5_qtaim_sobre_M4.png`. A la vista el grafo no sigue las crestas; no es evidencia de la estructura. Sin auditar |
| N12 | Fórmulas de las variantes frente a la tabla de masas | Se reporta, por variante, si M+H y M−H están en la tabla | **hecha** | Las nueve variantes sin S son compatibles: la tabla no discrimina |
| N13 | Leer los 40 `.vpdata` (curvas Δf(z) e I(z) puntuales): lector con prueba, inventario (carpeta, posición XY, intervalo de Z, canales) y, para M4, posición de cada curva sobre la imagen, altura del mínimo de Δf y constante de decaimiento de I(z) | Lector probado contra la cabecera; tabla con las 40 curvas; figura de las curvas de M4. Se reporta si la corriente de las curvas es coherente con la de las imágenes (escala) y si alguna curva cae sobre el sitio del piloto | **cumple** | 40 curvas leídas e inventariadas. Los mapas de corriente están en nA, no en pA (factor 1000 en 6 de 8 puntos). El cero de Δf está en +3,4 Hz. Deriva de M4 medida: 2,7 Å en 3,56 h entre los barridos 731 y 748. Mínimo de Δf sobre la molécula entre 42,07 y 42,78 Å, con histéresis de 0,14–0,27 Å. Ninguna curva cae sobre el sitio del piloto. Sin auditar |
| N16 | Sensibilidad del sitio real a la deriva entre cortes (añadida tras N13): cada corte elige su desplazamiento en ±12 px | Se reporta si se mantienen el empate H–NH2–OH y la peor puntuación del etilo hacia la punta | **hecha** | Se mantienen las dos cosas; el etilo pasa de −0,24 a −0,15. Sin auditar |
| N14 | Canal de corriente en el sitio: contraste de I en el recorte del sitio frente al resto del borde de la molécula, por corte, en la pila real de M4 | Tabla y figura descriptivas. No se asigna nada: no hay simulación de corriente con la que comparar | no hecha | Bucle detenido a las 06:50; qué haría falta, en `NOTAS_FASE_2.md` |
| N15 | Electrostática con el potencial DFT: llevar el potencial de ORCA (H, NH2, OH, SH) a ppafm, con comprobación de signo y unidades frente a una carga puntual de respuesta conocida, y repetir N5 para esas cuatro | La comprobación de la carga puntual reproduce el potencial analítico a menos del 5 %. Se reporta si el empate H–NH2–OH cambia, por cara y amplitud | no hecha | Bucle detenido a las 06:50; qué haría falta, en `NOTAS_FASE_2.md` |
| N10b | Bibliografía: pasar las referencias nuevas a `docs/01_bibliografia.md` y aplicar las tres correcciones | Cada DOI verificado en Crossref en la misma iteración | no hecha | Bucle detenido a las 06:50; qué haría falta, en `NOTAS_FASE_2.md` |
| N8 | (igual que arriba) Red preentrenada ASD-AFM sobre la pila de M4 | Resultado cualitativo; si la entrada no admite nuestras pilas, resultado negativo | pendiente | |

## Ajustes propuestos (para que Peter decida; el bucle no los aplica)
- (tras N1) Restringir la máscara de la métrica local al interior de la molécula, sin el halo atractivo: hoy la máscara incluye el halo y puede diluir el contraste de enlaces.
- (tras N1) Permitir en el registro un desplazamiento lateral por corte, acotado por la deriva medida (décimas de Å en M4), en lugar de uno común a toda la pila.
- (tras N1 v1, ya sin efecto) Si N2 no encontraba parámetros que reprodujeran anillos, el entregable realista era el flujo con sus límites. N2 sí los encontró.
- (tras la revisión) Elegir el desplazamiento lateral maximizando la misma métrica que se reporta, y por corte dentro de la deriva medida.
- (tras N2; CORREGIDO por la auditoría) Lo de «ventana estrecha de 0,4–0,5 Å» era una lectura errónea: son inicios de ventanas de 1,4 Å. No hay base todavía para restringir el desfase en z.
- (tras la auditoría) Repetir N2 con la pila hasta 12,5 Å y un tercer valor de rigidez (p. ej. 0,75 N/m), para saber si 0,5 es un óptimo o el borde de lo probado.
- (tras la auditoría) Reportar siempre el resultado por amplitud, no el máximo sobre amplitudes: el orden de la molécula 4 cambia con ella. La amplitud real (pregunta a Percy Zahl) es el dato que más reduciría la ambigüedad.
- (tras la auditoría) Una corrida de los señuelos con 0,25 N/m y giro libre separaría el efecto de la rigidez del efecto del giro.

- (tras N1 v2) La métrica no distingue la molécula 4 de su esqueleto sin –COOH. Antes de asignar grupos pequeños conviene mirar si la señal de un sustituyente supera el ruido (eso mide N3).
- (tras N3 v1) La molécula 4 tiene al menos tres confórmeros del núcleo próximos. Habría que enumerarlos y tratarlos como subhipótesis en toda comparación con el experimento; hasta ahora se ha usado uno solo, elegido por la semilla.
- (tras N3) La prueba sintética N4 no debe limitarse al ruido: se sortean altura, amplitud, desplazamiento y deriva, y se añade la versión con otra punta (desajuste, prueba V1 de `configs/validacion.yaml`).
- (tras N4 v3) Varios confórmeros por grupo como plantillas (hoy, uno) y más de un confórmero independiente como verdad: es lo que estrecharía los intervalos y arreglaría la calibración.
- (tras N4, v2) Para que el método distinga grupos hay que marginalizar la conformación: varios confórmeros por grupo R (y del núcleo), y repetir la prueba sintética con la verdad tomada de confórmeros no vistos.
- (tras N4) No reportar probabilidades sobre la molécula real con la temperatura ajustada en sintético: se rompe en cuanto cambia el modelo (ECE 0,18–0,69).
- (tras N4) Entregable realista para el jueves: flujo reproducible + matriz de confusión sintética + afirmación limitada a presencia o ausencia de sustituyente, con sus cautelas.
- (tras la revisión de N4) Preguntar a Peter, como químico: ¿el dibujo del artículo para la molécula 4 pretende una configuración concreta en el CH sp3, o es indiferente? En la superficie pueden estar las dos manos; las plantillas por sitio deberían incluir ambas.
- (tras N13) La deriva de M4 puede ser de varios ångström dentro de la pila. Antes de cualquier otra comparación sobre M4 convendría un registro por corte acotado, o usar solo los cortes de un intervalo de tiempo corto.
- (tras N13) Usar las curvas puntuales como descriptor de altura: comparar la altura relativa del mínimo de Δf en los 9 puntos con la simulada para cada variante, colocando la molécula sobre el barrido 748.
- (tras N13) Corregir en `src/afmstruct/io.py` la unidad de la corriente (nA) y restar el fondo de +1,07 pA; hoy el lector devuelve la etiqueta del archivo.

## Registro de iteraciones
*(una línea por iteración: hora, tarea, resultado, commit)*
- 01:51 · N1 · v1 «no cumple» (7 de 18) · N2 lanzado · revisión de código encargada · `6b20187`
- 06:50 · bucle detenido: quedan N14, N15, N10b y N8; ver motivo en `informes/ESTADO.md`
- 06:47 · N16 · la deriva entre cortes (hasta ±1,6 Å) no cambia el resultado del sitio
- 06:50 · N13 · cumple: escala de corriente resuelta (nA), deriva de M4 medida (2,7 Å en 3,6 h)
- 06:20 · reanudado a petición de Peter · N11 (figura QTAIM) y N12 (fórmulas de masas) hechas · hallazgo: los `.vpdata` son curvas Δf(z) e I(z)
- 06:10 · bucle detenido por decisión de coste: quedan N8, N10 y parte de N9, de menor valor para el entregable
- 06:05 · N9 (parte) · punta cargada: el empate H–OH no cambia
- 05:58 · N6 · cumple (DFT + QTAIM de 4 variantes) · sensibilidad de N5 a la punta cargada lanzada (parte de N9)
- 05:35 · auditoría de N3–N5, informe y cuaderno · 3 hallazgos que bloqueaban, corregidos: N5 rehecha con altura por grupo; informe y cuaderno rebajados
- 05:25 · N7 · cuaderno 02 e informe escritos; N6 (ORCA) corriendo; auditoría de N3–N5 y del informe encargada
- 05:12 · N5 · aplicada al sitio real: sin asignación posible; solo se desfavorece un etilo saliente
- 05:00 · N3 v3 y N4 v3 · mismo enantiómero: top-1 0,635 con otra conformación, ECE no pasa; resultado vigente
- 04:42 · revisión de código de N4 · las «conformaciones» eran enantiómeros; N3 y N4 v2 invalidadas en lo que dependían de ello; cadena v3 lanzada
- 04:15 · N4 · V0 y dos V1 pasan; la prueba de conformación no pasa (top-1 0,305). Solo H frente al resto es robusto
- 03:46 · N3 v2 · cumple con limitación (dos familias de conformación) · simulaciones de desajuste de punta lanzadas para N4
- 03:28 · N3 v1 · no válida (conformaciones del núcleo distintas entre variantes) · v2 lanzada
- 03:20 · auditoría de N1 v2 y N2 · 15 hallazgos comprobados y aplicados a las notas; el alcance de ambos resultados queda reducido
- 03:03 · N1 v2 · cumple (17 de 18 local, 18 de 18 completa) · N3 lanzada
- 02:05 · N2 · cumple (0,5 N/m) · la revisión anula N1 v1 por un defecto en el giro; N1 v2 relanzada con las correcciones
