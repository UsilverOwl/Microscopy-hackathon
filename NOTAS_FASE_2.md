# Notas de la fase 2 (paquetes 0 y 1 de la ruta de tres vías): EN CURSO

*2026-12-15, servidor-calculo. Ninguno de los dos paquetes está cerrado. No ha pasado todavía por `auditor-rigor` ni por `revisor-codigo-cientifico`.*

`data/raw/` verificado: `registrados 3272 | presentes 3272 | faltan 0 | nuevos 0 | alterados 0`. Pruebas: 13 pasan.

**Auditada el 2026-12-15 por `auditor-rigor`: no pasó.** Las correcciones están aplicadas abajo y marcadas. Comprobé cada hallazgo contra las tablas antes de aplicarlo.

## Paquete 0: infraestructura

### ORCA en paralelo: resuelto
Observado:
- Causa del fallo: `~/.openmpi/mca-params.conf` fija `mca_base_env_list = LD_LIBRARY_PATH=~/soft/openmpi/lib:~/soft/orca`, pero las bibliotecas de ese OpenMPI 4.1.8 están en `lib64`. `mpirun` impone ese valor a los procesos hijos y no encuentran `libmpi.so.40`.
- Solución sin tocar ese archivo: `scripts/orca_run.sh` define `OMPI_MCA_mca_base_env_list` con la ruta correcta (la variable de entorno tiene prioridad sobre el archivo).
- Comprobación: H2O HF/def2-SVP con 2 procesos da E = −75,961008949110 Eh, idéntica a la corrida en serie.
- El envoltorio pasa `--bind-to none` a `mpirun`. Motivo: por defecto fija los procesos a los primeros núcleos, y varios trabajos simultáneos caerían sobre los mismos.

### Escalado (`results/tables/p0_orca_escalado.csv`)
Molécula de prueba: pireno con –CH3, –NH2 y –COOH (34 átomos, 21 pesados). r²SCAN-3c, energía + gradiente.

| Procesos | Pared (s) | Núcleo·s | Eficiencia respecto a 2 |
|---|---|---|---|
| 2 | 93,7 | 187 | 1,00 |
| 4 | 51,8 | 207 | 0,90 |
| 8 | 30,1 | 241 | 0,78 |

Observado: medido con otro usuario corriendo GROMACS en unos 30 hilos. La carga la leí con `uptime` antes y después (27,8 y 34,2), pero el script no la registra: es una cifra no trazable. Una sola corrida por punto: sin barra de error. 16 procesos no se midió. No hay medida de varios trabajos simultáneos.
Interpretación: para muchas candidatas rinde más lanzar varios trabajos de 4 procesos que uno de 16. Propuesta: 4 procesos por trabajo y hasta 8 trabajos (32 hilos) con el servidor libre; menos si hay carga.

### Cadena ORCA → QTAIM y cubos (fenol, `sims/paquete0/cadena_fenol/`)
Observado:
- ORCA r²SCAN-3c con 4 procesos: E = −307,405567132 Eh, terminación normal. `orca_2aim` escribe `.wfn` y `.wfx`.
- Multiwfn no arrancaba por falta de `libXm.so.4` (Motif). Se instaló `openmotif` en un entorno conda aparte (`motif`); `scripts/multiwfn_run.sh` lo usa. No se tocó el entorno `afm` ni el sistema.
- QTAIM del fenol: 27 puntos críticos, 13 de enlace. Coincide con 13 átomos, 13 enlaces y 1 anillo (13 − 13 + 1 = 1, relación de Poincaré–Hopf). En los puntos críticos de enlace: ρ entre 0,280 y 0,354 u.a., elipticidad entre 0,008 y 0,242.
- Cubos de potencial electrostático y de densidad generados con Multiwfn (malla de 0,38 bohr; 29 s el potencial). Con un lector propio, la densidad integra 48,47 electrones de 50.
- `ppafm.io.loadCUBE` devuelve los valores multiplicados por 27,2114 respecto al archivo: es el factor hartree → eV. **No es un fallo de lectura** (lo escribí así por error y lo corrigió la auditoría; razón de sumas comprobada: 27,2115). Está pensado para cubos de potencial; aplicado a una densidad no tiene sentido físico.
- 🚫 Conducir `orca_plot` por la entrada estándar repitió el menú sin fin y escribió un log de 3,6 GB, que borré. No se generó ningún cubo por esa vía.

Interpretación: los 1,5 electrones que faltan en la integral son los picos de densidad de los núcleos, que una malla de 0,2 Å no resuelve, o densidad que cae fuera de la caja. No he comprobado ninguna de las dos.

### Lector de cubos propio (`src/afmstruct/cube.py`)
Observado: lee el cubo de densidad del fenol de Multiwfn e integra 48,47 electrones (prueba `tests/test_cube.py`); una gaussiana sintética de 3 electrones, escrita con exponentes de tres cifras, se recupera con error menor de 0,01. Devuelve los valores en unidades atómicas, sin conversión, y el eje 0 es x.

### Cadena de simulación (`sims/paquete0/ppafm_prueba/`)
Observado, con pireno sustituido (–CH3, –NH2, –COOH; 34 átomos), 4 hilos y el servidor con carga 28:
- xTB (GFN2, optimización): 0,5 s; converge.
- ppafm, Lennard-Jones sin carga, malla de barrido de 147 × 147 × 41 con el píxel experimental (0,137 Å): 33 s para campo de fuerzas, relajación y Δf.
- La geometría de fase gas no es plana: los átomos pesados se desvían del plano medio 0,30 Å (rms) y hasta 1,04 Å.
Interpretación: esa desviación viene del –COOH y el –CH3 vecinos, que se estorban. Sobre cobre la molécula se aplanaría en parte; la geometría de fase gas exagera lo que sobresale. Afecta a la decisión pendiente sobre cómo aproximar la adsorción.
No hecho: comparar con el experimento. Requiere la estructura del PSJ en SMILES (ver abajo).

### Datos de alcanfor (Zenodo 10562769, `sims/paquete0/alcanfor/`)
Observado: `afm_camphor.tar.gz` trae 5 arrays `.npy` (1, N, N, 10) con N entre 88 y 128: cinco pilas experimentales de 10 cortes, valores entre −5 y +9. No traen tamaño de píxel, alturas ni unidades.
Interpretación: sirven para la prueba V2 solo si esos metadatos se recuperan del artículo o del repositorio ASD-AFM. Sin ellos, la comparación sería con escala libre.

### Umbrales de validación
`configs/validacion.yaml`, en git desde el commit `2e6b830`, antes de cualquier resultado de validación.

### Pendiente del paquete 0
- Entregar el potencial a ppafm (como arrays o XSF) y comprobar signo y unidades con un caso de respuesta conocida.
- PyTorch en un entorno aparte (decisión de Peter).
- Metadatos de las pilas de alcanfor.
- Escalado de ORCA con 16 procesos y con el servidor libre.

## Paquete 1: pilas y mapa de alturas

Código: `src/afmstruct/preprocess.py`, `features.py`, `graph.py`, `plots.py`; `scripts/p1_construir_pilas.py`; `configs/pilas.yaml`. Salidas en `data/processed/` (ver su `README.md`) y `results/tables/p1_pilas_resumen.csv`, `p1_deriva_repetidos.csv`. Cuaderno: `notebooks/01_pilas_y_mapa_de_alturas.ipynb`.

**Esta sección sustituye a la primera versión.** Dos revisiones independientes (`auditor-rigor` sobre las notas, `revisor-codigo-cientifico` sobre el código) encontraron errores que comprobé contra tablas y datos antes de corregir. Lo que cambió va al final, en «Qué estaba mal».

### Pilas construidas (`p1_pilas_resumen.csv`)
| | M4 (nº 4) | M1 (nº 13) | M5 (nº 6) |
|---|---|---|---|
| Cortes | 11 | 19 | 17 |
| Z (Å) | 40,8–43,0 | 36,0–39,9 | 18,7–23,9 |
| Ventana (Å) | 29,3 × 19,0 | 27,8 × 29,5 | 31,0 × 29,0 |
| Ruido por píxel, entre líneas (Hz, mediana) | 0,25 | 0,24 | 0,20 |
| Ídem a lo largo de la línea (subestima) | 0,090 | 0,084 | 0,093 |

Observado:
- El ruido se mide entre píxeles vecinos de líneas contiguas. A lo largo de la línea los píxeles están correlacionados (el revisor midió autocorrelación de 0,75 a 0,97) y la cifra sale 2 a 3 veces menor.
- M4: entran barridos de ventana más corta y se recorta a la zona común (70 % del área de referencia). **El umbral `area_min_frac: 0.7` lo fijé con el dato delante.** #729 (41,0 Å) queda fuera porque con él la zona común baja del 70 %. #743 (44,0 Å, medido en 307 s frente a unos 1100 s) y #744 van al fondo.
- M5: se excluyen #760, #762 y #764. Entre #764 (18,5 Å) y #765 (18,7 Å) el nivel de Δf del sustrato salta de 0,72 a 2,70 Hz.
- El nivel del sustrato sube con Z en las tres pilas: M4 de 0,20 a 2,09 Hz, M1 de 0,12 a 2,65 Hz, M5 de 2,70 a 5,06 Hz.
- El corte más cercano de M5 (#765) tiene una franja horizontal en el borde superior de la ventana. No la he investigado.

Interpretación: el salto de M5 es compatible con un cambio de la punta o de la referencia de frecuencia a mitad de la serie. No lo he comprobado.

### Deriva (`p1_deriva_repetidos.csv`)
Observado, con pares de barridos a la misma consigna de altura:

| Par | Δt (h) | Desplazamiento lateral (Å) | Correlación tras superponer | Máx. de Δf en a → b (Hz) |
|---|---|---|---|---|
| M1 #607→#615, 36,3 Å | 1,6 | 0,28 | 0,82 | 14,5 → 22,7 |
| M1 #615→#634, 36,3 Å | 5,6 | 0,67 | 0,96 | 22,7 → 26,3 |
| M5 #764→#785, 18,5 Å | 10,8 | 3,10 | 0,98 | 17,1 → 22,3 |
| M5 #765→#788, 18,7 Å | 11,4 | 2,95 | 0,94 | 16,1 → 21,9 |
| M5 #767→#793, 19,2 Å | 11,8 | (5,94) | −0,69 | 8,0 → 16,8 |

- El último par no es fiable: tras superponer, las dos imágenes no se parecen. Su 5,94 Å es un falso máximo de la correlación y queda marcado `fiable = False`.
- Tasas con los pares fiables: M1 0,12–0,18 Å/h; M5 0,26–0,29 Å/h. Sin incertidumbre: no he estimado el error de la correlación de fase.
- M4 no tiene ningún par de ventanas completas a la misma altura.
- Duración de las pilas (inicio del primer barrido a inicio del último): M4 3,4 h, M1 5,9 h, M5 unos 6 h tras la exclusión.
- El registro corte a corte por correlación de fase acumula 0,40 Å (M4), 0,73 Å (M1) y 3,7 Å (M5).

Interpretación:
- Deriva lateral dentro de una pila: 0,7–1 Å en M1 y del orden de 2 Å en M5, extrapolando las tasas.
- **Hay también deriva vertical.** A la misma consigna, el máximo de Δf cambia entre un 15 y un 60 % al cabo de horas. El eje Z de cada pila está deformado en una cantidad que puede ser comparable al paso entre cortes. No la he cuantificado en ångström.
- El registro corte a corte da desplazamientos del mismo orden que la deriva medida, así que no puede descartarse; tampoco está validado, porque el contraste cambia con la altura.

### Mapa de alturas z*
Observado, solo sobre la máscara de la molécula (píxeles que se apartan del sustrato en al menos dos cortes):
- Píxeles de la molécula con mínimo dentro del intervalo medido: 90 % (M4), 80 % (M1), 62 % (M5).
- Incertidumbre estadística de z* (40 réplicas con el ruido entre líneas): mediana de 0,010 Å (M4), 0,016 Å (M1), 0,006 Å (M5). Es una cota inferior: las réplicas usan ruido blanco y el real está correlacionado a lo largo de la línea.
- Cambio de z* entre la pila sin registrar y la registrada: mediana 0,13 Å (M4), 0,11 Å (M1), 0,29 Å (M5); percentil 95 de 0,53, 0,48 y 0,71 Å.
- Sesgo del ajuste parabólico en una prueba sintética con curva tipo Morse: menor de 0,07 Å con paso de 0,2 Å (la prueba no guarda el valor exacto). Con una parábola exacta y pasos muy desiguales, el vértice sale exacto a 1e-9.

Interpretación: el error de z* lo dominan la deriva lateral y la vertical, no el ruido. **Hoy no puedo dar una incertidumbre defendible de z*.** La estadística sola es entre 10 y 50 veces menor que el efecto de la deriva.

### Qué estaba mal en la primera versión
- Ruido subestimado 2 a 3 veces (0,09 Hz en lugar de 0,20–0,25), por medirlo a lo largo de la línea de barrido. Arrastraba a la incertidumbre de z*.
- Deriva de M5 mal resumida: di «décimas de ångström a un ångström» cuando sus propios datos daban varios, y descarté el registro por «incompatible» sin que lo fuera.
- Un par de deriva de M5 (5,94 Å) era un falso máximo; no había control de calidad del pico.
- La selección de barridos dependía del orden y se quedaba con el repetido más reciente; ahora no depende del orden y prefiere el de la misma tanda.
- Las estadísticas de z* mezclaban sustrato y molécula.
- El inventario daba por completas ventanas de pocos píxeles y truncaba la hora de inicio a 100 s. `ventana_completa` pasa de 199 a 189 barridos.
- «`ppafm.io.loadCUBE` lee mal los cubos» era falso: aplica el factor hartree → eV.
- Conté menos etiquetas Z de las que hay en las figuras del PSJ (corregido en `NOTAS_FASE_1.md`).

### No corregido todavía (de la revisión de código)
- La consigna Z de la cabecera no siempre es la altura medida: en M5 #795 la cabecera dice 19,6 Å y la ventana está a 19,4 Å; hay barridos con dos alturas en un archivo (M11 #966, M3 #695, M0 #589, M10 #894). No afecta a las tres pilas actuales. `[TESTIMONIO del revisor; no lo he comprobado yo]`
- Cuatro barridos tienen tiempo de barrido negativo en el archivo (#784, #936, #946, #979); quedan marcados en `tiempo_incoherente`.
- El prefijo de archivo `Cu111-Ar5x-` sigue escrito en el código.
- Faltan pruebas de `drift_from_repeats`, `build_stack` y de la detección de ventana del inventario.

### Grafo del núcleo: no conseguido todavía
Código: `src/afmstruct/graph.py` (parámetros en `configs/pilas.yaml`, bloque `anillos`). Un anillo es un hueco del filtro laplaciano de gaussiana rodeado de cresta en al menos el 70 % del círculo de radio 1,4 Å y presente en 3 cortes o más.

Observado:
- En una prueba sintética (dos hexágonos fusionados con halo oscuro y ruido) recupera los 2 anillos a menos de 0,25 Å y su fusión.
- En los datos reales detecta 2 anillos en M4, 6 en M1 y 8 en M5, con pocas fusiones (0, 1 y 7). Las estructuras dibujadas en el PSJ tienen bastantes más anillos.
- El esqueleto de crestas del corte más cercano sale como un árbol sin hexágonos cerrados.
- Los cortes más cercanos están dominados por franjas brillantes anchas, no por un panal.

Interpretación: las estructuras que propone el PSJ para estas tres moléculas tienen unidades aromáticas unidas por enlaces sencillos (biarilos), que no pueden ser coplanares; las franjas serían los anillos inclinados. No lo he comprobado con simulación.
Interpretación: el criterio de aceptación de la fase («el grafo extraído coincide con el publicado») no se cumple. No he ajustado los parámetros hasta que saliera lo esperado: sería ajuste a ojo.

### Estructuras del PSJ en SMILES: propuestas, sin verificar
Código: `scripts/p1_estructuras_psj.py` → `configs/estructuras_psj.yaml`, `results/figures/estructuras_psj_comparacion.png` (recorte del artículo arriba, transcripción abajo).

Método: leí cada vértice y cada enlace en un recorte de la figura a 400 ppp. Los núcleos de las moléculas 4 y 6 se construyen desde la lista de enlaces, no desde un SMILES tecleado. `[*]` es un grupo R del artículo.

| Fig. 10 | Carpeta | SMILES con R | Fórmula con R = H |
|---|---|---|---|
| 4 | M4 | `*c1ccc2c(c1)c1ccc(C(=O)O)c3cc4c5c6c7c(cc(*)c6cc2c5c31)CCC7C4` | C29H18O2 |
| 6 | M5 | `C1=Cc2c(-c3ccccc3)c3cc(-c4ccc5c(c4)Cc4ccccc4-5)ccc3c3cccc(c23)C1` | C36H24 |
| 13 | M1 | `*Cc1cc2ccc(-c3cccc(-c4cc5c6c7c(cccc47)C=CC6C(C=O)C5*)c3)cc2c2ccc(*)cc12` | C37H26O |

Observado:
- Las tres salen con 8 anillos (7 de seis y 1 de cinco), todos los carbonos sp2 emparejados en dobles enlaces y valencias correctas (RDKit las sanea sin error).
- Molécula 4: un solo sistema condensado, con 4 carbonos sp3 en anillo (CH2 y CH del anillo saturado, CH2–CH2 del de cinco).
- Molécula 6: 7H-benzo[de]antraceno con fenilo y fluoren-2-ilo; dos enlaces sencillos entre unidades aromáticas.
- Molécula 13: fenantreno, m-fenileno y una unidad naftalénica con anillo de cinco; tres enlaces sencillos entre unidades.

Dudas concretas de la transcripción, para Peter:
- **6:** en la figura, el dibujo de la molécula 7 tapa parte del anillo bencénico inferior. No estoy seguro de en qué vértice de ese anillo va el fluorenilo, ni de cuál de los dos vértices superiores del anillo de arriba es el CH2.
- **4:** la posición de los cuatro carbonos sp3 y el patrón de dobles enlaces del núcleo.
- **13:** cuál de los dos CH del anillo de cinco lleva R y cuál el CHO, y la posición del m-fenileno en el fenantreno.

Interpretación: las moléculas 6 y 13 no pueden ser planas (unidades aromáticas unidas por enlaces sencillos, con impedimento entre hidrógenos vecinos). Cuadra con las franjas anchas de las imágenes y con que la extracción automática de anillos falle. No lo he comprobado con simulación.

### Comprobación contra los gráficos vectoriales del PDF (2026-12-16)
Peter vio diferencias entre mi dibujo y el del artículo (dobles enlaces en 4 y 6; orientación de un sustituyente y del carbonilo en 13) y pidió una verificación con herramienta.

Método (`scripts/p1_extraer_estructuras_pdf.py`, `configs/estructuras_pdf.yaml`): en el PDF las estructuras no son una imagen; cada enlace es un polígono relleno con sus coordenadas. Se leen con `mutool draw -F trace`, se reduce cada polígono a un segmento, los extremos que coinciden (a menos de 0,9 pt) son un átomo y dos segmentos paralelos separados entre 0,8 y 3,5 pt son un doble enlace. La conectividad y los dobles enlaces salen así del archivo, sin lectura a ojo. Lo único leído a ojo es qué letra es cada etiqueta (R, O, OH).

Observado:
- 854 segmentos de enlace en la figura completa (las 14 estructuras).
- Molécula 4: 33 vértices, 40 enlaces, 13 dobles. Molécula 6: 36, 43, 17. Molécula 13: 41, 48, 17.
- **El SMILES canónico del grafo extraído es idéntico al de mi transcripción manual en las tres moléculas** (`coincide_con_extraccion_vectorial_del_pdf: true` en `configs/estructuras_psj.yaml`).

Interpretación: las diferencias que se veían vienen de cómo RDKit redibuja la molécula, no de la molécula. RDKit elige su propia disposición en el plano (orientación de sustituyentes) y su propia estructura de Kekulé para los anillos aromáticos (los dobles enlaces aparecen en otra posición de las equivalentes por resonancia). La figura `results/figures/estructuras_psj_comparacion.png` se rehízo para comparar lo mismo con lo mismo: arriba el recorte del artículo, abajo el grafo extraído dibujado con las coordenadas y los dobles enlaces del propio PDF.
No comprobado: que el dibujo del artículo sea químicamente lo que los autores quisieron proponer; aquí solo se verifica que la transcripción reproduce el dibujo.

### Cotejo con las fórmulas de masas (`Formulas-CnHnNnOn-DBE-Acetone.txt`)
Observado:
- La tabla tiene 19 706 fórmulas (C, H, N, O, DBE); el 69 % con H impar. Solo 146 son hidrocarburos sin N ni O.
- Molécula 6, C36H24: no hay ninguna fórmula con C36 y sin heteroátomos.
- Molécula 4 con R = H, C29H18O2: hay fórmulas C29HxO2 con x = 17 y x = 19.
- Molécula 13 con R = H, C37H26O: hay fórmulas C37HxO con x = 25 y x = 27.

Interpretación: el H impar indica que la tabla lista iones, de modo que x = n ± 1 corresponde a la molécula protonada o desprotonada. No lo he confirmado en el `ReadMe.md` ni en el artículo. Si es así, las moléculas 4 y 13 con R = H son compatibles con la tabla, lo que no dice nada sobre los R reales. La ausencia de C36H24 es esperable: un hidrocarburo sin grupos polares apenas se ioniza por electrospray. **La tabla de masas no sirve de información previa para la molécula de control.**

## Primera comparación simulación–experimento: molécula 4 (exploratoria, 2026-12-16)

Código: `src/afmstruct/simulate.py`, `src/afmstruct/score.py`, `scripts/p2_primera_comparacion.py`, `configs/simulacion.yaml`. Tabla: `results/tables/p2_primera_comparacion.csv`. Figura: `results/figures/p2_primera_comparacion_M4.png`. Trabajo en `sims/paquete2/primera_comparacion/`.

**No es una validación ni ordena candidatas.** No hay error de modelo ni calibración; los umbrales de `configs/validacion.yaml` no se han aplicado.

Método:
- Estructura del PSJ para la molécula 4 con los dos R = H (C29H18O2) → confórmero RDKit (semilla 42) → xTB GFN2 en fase gas (E = −79,518123 Eh, convergida) → plano medio de átomos pesados en z = 0.
- ppafm, Lennard-Jones, punta sin carga, rigidez lateral 0,25 N/m, píxel experimental. Dos caras hacia la punta y tres amplitudes (0,5; 1,25; 2,0 Å).
- Registro sobre los 11 cortes de M4: rotación (paso 10°, afinado a 2°), espejo, desplazamiento lateral común y desfase en z, eligiendo el máximo de la ZNCC media. La ZNCC compara forma en cada corte, sin escala ni nivel: no usa los valores en Hz.
- Mismo procedimiento con una molécula distinta como referencia: pireno con –CH3, –NH2 y –COOH (C18H13NO2).
- El registro recupera en una prueba sintética una rotación, espejo, recorte y desfase conocidos (`tests/test_score.py`).

Observado:
| | Molécula 4, R = H | Control (pireno sustituido) |
|---|---|---|
| ZNCC media, mejor combinación | 0,830 (cara «arriba», A = 1,25 Å) | 0,790 (cara «abajo», A = 2,0 Å) |
| Intervalo entre las 6 combinaciones cara × amplitud | 0,783–0,830 | 0,734–0,790 |
| ZNCC por corte, mínimo–máximo | 0,66–0,91 | 0,48–0,92 |
| Altura de la sonda en el corte más cercano | 3,1 Å | 3,2 Å |
| Desviación de los átomos pesados respecto al plano (rms / máx.) | 0,15 / 0,41 Å | 0,30 / 1,04 Å |

- Diferencia de ZNCC por corte (molécula 4 − control), del corte más cercano al más lejano: +0,02; +0,02; +0,02; +0,05; +0,17; +0,18; +0,02; −0,01; −0,02; −0,01; −0,01. Media +0,040; 7 de 11 cortes a favor de la molécula 4.
- La diferencia se concentra en dos cortes intermedios (Z = 41,5 y 41,7 Å; corregido tras la auditoría, antes decía 41,7–42,0). En los cuatro más lejanos el control puntúa igual o mejor.
- En los cortes lejanos, la simulación de la molécula 4 muestra un punto brillante aislado en un extremo; el experimento muestra puntos brillantes aislados a esas alturas (figura).
- En los cortes más cercanos, la simulación da discos brillantes sobre los anillos; el experimento da crestas a lo largo de los enlaces.
- La simulación registrada tiene un artefacto triangular en el borde inferior en los cortes cercanos.

Interpretación:
- **La métrica, tal como está, casi no discrimina**: una molécula distinta y más pequeña obtiene 0,79 frente a 0,83. La ZNCC sobre la ventana completa la domina la silueta (mancha oscura o clara sobre fondo liso), que comparten casi todas las moléculas de ese tamaño. No tengo incertidumbre para la diferencia de 0,04: no hay repeticiones, y los 11 cortes no son independientes.
- El punto brillante aislado de la simulación podría corresponder a los CH2 del anillo saturado, que sobresalen del plano. No lo he comprobado identificando qué átomo hay debajo.
- El contraste de discos a corta distancia indica que la simulación está en un régimen distinto del experimental en esos cortes (sonda demasiado cerca, o parámetros de punta inadecuados). El registro elige la altura que maximiza la media, no la que reproduce el régimen.
- El artefacto triangular viene probablemente del relleno de bordes al girar la imagen simulada. Sin comprobar.

Qué cambiaría antes de usar esto para decidir nada:
1. Métrica restringida al interior de la molécula, o sobre imágenes filtradas (laplaciano de gaussiana), para quitar el peso de la silueta.
2. Varias moléculas de control, de tamaño parecido, para tener una distribución de referencia y no un solo número.
3. Fijar la correspondencia de alturas con el paso experimental en vez de dejar que la absorba la media.
4. Barrer la rigidez lateral y la carga de la punta, igual para todos.

## N1: señuelos y métrica local sobre M4 — RESULTADO ANULADO (2026-12-16; ver «N1, corrección» más abajo)

**Lo que sigue en esta sección no es válido.** La revisión de código mostró que la restricción de giro por silueta dejaba fuera la orientación óptima de la molécula 4 y la penalizaba de forma selectiva. Se conserva como registro de lo que se hizo.

Código: `scripts/p2_senuelos.py`, `src/afmstruct/score.py` (`log_stack`, `silhouette_angles`, máscara en `register`), `configs/simulacion.yaml` (bloques `metrica_local` y `senuelos`). Tablas: `results/tables/p2_senuelos.csv` (114 ajustes) y `p2_senuelos_resumen.csv`. Lista de señuelos, parámetros y criterio en git (`4410b75`, `784b818`) antes de puntuar.

Criterio fijado: la métrica local es útil si la molécula 4 supera al menos a 15 de los 18 señuelos, incluido el isómero `s15`.

Observado:
| Métrica | Molécula 4 (R = H) | Señuelos: mediana | Señuelos: máximo | Señuelos por debajo | Puesto de 19 |
|---|---|---|---|---|---|
| ZNCC de ventana completa | 0,745 | 0,747 | 0,811 | 9 de 18 | 10 |
| ZNCC local (filtro + máscara) | 0,286 | 0,291 | 0,385 | 7 de 18 | 12 |

- Con la métrica local el primero es el pireno de control (0,385); la molécula 4 sin el –COOH puntúa 0,293, por encima de la molécula 4 completa.
- El isómero `s15` sí queda por debajo (último, 0,199).
- La ZNCC local es baja para todos: entre 0,20 y 0,39.
- La ZNCC de ventana completa de la molécula 4 baja de 0,830 (primera comparación, giro libre) a 0,745 aquí, con el giro fijado por la silueta y el desfase en z explorado cada 0,2 Å.

Interpretación:
- **No cumple: 7 de 18, no 15.** Con este simulador (Lennard-Jones, punta sin carga, geometría de fase gas) y esta métrica, la estructura que propone el artículo no se distingue de policíclicos elegidos sin relación con ella.
- Que la ZNCC local sea baja para todos indica que el contraste interno simulado apenas se parece al medido, sea cual sea la molécula. Apunta al simulador o a sus parámetros antes que a la métrica, pero no lo demuestra.
- Tres causas posibles que este resultado no separa: (a) parámetros de punta o régimen de altura inadecuados (la primera comparación ya mostraba discos donde el experimento da crestas); (b) la deriva lateral y vertical de la pila, que este ajuste no corrige; (c) que la estructura propuesta en el artículo no sea la correcta. La tarea N2 ataca (a).
- La caída de 0,830 a 0,745 dice que parte del acuerdo de la primera comparación venía de la libertad de giro, no de la molécula.

No decidido aquí (va a «Ajustes propuestos» de la cola): restringir la máscara al interior sin el halo; permitir un desplazamiento lateral por corte acotado por la deriva medida.

## N1, corrección tras la revisión de código (02:05)

Observado (informe del `revisor-codigo-cientifico`; las cifras son suyas, sobre las mismas simulaciones):
- Con giro libre (0–350°, paso 10°) la molécula 4 da ZNCC completa 0,827 y local 0,377–0,383, frente a 0,745 y 0,286 con el giro restringido por silueta. La orientación óptima (unos 260–270°) quedaba fuera de los dos haces permitidos (130° ± 12 y 310° ± 12).
- Los tres señuelos que recalculó apenas cambian (por ejemplo `s09`: 0,811 → 0,812; `control_pireno` local: 0,385 → 0,381).
- Causa: la máscara de la simulación, que no tiene ruido, se hinchaba hasta el 74 % de la caja, y la experimental está truncada por el borde de la ventana; el solape de siluetas no discriminaba.
- Otros hallazgos confirmados por él ejecutando: con amplitud 2,0 Å la pila simulada quedaba corta y el ajuste se pegaba al borde del intervalo de alturas; el eje z simulado usaba un paso de 0,097–0,099 Å en vez de 0,1 Å.
- Comprobado y correcto: convención de giro y espejo, recorte por correlación, aplicación de la máscara, igualdad del filtro en experimento y simulación, y que la cara «abajo» es una rotación propia.

Interpretación: el «no cumple» de N1 no está establecido. El puesto real de la molécula 4 entre los señuelos queda sin determinar hasta repetir todo con el mismo espacio de búsqueda corregido. No lo he comprobado yo de forma independiente; la repetición (v2) es la comprobación.

Cambios aplicados (v2, lanzada a las 02:05, log `sims/paquete2/senuelos_v2.log`, salida `sims/paquete2/senuelos_v2/`):
- Giro libre grueso y afinado, igual para todos; se retira la restricción por silueta.
- Barrido en altura ampliado a 5,5–12,5 Å; eje z con el paso real; ejes de la salida de ppafm fijados sin heurística.
- Rigidez lateral 0,5 N/m, por el resultado de N2.
- Estadística de la máscara corregida (los cuatro bordes de la imagen suavizada).
- Lista de señuelos, métricas y criterio: los mismos que en v1.

Advertencia de método: v2 cambia el espacio de búsqueda después de haber visto un resultado. Los cambios responden a defectos demostrados por una revisión independiente, y el criterio de aceptación no se toca; aun así, es una segunda oportunidad y así debe leerse.

No corregido: el desplazamiento lateral se elige maximizando la covarianza sin normalizar y no la métrica reportada; un único desplazamiento para toda la pila; cachés sin invalidación; faltan pruebas de `log_stack`, de la máscara y de `simulate.py`.

## N1 v2: señuelos con las correcciones — CUMPLE (03:03)

Tablas: `results/tables/p2_senuelos_v2.csv` (114 ajustes) y `p2_senuelos_v2_resumen.csv`. Mismos señuelos y criterio que en v1; la métrica cambia en detalles que se listan abajo. Cambios respecto a v1: giro libre igual para todos, alturas simuladas hasta 12,5 Å, rigidez lateral 0,5 N/m (por N2).

Criterio fijado: la molécula 4 supera al menos a 15 de los 18 señuelos con la métrica local, incluido el isómero `s15`.

Observado:
| Métrica | Molécula 4 (R = H) | Señuelos: mediana | Señuelos: máximo | Señuelos por debajo | Puesto de 19 |
|---|---|---|---|---|---|
| ZNCC de ventana completa | 0,832 | 0,766 | 0,827 | 18 de 18 | 1 |
| ZNCC local (filtro + máscara) | 0,412 | 0,331 | 0,424 | 17 de 18 | 2 |

- El único señuelo por encima con la métrica local es `mol4_sin_COOH` (0,424): el mismo esqueleto de la molécula 4 sin el grupo carboxilo. Con la de ventana completa queda segundo (0,827).
- Entre los señuelos sin relación con la molécula 4, el máximo local es 0,388 (`s08`) y el de ventana completa 0,804 (`s09`).
- El isómero `s15` (misma fórmula, C29H18O2) queda en 0,298 (puesto 17).
- El pireno de control, que en v1 era el primero, queda en 0,359 (puesto 7).

Interpretación:
*(Reescrita a las 03:20 tras la auditoría; la primera redacción afirmaba más de lo que los datos permiten.)*
- **El criterio se cumple formalmente: 17 de 18, con `s15` por debajo.** Lo que eso establece es limitado: el criterio mide si la métrica coloca arriba la estructura del artículo **suponiendo que esa estructura es la correcta**. No es evidencia a favor de la estructura; usarlo así sería circular.
- **El margen frente al mejor señuelo sin relación (`s08`) no se distingue de cero.** Diferencia de ZNCC local por corte entre la molécula 4 y `s08`: media +0,024, desviación estándar 0,19 en 11 cortes que no son independientes, así que el error estándar es de al menos 0,06, más del doble del margen. 7 de 11 cortes a favor.
- **El orden depende de la amplitud, que no conocemos.** Con A = 0,5 Å la molécula 4 queda tercera con la métrica local (16 de 18 por debajo) y **séptima con la de ventana completa (12 de 18)**. Con la media de las seis combinaciones cara × amplitud: 0,384 frente a 0,382 de `s08`. El puesto se obtuvo tomando el máximo sobre esas seis combinaciones, cuyo intervalo para la molécula 4 (0,343–0,412) es casi tres veces el margen.
- Con la métrica de ventana completa, los 19 candidatos tienen su máximo en A = 2,0 Å, la mayor de la malla: el óptimo de amplitud está en el borde de lo explorado.
- Hay un patrón sistemático: la molécula 4 gana en los 6–7 cortes más cercanos y pierde en los 4 más lejanos frente a los señuelos comparados.
- **–COOH:** frente a su esqueleto sin el grupo, la diferencia es −0,012 con dispersión por corte de 0,21: indistinguible, en los dos sentidos y con las dos métricas. Alternativas que este resultado no separa: que el grupo no esté; que esté en otra posición; que adsorbido tenga otra conformación que en fase gas; que esté como carboxilato sobre el cobre; o que el método no lo vea.
- **Alternativas no descartadas (regla 7):** `mol4_sin_COOH` y `s08` (C23H12O2) quedan dentro del margen. Las distinguiría una medida de la amplitud real, una pila con menos deriva, o una métrica local por regiones.
- **Atribución de la mejora:** entre v1 y v2 cambiaron a la vez el giro y la rigidez lateral. Según el revisor, el giro libre con 0,25 N/m ya daba 0,827 y 0,38; casi toda la mejora viene del giro. El efecto de la rigidez sobre esta comparación no está medido (no hay v2 con 0,25 N/m).
- **Método:** el cambio de rigidez no era un defecto señalado por la revisión; lo introduje por el resultado de N2, cuyo criterio la destinaba a las tareas N3–N6, no a repetir N1. Otros cambios no declarados antes: la máscara experimental de la métrica local pasó de 14 280 a 14 826 px; el desfase en z se afina a 0,1 Å (antes 0,2); la resolución angular es de 10° con afinado a 2° (antes 3° dentro de dos haces). Son iguales para todos los candidatos, pero la v2 no usa «la misma métrica» que la v1.
- Falta la figura que pedía la tarea.

## N2: cordura del simulador — CUMPLE (02:03)

Código: `scripts/p2_cordura_simulador.py`, `simulate.run_ppafm_grid`, bloque `cordura` de `configs/simulacion.yaml`. Tabla: `results/tables/p2_cordura_simulador.csv`.

Método: coroneno (7 anillos) y perileno (5), geometría xTB, ppafm con cargas puntuales de xTB cuando la punta lleva carga. Para cada rigidez lateral, carga de punta y amplitud se desliza una ventana de 1,4 Å en altura y se aplica el detector de anillos (`graph.ring_centres`, parámetros de `configs/pilas.yaml`, sin cambios). Una ventana es perfecta si recupera todos los anillos a menos de 0,5 Å y sin falsos.

Criterio fijado: existe al menos una combinación en la que se recuperan todos los anillos de las dos moléculas sin falsos.

Observado (número de ventanas de altura perfectas a la vez para las dos moléculas; entre paréntesis, intervalo del **borde inferior** de esas ventanas, cada una de 1,4 Å de alto):
| Rigidez lateral | Carga de punta | A = 0,5 Å | A = 1,25 Å | A = 2,0 Å |
|---|---|---|---|---|
| 0,25 N/m | 0 | 2 (3,51–3,61 Å) | 0 | 0 |
| 0,25 N/m | −0,05 e | 3 (3,41–3,61) | 0 | 0 |
| 0,25 N/m | −0,10 e | 2 (3,41–3,51) | 1 (3,80) | 0 |
| 0,5 N/m | 0 | 6 (3,02–3,51) | 6 (3,31–3,80) | 5 (3,66–4,05) |
| 0,5 N/m | −0,05 e | 6 (3,02–3,51) | 5 (3,31–3,70) | 4 (3,66–3,95) |
| 0,5 N/m | −0,10 e | 6 (3,02–3,51) | 5 (3,31–3,70) | 4 (3,66–3,95) |

- Con 0,25 N/m y amplitud de 2,0 Å no se recupera ningún anillo en ninguna de las dos moléculas.
- Con 0,5 N/m se recuperan todos con las tres amplitudes, en un intervalo de altura de sonda de unos 0,4–0,5 Å.
- La carga de la punta, entre 0 y −0,10 e, casi no cambia el resultado en estas dos moléculas apolares.

Interpretación:
*(Corregida a las 03:20 tras la auditoría.)*
- **Cumple.** Existen combinaciones en las que el detector de anillos recupera todos los anillos de las dos moléculas en la imagen simulada. «Reconocibles» significa aquí reconocibles para ese detector, que en los datos reales no funcionó.
- **Las alturas de la tabla son el borde inferior de ventanas de 1,4 Å**, no la franja útil: los cortes usados llegan hasta unos 4,9 Å. Escribí antes «ventana estrecha de 0,4–0,5 Å» y era una lectura equivocada; lo que mide es cuánto se puede desplazar el inicio de la ventana.
- **La columna de A = 2,0 Å está censurada.** N2 corrió con la pila simulada hasta 10,5 Å. Con 0,5 N/m y A = 2,0 Å la última ventana perfecta es la última disponible, así que «5» es una cota inferior. Con 0,25 N/m y A = 2,0 Å solo hay 17 ventanas y la zona buena, que sube con la amplitud, caería fuera: el «ningún anillo» de ese caso puede ser un artefacto. La preferencia por 0,5 N/m se sostiene con A = 0,5 y 1,25 Å (6 frente a 2–3, y 6 frente a 0–1); con A = 2,0 Å no está establecida.
- 0,5 N/m es el mayor de los dos valores probados; no se probó ninguno más alto.
- Las alturas de esta tabla usan el eje z con el paso antiguo (0,097–0,099 Å en lugar de 0,1): están subestimadas hasta 0,05 Å.
- La carga de la punta no cambia el recuento conjunto con A = 0,5 Å, pero sí con las otras amplitudes (6 → 5 y 5 → 4), y en el coroneno solo las ventanas perfectas suben con la carga (11/10/6 → 16/12/13).
- Hipótesis sin comprobar: que la rigidez de 0,25 N/m explique los discos brillantes de la primera comparación. La v2 de los señuelos no lo comprueba.
- Parámetros de trabajo para lo que sigue: rigidez lateral 0,5 N/m y punta sin carga (la carga no distingue en esta prueba y sin ella no hace falta electrostática). La carga se deja para la prueba de sensibilidad (N9), donde sí debería importar con grupos polares.
- Límite: coroneno y perileno son hidrocarburos planos sin heteroátomos. Esta prueba no dice nada sobre grupos fuera del plano ni polares, y el detector de anillos no es el experimento. No se ha comparado con imágenes medidas de estas moléculas.

## N3 v1: variantes por sitio — NO VÁLIDA como comparación (03:25)

Observado (`results/tables/v1/p2_variantes_geometria.csv`, `v1/p2_variantes_pares.csv`):
- Las 10 variantes convergen en xTB y se simulan por las dos caras (20 de 20).
- Tras superponer cada variante sobre el esqueleto de la de R = H, la desviación del esqueleto es de 0,01 Å (NH2), 0,30 Å (CH3, COOH, OCH3) o 0,56–0,57 Å (C2H5, OH, SH, CHO, CN).

Interpretación: cada variante partió de un confórmero generado de forma independiente y cayó en una de tres conformaciones del núcleo (plegamiento de los anillos saturados u orientación del –COOH). La diferencia entre imágenes mezcla el cambio de sustituyente con el cambio de conformación del núcleo, así que la tabla de pares de la v1 no mide lo que debía. No he identificado qué parte de la molécula difiere entre las tres familias.

Corrección (v2, lanzada 03:28, log `sims/paquete2/variantes_v2.log`): cada variante se construye sobre las coordenadas optimizadas de la de R = H (`simulate.embed_on_core`) y luego se optimiza. Además, la ventana de alturas del recorte pasa de [3,0; 4,0] a [3,0; 5,0] Å, por la corrección de la auditoría a N2.

Consecuencia para más adelante: la molécula 4 tiene varios confórmeros del núcleo a poca distancia. Cuál está adsorbido es una hipótesis más que habría que tratar (regla 7), y ninguna comparación anterior lo ha hecho.

## N3 v2: variantes por sitio — CUMPLE, con una limitación (03:44)

Tablas: `results/tables/p2_variantes_v2_geometria.csv`, `p2_variantes_v2_pares.csv`. Simulaciones en `sims/paquete2/variantes_v2/`.

Criterio fijado: las 10 variantes convergen en xTB y se simulan; se reporta por pares la diferencia entre imágenes en el recorte del sitio, en unidades del ruido.

Observado:
- Las 10 convergen y se simulan por las dos caras (20 de 20). Recorte de 67 × 67 px (9,2 Å de lado) y 20–21 cortes entre 3,0 y 5,0 Å de altura de sonda.
- Desviación del esqueleto respecto a la variante R = H tras optimizar: 0,01 Å (C2H5, OH, COOH, OCH3, CN), 0,05 Å (SH) y **0,23 Å (CH3, NH2, CHO)**.
- Diferencia RMS entre imágenes en el recorte, en el corte donde es máxima, tomando la peor de las dos caras (45 pares):

| Amplitud | Mínimo entre pares | Mediana | Pares por debajo de 0,5 Hz | Par más parecido |
|---|---|---|---|---|
| 0,5 Å | 1,29 Hz | 2,85 Hz | 0 | CH3–CHO |
| 1,25 Å | 0,85 Hz | 1,92 Hz | 0 | CH3–CHO |
| 2,0 Å | 0,45 Hz | 1,22 Hz | 1 | CH3–CHO |

- Ruido medido por píxel: 0,25 Hz. Sumando todos los píxeles y cortes del recorte, la relación entre la diferencia y el ruido es de 380 como mínimo (par más parecido, amplitud 2,0 Å).
- En la cara «abajo», el etilo sobresale 1,30 Å sobre el plano medio; los demás sustituyentes quedan a menos de 0,2 Å.

Interpretación:
- **Cumple.** Y dice algo útil para diseñar lo que sigue: en condiciones ideales (registro, altura, amplitud y conformación conocidos) el ruido no impide distinguir ningún par; la señal lo supera por más de dos órdenes de magnitud. **El límite no será el ruido, sino los errores sistemáticos**: deriva, amplitud y altura desconocidas, conformación y error del simulador.
- Consecuencia para N4: una prueba sintética que solo añada ruido se pasaría sin mérito. La prueba debe sortear altura, amplitud, desplazamiento y deriva, y la que de verdad informa es la de desajuste de simulador (V1).
- La señal baja al subir la amplitud (de 1,29 a 0,45 Hz en el par más parecido): la amplitud promedia el contraste en altura.
- **Limitación:** quedan dos familias de conformación del núcleo. CH3, NH2 y CHO difieren 0,23 Å del resto pese a partir del mismo esqueleto. Las diferencias entre un grupo de una familia y uno de la otra siguen mezclando sustituyente y conformación; los tres pares más parecidos (CH3–CHO, CH3–NH2, NH2–CHO) están dentro de una misma familia. No he identificado qué átomos se mueven.
- Son cifras de simulación con un solo confórmero por grupo y punta sin carga: una cota superior de lo distinguible, no una predicción.

## N4: recuperación sintética por sitio — pasa lo fijado de antemano; NO pasa la prueba de conformación (04:15)

Código: `scripts/p3_recuperacion_sintetica.py`, `scripts/p3_sims_desajuste.py`, bloque `recuperacion` de `configs/simulacion.yaml`. Tablas: `results/tables/p3_recuperacion_casos.csv` (1600 casos), `p3_recuperacion_resumen.csv`, `p3_recuperacion_confusion.csv`. Umbrales: `configs/validacion.yaml`, sin cambios.

Método: 200 casos de calibración y 200 de evaluación por condición (20 por grupo R, semillas distintas). Caso = recorte del sitio de la simulación del grupo verdadero, con cara y amplitud sorteadas, altura de sonda continua entre 3,0 y 3,8 Å, desplazamiento común de ±3 px, deriva entre cortes (paseo aleatorio de 0,7 px por corte) y ruido de 0,25 Hz correlacionado a lo largo de la línea. El método maximiza la ZNCC media por corte sobre cara, amplitud, altura (paso 0,1 Å) y desplazamiento común (±4 px); no corrige la deriva por corte. Probabilidades por temperatura ajustada en calibración.

Cuatro condiciones según con qué se genera el «experimento»:
- V0: la misma simulación que usa el método.
- V1 punta cargada: −0,1 e con cargas de xTB (el método usa 0).
- V1 punta blanda: 0,25 N/m (el método usa 0,5).
- V1 otra conformación: misma punta, pero geometrías generadas de forma independiente (las variantes v1), con otra conformación del núcleo en 9 de 10 grupos. **Añadida a las 04:10, después de ver que V0 salía perfecta.**

Observado (conjunto de evaluación, temperatura recalibrada en cada condición; entre corchetes, intervalo del 95 % por bootstrap):
| Condición | Top-1 | Top-3 | Grupos gruesos | Átomo unido (C, N, O, S) | H frente al resto | Brier | ECE |
|---|---|---|---|---|---|---|---|
| V0 misma simulación | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 0,000 | 0,000 |
| V1 punta cargada | 0,815 [0,76–0,865] | 1,00 | 0,865 | 0,865 [0,815–0,91] | 0,99 | 0,224 | 0,057 |
| V1 punta blanda | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 0,000 | 0,000 |
| V1 otra conformación | 0,305 [0,24–0,37] | 0,51 | 0,625 | 0,37 [0,305–0,44] | 1,00 | 0,822 | 0,141 |

- Frente a los umbrales: V0 pasa los cinco. V1 punta cargada y punta blanda pasan (caída en grupos gruesos 0,135 y 0,000; umbral 0,20). **V1 otra conformación no pasa: caída de 0,375.**
- Con la temperatura de V0 aplicada a las otras condiciones, la calibración se rompe: ECE 0,18 (punta cargada) y 0,69 (otra conformación).
- Margen entre la primera y la segunda puntuación en V0: mediana 0,013 de ZNCC, mínimo 0,003, con la mejor puntuación en torno a 0,94.
- Punta cargada: los 20 casos de CHO se asignan a NH2; COOH acierta 10 de 20; CN, 13 de 20.
- Otra conformación: H acierta 20 de 20 y OH 20 de 20; NH2 se asigna siempre a OH; CH3, C2H5, SH, CHO, COOH, OCH3 y CN se reparten sobre todo entre NH2 y CH3.

Interpretación:
- **El 100 % de V0 no mide capacidad de distinguir sustituyentes.** El caso y la plantilla salen de la misma simulación, así que el método reconoce la conformación concreta del núcleo de cada variante. Lo delata la última condición: al cambiar la conformación, las asignaciones se van a los grupos cuya plantilla comparte conformación con la verdad (NH2, CH3), no a los químicamente parecidos.
- **Lo único robusto en las cuatro condiciones es «hay sustituyente o no lo hay»** (H frente al resto: 0,99–1,00).
- **El tipo de átomo unido no se recupera cuando la conformación no se conoce**: 0,37, con un azar de referencia de alrededor de 0,3 para esta agrupación desigual (5 de 10 grupos son de carbono). No es mejor que asignar siempre «carbono».
- Los márgenes de 0,01 en ZNCC son mucho menores que el desacuerdo entre simulación y experimento real (ZNCC local de 0,4 en N1). Que la prueba sintética pase no se traslada a los datos reales: ahí el error del modelo es dos órdenes de magnitud mayor que la diferencia entre grupos.
- La temperatura ajustada en sintético (0,000–0,08) daría probabilidades casi de certeza sobre datos reales. **No se debe usar para reportar probabilidades de la molécula real.**
- La condición de conformación se añadió con el resultado de V0 delante. Es una prueba más dura que las fijadas; su resultado negativo no se debe a haber buscado un fallo a medida, pero tampoco estaba fijada de antemano.

Consecuencia para N5: la regla de la cola la permite (H frente al resto pasa). Lo defendible sobre la molécula real es, como mucho, si el sitio lleva sustituyente; la identidad del grupo queda fuera del alcance del método actual. Para recuperarla habría que tratar la conformación como parámetro a marginalizar (varios confórmeros por grupo) y repetir esta prueba.

## Corrección de N3 y N4 tras la revisión de código: las «conformaciones» eran enantiómeros (04:40)

Observado (hallazgo del `revisor-codigo-cientifico`, comprobado por mí con `simulate.core_handedness`, que mide el signo del volumen orientado en el CH sp3 del esqueleto):
- El SMILES del artículo para la molécula 4 no fija la configuración del carbono sp3 con hidrógeno que une el anillo saturado de seis y el de cinco. Cada variante quedaba en un enantiómero al azar.
- En las variantes v2 (plantillas del método): H, C2H5, OH, SH, COOH, OCH3 y CN tienen una mano; **CH3, NH2 y CHO, la contraria**. Son exactamente las tres con desviación del esqueleto de 0,23 Å.
- En las variantes v1 (usadas como «otra conformación» en N4): solo H, NH2 y OH tienen la mano de la referencia; las otras siete, la contraria.
- Según el revisor: en la matriz de confusión de esa condición, 119 de 140 casos de una mano van a una plantilla de esa misma mano, y 40 de 40 de la otra van a la suya.

Interpretación (sustituye a la de las secciones N3 v2 y N4):
- **Lo que llamé «familias de conformación del núcleo» es quiralidad.** La condición «otra conformación» de N4 medía sobre todo «plantilla con el enantiómero equivocado», no conformación. Su resultado (top-1 0,305) no vale como medida de robustez a la conformación.
- La tabla de pares de N3 v2 está contaminada: los pares que cruzan manos están inflados y los de la misma mano no. No debe usarse.
- Sigue en pie, por construcción y no por evidencia nueva: el 100 % de V0 es tautológico (el caso sale del mismo archivo que la plantilla).

Otros hallazgos de la revisión, aplicados al código (`scripts/p3_recuperacion_sintetica.py`):
- La temperatura de V0 caía en la cota inferior de la búsqueda (exp(−9)): Brier y ECE de 0 no eran calibración. Ahora se marca `temperatura_en_la_cota`, y se elimina la fila «temperatura de V0».
- Los intervalos por bootstrap trataban 200 casos como independientes; casi todas las celdas grupo × cara × amplitud son todo o nada. Ahora el bootstrap es por grupo (10 unidades), y sale mucho más ancho.
- «H frente al resto = 1,00» lo alcanza decir siempre «no es H» (0,90). Ahora se reportan por separado la sensibilidad y la especificidad para H, y la exactitud de la clase mayoritaria de cada agrupación (grupos gruesos 0,50; átomo unido 0,50; H frente al resto 0,90).
- Comprobado y correcto según el revisor: posición del recorte en las dos caras, ejes, carga de archivos por condición, rotación de Kabsch, desviación del ruido tras el filtrado, signo y rango de la deriva.

Versión 3 (cadena lanzada a las 04:42, `sims/paquete2/cadena_v3.sh`, registro `sims/paquete2/cadena_v3.log`):
1. Variantes con el mismo enantiómero que la de R = H (`simulate.embed_same_enantiomer`) → `sims/paquete2/variantes_v3/`.
2. Confórmeros independientes (semilla 43) del mismo enantiómero → `variantes_v3_indep/`. Esta es ahora la condición «otra conformación».
3. Simulaciones con punta cargada y punta blanda.
4. Prueba de recuperación → tablas `p3_recuperacion_v3_*.csv`.

No resuelto: qué enantiómero está en la superficie no se sabe. En el ajuste de la molécula entera lo cubre el espejo; en las plantillas por sitio habrá que incluir las dos manos.

## N3 v3 y N4 v3: mismo enantiómero — resultado vigente (05:00)

Tablas: `results/tables/p2_variantes_v3_geometria.csv`, `p2_variantes_v3_geometria_indep.csv`, `p2_variantes_v3_pares.csv`, `p3_recuperacion_v3_casos.csv`, `p3_recuperacion_v3_resumen.csv`, `p3_recuperacion_v3_confusion.csv`. Simulaciones: `sims/paquete2/variantes_v3/` y `variantes_v3_indep/`. Sustituye a las versiones v1 y v2 de ambas tareas.

### N3 v3: variantes y señal disponible — CUMPLE
Observado:
- Las 10 variantes tienen la misma mano en el estereocentro del esqueleto y difieren de la de R = H en 0,045 Å como máximo.
- Diferencia RMS entre imágenes en el recorte del sitio (corte donde es máxima, peor de las dos caras, 45 pares; ruido 0,25 Hz):

| Amplitud | Mínimo | Mediana | Pares más parecidos |
|---|---|---|---|
| 0,5 Å | 0,51 Hz | 2,25 Hz | CH3–C2H5, NH2–OH, NH2–CN |
| 1,25 Å | 0,58 Hz | 1,39 Hz | NH2–OH, CH3–C2H5, CH3–CHO |
| 2,0 Å | 0,43 Hz | 0,79 Hz | CH3–CHO, CH3–C2H5, NH2–OH |

Interpretación: con la quiralidad controlada, los pares más difíciles son los químicamente esperables (metilo–etilo, amino–hidroxilo). La señal mínima sigue siendo del orden del doble del ruido por píxel, y baja con la amplitud. Son simulaciones con un confórmero por grupo y punta sin carga: cota superior.

### N4 v3: recuperación sintética
Condición «otra conformación», ahora bien definida: confórmeros generados con otra semilla, mismo enantiómero.

Observado sobre esos confórmeros independientes:
- H, CH3, C2H5 y NH2 caen en la misma conformación que la plantilla (0,00–0,01 Å; misma energía xTB). Para esos cuatro grupos el caso vuelve a salir de una geometría casi idéntica.
- OH, SH, CHO, COOH, OCH3 y CN caen en otra conformación del esqueleto (0,56 Å; entre 4,5 y 5,5 kJ/mol por encima en xTB).

Resultados (evaluación, 200 casos por condición; intervalos del 95 % por bootstrap **por grupo**, 10 unidades):
| Condición | Top-1 | Top-3 | Grupos gruesos | Átomo unido | Sens. / espec. para H | Brier | ECE |
|---|---|---|---|---|---|---|---|
| V0 misma simulación (tautológica) | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 / 1,00 | 0,003 | 0,004 |
| V1 punta cargada | 0,825 [0,60–0,98] | 0,925 | 0,885 [0,68–1,00] | 0,845 [0,60–1,00] | 1,00 / 1,00 | 0,257 | 0,091 |
| V1 punta blanda | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 / 1,00 | 0,002 | 0,005 |
| V1 otra conformación | 0,635 [0,365–0,87] | 0,725 | 0,865 [0,735–0,96] | 0,75 [0,51–0,955] | 1,00 / 1,00 | 0,701 | 0,333 |

Referencia de «predecir siempre la clase mayoritaria»: top-1 0,10; top-3 0,30; grupos gruesos 0,50; átomo unido 0,50; H frente al resto 0,90.

- Umbrales: V0 pasa los cinco. Punta cargada y punta blanda pasan. Otra conformación: la caída en grupos gruesos pasa (0,135 ≤ 0,20), **el ECE no pasa (0,333 > 0,15)**.
- Otra conformación, por grupo (aciertos de 20): H 20, CH3 14, C2H5 18, NH2 16, OH 18, COOH 20, CN 20, **SH 0, CHO 1, OCH3 0**. SH se asigna a CN (11) y C2H5 (6); OCH3, a CH3 (10) y CN (7); CHO se reparte.
- En los seis grupos cuya conformación sí cambió, el acierto es 59 de 120 (0,49).
- Punta cargada: CHO se asigna a NH2 (9) y OH (11), nunca a sí mismo; CN acierta 10 de 20.
- Confusión entre NH2 y OH con otra conformación: 3 y 2 de 20.

Interpretación:
- La cifra de 0,305 que di antes para esta condición era un artefacto del enantiómero. Con la quiralidad controlada, el método acierta el grupo en 0,635 y el átomo unido en 0,75.
- **Los intervalos son anchos porque solo hay 10 grupos y un confórmero por grupo.** El de átomo unido (0,51–0,955) toca la referencia de 0,50: con estos datos no puedo afirmar que el método distinga el tipo de átomo mejor que decir siempre «carbono» cuando la conformación no se conoce.
- **Las probabilidades no están calibradas cuando cambia la conformación** (ECE 0,33): el método se equivoca con seguridad. No se pueden reportar probabilidades para la molécula real con esta calibración (regla 6).
- Tres grupos (SH, CHO, OCH3) dejan de reconocerse por completo al cambiar la conformación. La prueba dice que el método depende de acertar la conformación, y no dice cuál es la adsorbida.
- La sensibilidad para H sigue sin ponerse a prueba (el confórmero independiente de H es el mismo). La especificidad sí: 180 de 180 casos con sustituyente no se confunden con H, en las cuatro condiciones.
- Todo esto es simulación contra simulación. El desacuerdo con el experimento real (ZNCC local de 0,4) es mucho mayor que cualquiera de estos desajustes.

## N5 v1: el sitio del piloto en la pila real de M4 — SUSTITUIDA por «N5 v2» (la altura se fijó con R = H; ver abajo)

Código: `scripts/p4_aplicacion_sitio.py`, `score.apply_pose` (probada en `tests/test_score.py`). Tablas: `results/tables/p4_aplicacion_M4_sitio.csv`, `p4_aplicacion_M4_sitio_cortes.csv`, `p4_aplicacion_M4_sitio_dif_vs_H.csv`.

Puerta de entrada (fijada en la cola): N4 pasa «H frente al resto». Se cumple. **No se dan probabilidades**: N4 v3 mostró que la calibración sintética no se sostiene al cambiar la conformación (ECE 0,33), y el desacuerdo con el experimento real es mayor que cualquier desajuste probado.

Método: la variante R = H (v3) se registra sobre la pila con la métrica local, giro libre, para cada cara y amplitud. Esa pose se transfiere a las diez variantes. En un recorte de 9,2 Å alrededor del sitio se calcula la ZNCC por corte entre la pila real y cada variante, con un desplazamiento local común de ±4 px. La altura no se reajusta por grupo.

Observado:
- Las seis poses (2 caras × 3 amplitudes) sitúan el sitio en el mismo punto de la imagen experimental: fila 42–44, columna 70–72. Recorte completo dentro de la ventana.
- ZNCC media en el sitio, por grupo (11 cortes):

| Grupo | Cara «abajo», A = 2,0 Å | Cara «arriba», A = 2,0 Å |
|---|---|---|
| NH2 | 0,910 | 0,829 |
| OH | 0,903 | 0,830 |
| SH | 0,902 | 0,808 |
| H | 0,901 | 0,827 |
| CN | 0,900 | 0,797 |
| CHO | 0,896 | 0,806 |
| COOH | 0,889 | 0,783 |
| OCH3 | 0,881 | 0,789 |
| CH3 | 0,878 | 0,799 |
| C2H5 | 0,656 | 0,801 |

- En las seis combinaciones, los tres primeros puestos son siempre NH2, OH y H o SH; los últimos, CH3, OCH3, COOH y C2H5.
- Diferencia por corte frente a H (cara «abajo», A = 2,0 Å; media ± error estándar mínimo, y cortes a favor de 11): NH2 +0,009 ± 0,004 (9); OH +0,002 ± 0,005 (9); SH 0,000 ± 0,007 (7); CN −0,001 ± 0,004 (7); CHO −0,005 ± 0,008 (8); COOH −0,012 ± 0,009 (3); OCH3 −0,020 ± 0,011 (1); CH3 −0,023 ± 0,021 (5); **C2H5 −0,245 ± 0,057 (0)**.
- Con la cara «arriba», el etilo no se distingue de los demás (−0,026 ± 0,023).
- La pose global puntúa 0,405 con la cara «abajo» y 0,385 con «arriba» (A = 1,25 Å).
- Cortes retenidos (pose ajustada con los cortes pares, evaluada en los impares): la razón entre el residuo relativo en los retenidos y en los de ajuste va de 1,07 a 1,31 según el grupo; para NH2, 1,30 de media sobre las seis poses y 1,10 en la mejor. El criterio fijado era 1,25.

Interpretación:
- **No se puede asignar el grupo del sitio.** H, NH2, OH, SH, CN y CHO quedan dentro de 0,01 de ZNCC entre sí. El error estándar que doy es una cota inferior (los 11 cortes no son independientes) y aun así las diferencias son de 0 a 2 veces ese error.
- **Tampoco se puede decir si hay sustituyente.** La prueba sintética daba eso por robusto, pero en el dato real «H» y «NH2» difieren en 0,009. La robustez sintética no se ha trasladado.
- Lo único que destaca: **un etilo que sobresale hacia la punta encaja claramente peor** (−0,245, 0 de 11 cortes), pero solo si la cara que mira a la punta es la «abajo»; con la otra cara no se distingue. Y la cara no está determinada (0,405 frente a 0,385).
- Hay una tendencia débil y coherente en las seis poses: los grupos pequeños o planos (H, NH2, OH) por delante de los voluminosos (CH3, OCH3, COOH). No alcanza para afirmarlo.
- Sobre lo que sugiere el artículo para la molécula 4 («quizá –CH3 y –NH2» en sus dos R): en este sitio, NH2 queda primero y CH3 penúltimo, pero la diferencia (0,03) está dentro del error. Ni lo apoya ni lo contradice.
- La prueba de cortes retenidos queda en el límite: pasa en la mejor pose y no en la media.
- Las ZNCC del sitio son altas (0,8–0,9) porque el recorte incluye el borde de la molécula, cuyo contraste comparten todas las variantes. Es el mismo problema de silueta que en la comparación global.

Alternativas no descartadas (regla 7): H, NH2, OH, SH, CN, CHO; con menos apoyo, COOH, OCH3, CH3; y C2H5 si la cara es la «arriba». Las distinguiría: conocer la amplitud real; una pila con menos deriva y cortes más cercanos sobre el sitio; un mapa de corriente con escala fiable (para N frente a O); o una medida con otra punta.

Limitaciones: una sola conformación y un solo enantiómero por grupo; punta sin carga; geometría de fase gas; el segundo R de la molécula se dejó en H; el –COOH del artículo se dio por presente; la altura se tomó del ajuste de R = H.

Falta: la figura de recortes experimento frente a simulación.

## N5 v2: el sitio en la pila real, con la altura reajustada por grupo — sin asignación (05:30)

Tablas: `results/tables/p4_aplicacion_M4_sitio.csv`, `p4_aplicacion_M4_sitio_cortes.csv`, `p4_aplicacion_M4_sitio_dif_vs_H.csv` (ahora la genera el script). Las de la v1 están en `results/tables/v1/`.

Por qué una v2: la auditoría (`auditor-rigor`, 05:25) señaló que en la v1 la altura se optimizó solo para R = H y se transfirió a las demás variantes, lo que incumple la regla 8 y sesga contra los grupos que sobresalen. Ahora cada grupo busca su propio desfase de altura en ±0,5 Å (paso 0,1), además del desplazamiento local de ±4 px. Lo demás no cambia.

Observado (ZNCC media en el sitio, 11 cortes):
| Grupo | abajo 0,5 | abajo 1,25 | abajo 2,0 | arriba 0,5 | arriba 1,25 | arriba 2,0 |
|---|---|---|---|---|---|---|
| H | 0,888 | 0,897 | 0,902 | 0,905 | 0,918 | 0,919 |
| NH2 | 0,896 | 0,907 | 0,912 | 0,905 | 0,917 | 0,916 |
| OH | 0,888 | 0,899 | 0,904 | 0,910 | 0,923 | 0,924 |
| SH | 0,893 | 0,904 | 0,906 | 0,872 | 0,888 | 0,889 |
| CN | 0,887 | 0,897 | 0,902 | 0,865 | 0,881 | 0,882 |
| CHO | 0,884 | 0,894 | 0,898 | 0,879 | 0,894 | 0,895 |
| COOH | 0,879 | 0,890 | 0,894 | 0,862 | 0,875 | 0,876 |
| OCH3 | 0,863 | 0,876 | 0,881 | 0,843 | 0,865 | 0,872 |
| CH3 | 0,839 | 0,866 | 0,878 | 0,855 | 0,873 | 0,877 |
| C2H5 | 0,663 | 0,653 | 0,656 | 0,861 | 0,879 | 0,882 |

(Columnas: cara y amplitud en Å.)

- **H, NH2 y OH ocupan los tres primeros puestos con la cara «arriba» y están entre los cuatro o cinco primeros con «abajo»; entre ellos difieren como mucho 0,010.**
- Con la cara «abajo», SH, CN y CHO quedan a menos de 0,013 de esos tres. Con la cara «arriba» quedan entre 0,024 y 0,041 por debajo de H, y en 0 de 11 cortes superan a H (CN y CHO) o en 2–3 (SH).
- CH3, OCH3 y COOH quedan por debajo de H en las seis combinaciones: CH3 entre −0,025 y −0,051; OCH3 entre −0,021 y −0,063; COOH entre −0,008 y −0,043.
- **Etilo:** con la cara «abajo», −0,225 a −0,246 frente a H (error estándar mínimo 0,054–0,066; 0 de 11 cortes) en las tres amplitudes, con su mejor desfase de altura en 0,0 Å, dentro del intervalo buscado. Con la cara «arriba», −0,038 a −0,044 (0–2 de 11).
- Desfase de altura óptimo: 0,0–0,1 Å con la cara «abajo» y 0,2–0,3 Å con «arriba», casi igual para todos los grupos.
- La cara no queda determinada: el ajuste global puntúa más con «abajo» (0,405 frente a 0,385), y el recorte del sitio, más con «arriba» (0,92 frente a 0,90).

Interpretación:
- **No se puede asignar el grupo.** H, NH2 y OH son indistinguibles en las seis combinaciones. Que haya o no sustituyente tampoco se resuelve: «sin sustituyente» y «NH2 u OH» empatan.
- Lo que sí aparece en las dos caras y las tres amplitudes es una ordenación gruesa: **los tres grupos más pequeños por delante de CH3, OCH3 y COOH**. Las diferencias son de centésimas, con un error que solo conozco por abajo, así que lo presento como tendencia, no como exclusión.
- Si SH, CN y CHO acompañan a los pequeños depende de la cara, que no está determinada.
- El etilo que apunta hacia la punta sigue encajando peor tras reajustar su altura, así que el sesgo señalado por la auditoría no explica el resultado dentro de ±0,5 Å. Quedan sin probar: otros rotámeros del etilo (hay uno solo), una geometría sobre el sustrato, y desfases mayores. Con la otra cara, el etilo apunta 1,3 Å hacia el sustrato, orientación que sobre cobre puede no ser física y que no se ha examinado.
- Sobre la sugerencia del artículo para los dos R de la molécula 4 («podrían ser –CH3 y –NH2 por tamaño», según `psj_fig10_moleculas.csv`): en este sitio NH2 queda arriba y CH3 abajo en las seis combinaciones, con diferencias de 0,03–0,06. Es compatible con NH2 y algo menos con CH3; no alcanza para afirmarlo.

Prueba de cortes retenidos: **no concluyente.** La auditoría mostró que la razón de residuos de la v1 dependía de la definición de residuo (no fijada de antemano), que el desplazamiento local se había elegido usando también los cortes retenidos, y que el reparto de cortes buenos y malos entre pares e impares domina el resultado. No la doy por pasada ni por fallada.

Alternativas no descartadas (regla 7): H, NH2, OH; SH, CN, CHO si la cara es «abajo»; con menos apoyo, COOH, OCH3, CH3; etilo en otra orientación; el otro enantiómero de la molécula; grupos fuera de la biblioteca; y que el núcleo no sea el del artículo (N1 no lo separa de sus señuelos más cercanos). Las distinguirían: la amplitud real; una pila con menos deriva y cortes más cercanos sobre el sitio; la corriente túnel con escala fiable; plantillas con varios confórmeros y los dos enantiómeros.

Limitaciones: un confórmero y un enantiómero por grupo; punta sin carga; geometría de fase gas; el segundo R se dejó en H y el –COOH del artículo se dio por presente; la media sobre 11 cortes pesa igual los cortes lejanos, que casi no distinguen grupos (ZNCC 0,97–0,99 para casi todos).

## Correcciones de la auditoría de las 05:25 a otras secciones
- **N2** no valida el simulador frente a experimento: mide que el detector de anillos recupera los anillos en imágenes simuladas de coroneno y perileno. Es coherencia interna.
- **N4 v3, «otra conformación»:** 4 de los 10 grupos conservaron la conformación. En los 6 que cambiaron, el acierto es 59 de 120 (0,49). El intervalo de top-3 es 0,45–0,92. Brier y ECE no llevan intervalo.
- **N4 v3, calibración:** la temperatura «recalibrada» de cada condición V1 se ajusta conociendo el desajuste, que en el dato real no se conoce; esos ECE son optimistas. El conjunto de calibración y el de evaluación tienen semillas distintas pero salen de las mismas 60 pilas simuladas.
- **N4 v3, puerta de N5:** «H frente al resto» pasa, pero la sensibilidad para H nunca se puso a prueba (su confórmero independiente es idéntico). Lo probado es que un sitio con sustituyente no se confunde con H.
- **N3 v3:** con amplitud de 2,0 Å hay 4 pares por debajo de 0,5 Hz (CH3–CHO, CH3–C2H5, NH2–OH, CH3–NH2). Con los confórmeros independientes, CH3–C2H5 baja a 0,29–0,35 Hz, al nivel del ruido `[cifra del auditor; tabla p2_variantes_v3_pares_indep.csv]`.
- La regla OH/NH2 de `configs/validacion.yaml` no se activa: exactitud por pares 34 de 39 (0,87) con otra conformación `[cifra del auditor]`.

## N6: DFT y QTAIM de cuatro variantes — CUMPLE (05:58)

Código: `scripts/p5_orca_qtaim.py`, `scripts/p5_tabla_dft_qtaim.py`, bloque `orca` de `configs/simulacion.yaml`. Tabla: `results/tables/p5_dft_qtaim.csv`. Cálculos en `sims/paquete3/orca/<grupo>/`.

Variantes: R = H y los tres grupos mejor puntuados en la primera versión de N5 (NH2, OH, SH), en el sitio del piloto. Niveles (D9): optimización r²SCAN-3c desde la geometría xTB; punto único ωB97X-D4/def2-TZVP; `orca_2aim`; Multiwfn para los puntos críticos. Fase gas. ORCA 6.1.1, 4 procesos por cálculo.

Criterio fijado: cada cálculo termina con normalidad; tabla por variante.

Observado:
| | H | NH2 | OH | SH |
|---|---|---|---|---|
| Ciclos de optimización | 9 | 9 | 9 | 7 |
| E (ωB97X-D4/def2-TZVP), Eh | −1267,5098 | −1322,9092 | −1342,78 | −1665,73 |
| Desviación respecto a la geometría xTB (rms, Å) | 0,053 | 0,042 | 0,059 | 0,041 |
| Planaridad del esqueleto (rms, Å) | 0,140 | 0,143 | 0,140 | 0,141 |
| Altura del átomo del sustituyente sobre el plano (Å) | — | 0,091 | 0,108 | 0,095 |
| Enlace anillo–R (Å) | — | C–N 1,392 | C–O 1,365 | C–S 1,779 |
| ρ en el punto crítico de ese enlace (u.a.) | — | 0,309 | 0,292 | 0,197 |
| ∇²ρ (u.a.) | — | −0,993 | −0,595 | −0,389 |
| Elipticidad | — | 0,070 | 0,001 | 0,177 |
| Puntos críticos: nucleares / enlace / anillo / caja | 49 / 59 / 11 / 0 | 51 / 61 / 11 / 0 | 50 / 60 / 11 / 0 | 50 / 60 / 11 / 0 |

- Los ocho cálculos de ORCA terminan con normalidad. Tiempos para R = H: 12 min la optimización y 17 min el punto único.
- En las cuatro se cumple la relación de Poincaré–Hopf (nucleares − enlace + anillo − caja = 1): el conjunto de puntos críticos es completo.
- Hay 11 puntos críticos de anillo para 8 anillos químicos, y 3 puntos críticos de enlace que no corresponden a enlaces covalentes, los mismos en las cuatro variantes: un contacto H···O de 2,14 Å (ρ = 0,020 u.a.) con un oxígeno del carboxilo, y dos contactos H···H de 1,90–1,94 Å (ρ = 0,015–0,016 u.a.).
- No se calcularon frecuencias.

Interpretación:
- **Cumple.** La cadena ORCA → QTAIM funciona para moléculas del tamaño real (49–51 átomos) en media hora por variante.
- Los tres sustituyentes quedan casi en el plano (0,09–0,11 Å). Es coherente con que la imagen no los separe: ninguno sobresale, y con punta sin carga lo que queda para distinguirlos es poco.
- La geometría DFT confirma la de xTB dentro de 0,06 Å: las simulaciones hechas con xTB no deberían cambiar por el nivel de teoría de la geometría.
- Los tres caminos de enlace no covalentes cierran tres anillos adicionales (de ahí 11 y no 8). Los dos contactos H···H están entre hidrógenos enfrentados de anillos vecinos. Son justo el tipo de sitio donde una imagen AFM con punta CO puede mostrar una línea aparente sin que haya enlace químico; no he comprobado si coinciden con rasgos de la imagen medida.
- Los descriptores del enlace anillo–R diferencian con claridad N, O y S en el cálculo (ρ de 0,31, 0,29 y 0,20), pero eso no es una medida: la imagen de Δf con punta sin carga no accede a ellos. Serían útiles si se añadiera electrostática a la simulación o un canal de corriente fiable.
- Sin frecuencias no puedo afirmar que las geometrías sean mínimos. Las energías de variantes con distinta fórmula no son comparables entre sí.

Falta: los diagramas QTAIM superpuestos a la imagen (entregable de la ruta), y el potencial electrostático de estas densidades llevado a ppafm.

## N9 (parte): sensibilidad del sitio real a la carga de la punta (06:03)

Código: `scripts/p4_aplicacion_sitio.py --punta 0.5 -0.1`. Tablas: `results/tables/p4_aplicacion_M4_sitio_k0.5_q-0.1.csv` y las dos asociadas. Mismo procedimiento que N5 v2, con las simulaciones de punta cargada (−0,1 e, cargas de xTB) como plantillas y para la pose. **No auditado.**

Criterio fijado: se reporta si cambia el grupo mejor puntuado; no se elige la variante que más convenga.

Observado (diferencia de ZNCC en el sitio frente a R = H; intervalo sobre las tres amplitudes):
| Grupo | Cara «abajo», punta neutra | Cara «abajo», punta cargada | Cara «arriba», punta neutra | Cara «arriba», punta cargada |
|---|---|---|---|---|
| OH | 0,000 a +0,002 | 0,000 a +0,001 | +0,005 a +0,006 | +0,007 a +0,009 |
| NH2 | +0,008 a +0,010 | +0,008 a +0,010 | −0,003 a 0,000 | **−0,025 a −0,030** |
| CHO | −0,005 a −0,003 | −0,003 | −0,026 a −0,024 | −0,009 a −0,007 |
| CN | −0,001 a 0,000 | −0,007 a −0,005 | −0,041 a −0,036 | −0,028 a −0,025 |
| SH | +0,004 a +0,007 | −0,018 a −0,008 | −0,033 a −0,029 | −0,048 a −0,045 |
| COOH | −0,010 a −0,008 | −0,011 a −0,010 | −0,043 a −0,042 | −0,035 a −0,032 |
| CH3 | −0,049 a −0,025 | −0,045 a −0,027 | −0,051 a −0,042 | −0,059 a −0,045 |
| OCH3 | −0,025 a −0,021 | −0,047 a −0,043 | −0,063 a −0,047 | −0,081 a −0,075 |
| C2H5 | −0,246 a −0,225 | −0,273 a −0,256 | −0,044 a −0,038 | −0,051 a −0,042 |

- El grupo mejor puntuado con la cara «abajo» sigue siendo NH2 y con la cara «arriba» sigue siendo OH, con las dos puntas.
- H y OH difieren como mucho 0,009 en las doce combinaciones (dos caras, tres amplitudes, dos puntas).
- NH2 empata con ellos en nueve de las doce; con punta cargada y cara «arriba» queda 0,025–0,030 por debajo.
- CH3 y OCH3 quedan por debajo de H en las doce; el etilo hacia la punta, entre −0,23 y −0,27 con las dos puntas.

Interpretación:
- El empate entre H y OH no depende de la carga de la punta en el intervalo probado. La carga de la punta no ayuda a decidir si el sitio lleva un hidroxilo o nada.
- La posición de NH2 sí depende de la punta y de la cara: con este modelo, la electrostática empieza a separar N de O solo en una de las dos caras. No basta para asignar, porque ni la cara ni la carga real de la punta se conocen.
- La tendencia «grupos pequeños por delante de CH3 y OCH3» se mantiene con las dos puntas.
- Es un modelo de carga puntual con cargas de xTB; el potencial DFT de N6 no se ha usado todavía.

No hecho de N9: la geometría aplanada frente a la de fase gas.

## N11: figura QTAIM sobre la imagen medida (06:20)

Código: `scripts/p5_figura_qtaim.py`, bloque `figura_qtaim` de `configs/simulacion.yaml`. Figura: `results/figures/p5_qtaim_sobre_M4.png`. **No auditado.**

Método: grafo de la estructura del artículo con R = H (geometría r²SCAN-3c; puntos críticos de la densidad ωB97X-D4/def2-TZVP), colocado sobre el corte de Z = 41,3 Å con la pose del registro global (cara «abajo», A = 1,25 Å). Los átomos se llevan al marco experimental con una transformación afín ajustada a 9 marcadores.

Observado:
- Pose: giro de 80°, con espejo, ZNCC local 0,405. Residuo máximo de la transformación afín: 1,33 px (0,18 Å).
- En la figura, los tres caminos de enlace no covalentes (dos H···H y un H···O) caen en el borde de la molécula.
- A la vista, el esqueleto dibujado no sigue las crestas brillantes de la imagen filtrada, que forman franjas diagonales; la parte inferior brillante de la imagen queda fuera del grafo.

Interpretación: la figura muestra dónde caerían los enlaces y los contactos **si** la estructura y la colocación fueran correctas. Ninguna de las dos cosas está validada (N1 no separa esta estructura de sus señuelos más próximos, y la cara no está determinada). No es evidencia de la estructura; el desajuste visual entre grafo y crestas es coherente con una ZNCC local de solo 0,4. No he cuantificado ese desajuste.

## N12: fórmulas de las variantes frente a la tabla de masas (06:20)

Código: `scripts/p6_formulas_ms.py`. Tabla: `results/tables/p6_formulas_ms_variantes.csv`.

Observado: para las nueve variantes sin azufre (H, CH3, C2H5, NH2, OH, CHO, COOH, OCH3, CN), la fórmula con un hidrógeno más y la fórmula con un hidrógeno menos están ambas en la tabla del extracto de acetona (19 706 fórmulas C, H, N, O). La fórmula neutra exacta no está en ningún caso. La variante con SH no puede cotejarse: la tabla no incluye azufre.

Interpretación: **la tabla de masas no discrimina entre los grupos R**; es tan densa que todas las variantes son compatibles. Sirve para no excluir ninguna, no para elegir. No he mirado las abundancias ni las tablas con azufre.

## Hallazgo: los archivos `.vpdata` son curvas Δf(z) e I(z) puntuales (06:20)

Observado en la cabecera de `M4/Cu111-Ar5x-728-VP001-VP.vpdata`: 3200 puntos con canales `Zmon` (Å), `ADC0-I` (pA, 0,0305 pA por cuenta), `McBSP Freq` (Hz) y `McBSP Ampl` (mV); la posición Z recorre de 40,4 a 60,4 Å y vuelve. M4 tiene 15 de estos archivos; el conjunto completo, 40.

Interpretación: son espectros puntuales de Δf y corriente frente a la altura, en un recorrido de 20 Å. Podrían dar (a) la corriente con escala verificable, (b) la altura del mínimo de Δf en puntos concretos sin la deriva de horas de las pilas, y (c) el fondo de largo alcance. No los he leído todavía; pasa a la cola como tarea N13.

## N13: curvas puntuales Δf(z) e I(z) — CUMPLE; resuelve la escala de corriente y mide la deriva de M4 (06:50)

Código: `src/afmstruct/vpdata.py` (prueba en `tests/test_io.py`), `scripts/p7_vpdata_M4.py`, bloque `vpdata` de `configs/simulacion.yaml`. Tablas: `results/tables/p7_vpdata_inventario.csv` (40 curvas), `p7_vpdata_M4.csv` (15). Figura: `results/figures/p7_vpdata_M4.png`. **No auditado.**

Observado, inventario:
- 40 archivos: M1 (4, barrido 633), M3 (5, barrido 719), M4 (15: 1 del barrido 728 y 14 del 748), M5 (9), M8 (7). Cada uno tiene 3200 puntos con Z, corriente (pA), Δf (Hz) y amplitud (mV); Z recorre unos 20 Å (en M4, de 40,7 a 60,8 Å) con dos rampas lentas de 1000 puntos.
- A 20 Å de distancia, Δf vale entre +3,3 y +3,7 Hz en M1, M3 y M4 (y +5,5 en M5 y M8), y la corriente, +1,07 pA (M3, M4), +1,01 (M1), +0,76 a +0,89 (M5, M8).

Observado, escala de corriente (M4, barrido 748 y sus 14 curvas, tomadas una tras otra):
- En los 8 puntos con señal clara, la corriente de la curva a Z = 40,8 Å dividida por el valor de la imagen en el mismo píxel da 961, 973, 999, 1006, 1009, 1029, 1266 y 1487.
- Lejos de la molécula la imagen vale +0,0006 a +0,0011 y la curva, +1,07 pA de nivel de fondo.

Interpretación: **los mapas de corriente están en nA, no en pA como declara el archivo**; el factor es 1000. Con eso, la corriente sobre la molécula a la altura de imagen es de −3 a −19 pA, coherente con las consignas de 24–124 pA. El nivel de fondo de +1,07 pA es un desplazamiento del convertidor. Los dos cocientes altos (1266, 1487) son los de menor señal. Esto responde a la segunda pregunta del mensaje a Percy Zahl.

Observado, nivel de fondo de Δf: el «cero» de Δf (sin interacción) está en +3,4 Hz en M4, no en 0.
Interpretación: explica por qué el nivel del sustrato en las pilas sube con Z hacia unos +2,5 Hz: es la atracción de largo alcance que se apaga al alejarse, sobre un origen de frecuencia desplazado. Duda abierta desde N1 del paquete 1, ahora resuelta.

Observado, deriva de M4 (que no tenía barridos repetidos utilizables):
- El barrido 748 (Z = 40,8 Å, 20:01) y el 731 (Z = 40,8 Å, 16:28; primer corte de la pila) tienen el mismo offset de barrido. Para superponerlos hay que desplazar 9,5 filas y 17,4 columnas: **2,7 Å en 3,56 h** (ZNCC tras superponer: 0,93).
- El registro corte a corte de la pila (731–742, 3,4 h) acumulaba solo 0,40 Å.

Interpretación: la molécula se desplazó 2,7 Å respecto al marco entre el primer corte de la pila y las curvas. No sé cuánto de eso ocurrió durante la pila y cuánto después (entre medias hay barridos con retiradas de 20 Å, que pueden provocar relajación del piezo). Si fuera uniforme, serían unos 0,76 Å/h y unos 2,6 Å dentro de la pila, muy por encima de lo que supone el ajuste con un desplazamiento común (N1, N5). **Es una fuente de error no acotada en todo lo hecho sobre M4.**

Observado, altura del mínimo de Δf en cada punto (media de bajada y subida ± semidiferencia):
- Sobre la molécula (9 puntos): entre 42,07 ± 0,10 y 42,78 ± 0,07 Å. Fuera de la molécula no hay mínimo interior, salvo el punto 3 (40,87 ± 0,02 Å, sobre un objeto aparte).
- La bajada y la subida de una misma curva difieren entre 0,14 y 0,27 Å en la posición del mínimo.
- En el marco del barrido 748, el punto 4 queda en el borde superior izquierdo de la molécula y el 9 en el superior derecho. El sitio del piloto, corregido por los 2,7 Å de deriva, cae a unos 3 Å de ambos: **ninguna curva está sobre el sitio.**

Interpretación:
- Las curvas dan alturas relativas entre puntos de la molécula con una dispersión de 0,7 Å, medidas en un minuto cada una en lugar de horas. Son el mejor dato disponible para un descriptor de altura (vía C de la ruta), pero la histéresis entre bajada y subida (0,14–0,27 Å) limita la precisión a unos 0,1 Å.
- Parece que los autores eligieron puntos sobre rasgos brillantes y sobre el sustrato. No lo sé.

Pendiente, propuesto: comparar la altura relativa del mínimo en esos 9 puntos con la que da la simulación de cada variante en los mismos puntos (necesita la colocación de la molécula sobre el barrido 748, no sobre la pila).

## N16: sensibilidad del sitio real a la deriva entre cortes (06:45)

Código: `scripts/p4_aplicacion_sitio.py --deriva-por-corte 12`. Tablas: `results/tables/p4_aplicacion_M4_sitio_deriva12.csv` y asociadas. **No auditado.**

Motivo: N13 midió 2,7 Å de deriva en M4 en 3,56 h, y N5 usaba un desplazamiento común para los 11 cortes. Aquí cada corte elige su propio desplazamiento en ±12 px (±1,6 Å), con el mismo margen para los diez grupos. Punta sin carga, altura por grupo como en N5 v2.

Criterio fijado antes de correr: se reporta si se mantienen (a) el empate de H, NH2 y OH y (b) la peor puntuación del etilo hacia la punta.

Observado (diferencia de ZNCC en el sitio frente a R = H, intervalo sobre las tres amplitudes):
| Grupo | Cara «abajo» | Cara «arriba» |
|---|---|---|
| NH2 | +0,010 a +0,011 | +0,003 a +0,006 |
| OH | +0,002 a +0,006 | +0,008 a +0,010 |
| SH | +0,002 a +0,008 | −0,031 a −0,027 |
| CHO | −0,005 a 0,000 | −0,024 a −0,016 |
| CN | −0,002 a −0,001 | −0,037 a −0,033 |
| COOH | −0,006 a −0,001 | −0,040 a −0,032 |
| OCH3 | −0,012 a −0,008 | −0,050 a −0,043 |
| CH3 | −0,034 a −0,018 | −0,044 a −0,034 |
| C2H5 | −0,154 a −0,149 | −0,040 a −0,031 |

- (a) Se mantiene: H, NH2 y OH difieren como mucho 0,011 en las seis combinaciones y ocupan tres de los cuatro primeros puestos.
- (b) Se mantiene, atenuado: el etilo hacia la punta queda en −0,15 (antes −0,23 a −0,25), y sigue sin ganar en ninguno de los 11 cortes.
- El orden de los grupos es casi el mismo que con desplazamiento común.

Interpretación: dejar que cada corte absorba hasta 1,6 Å de deriva no cambia lo que se puede decir del sitio. No descarta que una deriva mayor, o una deformación que no sea un simple desplazamiento, afecte al resultado. El margen de ±1,6 Å es menor que los 2,7 Å medidos entre el primer corte y el barrido 748; un margen mayor obligaba a reducir el recorte por el borde de la ventana.

## P1b: calibración con las curvas puntuales — NO CUMPLE (2026-12-16; corregida y recalculada a las 08:13)

Código: `scripts/p8_amplitudes_finas.py`, `scripts/p8_calibracion_curvas.py`, bloque `calibracion_curvas` de `configs/simulacion.yaml`. Tablas: `results/tables/p8_calibracion_curvas.csv` (60 filas), `p8_calibracion_curvas_puntos.csv`. Figura: `results/figures/p8_calibracion_curvas.png`. Registro: `sims/paquete2/p8_calibracion.log`. **Auditado** (notas y código, 08:10–08:20); las cifras de abajo son las posteriores a la corrección.

Error corregido tras la revisión: la primera corrida (07:33) elegía el desfase de altura comparando la media de los rms por curva con el rms global, dos magnitudes distintas, y en 49–51 de las 60 filas se quedaba con un desfase que no era el mejor (residuo inflado hasta 0,24 Hz). Ahora compara rms global con rms global. La tabla anterior queda en `sims/paquete2/p8_calibracion_curvas_antes_de_la_correccion.csv`. El veredicto no cambió; sí cambiaron la mejor amplitud de cada combinación y la punta que usa P2b.

Criterio (fijado en `informes/PLAN_VIGENTE.md` antes de correr, sin cambios): el simulador reproduce las curvas si el residuo rms es menor que el doble de la histéresis entre rampas; la amplitud queda determinada si el residuo tiene un mínimo interior a la malla (0,2–2,0 Å) y las amplitudes con residuo a menos del 10 % del mínimo abarcan menos de un factor 2; si el desfase de altura cae en el borde, el ajuste no vale.

Observado:
- Entran 7 curvas del barrido 748 (puntos 4, 5, 6, 7, 9, 10 y 14); la 8 queda fuera de la ventana de la pila. Histéresis rms entre la rampa de bajada y la de subida: 1,38 Hz (el plan citaba 1,3), así que el umbral es 2,75 Hz. Rms de la señal: 5,27 Hz.
- Mejor residuo: 3,12 Hz (cara «arriba», 0,25 N/m, 0 e, A = 1,2 Å). El mejor de cada una de las seis combinaciones de cara y punta está entre 3,12 y 3,38 Hz. **Ninguna baja de 2,75 Hz.**
- Desfase de altura óptimo en el mejor de cada combinación: 0,80–0,90 Å, lejos del borde (±1,5 Å). Solo caen en el borde filas con amplitud de 0,2 o 0,4 Å, que no son las mejores.
- Amplitud (mínimo del residuo; amplitudes dentro del 10 %; factor): «arriba» 0,25 N/m: 1,2 Å; 0,8–1,8; 2,25. «abajo» 0,25 N/m: 1,4 Å; 1,0–2,0; 2,0. «abajo» 0,5 N/m, −0,1 e: 1,8 Å; 1,0–2,0; 2,0. «abajo» 0,5 N/m, 0 e: 1,8 Å; 1,2–2,0; 1,67. «arriba» 0,5 N/m, −0,1 e: 1,6 Å; 1,2–2,0; 1,67. «arriba» 0,5 N/m, 0 e: 1,6 Å; 1,2–2,0; 1,67. Los seis mínimos son interiores; en cinco de las seis el intervalo llega al borde superior de la malla (2,0 Å).
- Dejar que cada punto se mueva ±4 px baja el residuo solo a 2,99–3,16 Hz.
- Por punto (mejor fila): el pozo medido baja a entre −5,9 y −10,2 Hz; el simulado, a entre −1,7 y −3,4 Hz. El mínimo medido está entre 0,1 y 0,5 Å más lejos que el simulado.
- No hay incertidumbre para los residuos: son 7 curvas y una sola pose; no he hecho remuestreo.

Evaluación contra el criterio:
- Reproducción: **no cumple** (3,12 > 2,75 Hz).
- Amplitud: **no determinada.** Tres combinaciones cumplen la letra del criterio (factor 1,67) y tres no (2,0; 2,0; 2,25). En las tres que cumplen, el intervalo está cortado por el borde de la malla en 2,0 Å, así que su límite superior no está medido. Entre combinaciones, el mínimo va de 1,2 a 1,8 Å. Además, un parámetro ajustado con un modelo que no reproduce el dato no es una calibración.
- Consecuencia, según el plan: **P3 no se hace** con una amplitud calibrada.

### Diagnóstico (sin retocar parámetros)

Código: `scripts/p8b_diagnostico_calibracion.py`, bloque `diagnostico_calibracion`. Tablas: `results/tables/p8b_diagnostico_calibracion.csv`, `p8b_diagnostico_perfil_z.csv`. Figura: `results/figures/p8b_diagnostico_calibracion.png`. Registro: `sims/paquete2/p8b_diagnostico.log`.

Observado (mejor combinación sin escala: «arriba», 0,25 N/m, A = 1,2 Å; media de los 7 puntos y, entre paréntesis, el intervalo entre puntos de la medida):
- Pozo medio: medido −7,47 Hz a 1,65 Å sobre el punto más cercano; simulado −2,42 Hz a 1,40 Å.
- Cociente medida/simulada de las curvas medias: 0,95 (0,3 Å), 0,90 (0,6 Å), 1,8 (1,0 Å), 3,0 (1,5 Å), 3,9 (2,0 Å; medida de −3,8 a −9,0 Hz), 3,8 (3,0 Å; de −1,3 a −3,5 Hz), 3,5 (4,0 Å; de −0,4 a −1,3 Hz). En el tramo 2,5–4,0 Å: −1,89 Hz medidos frente a −0,50 Hz simulados.
- Con un factor de escala global libre sobre la simulación (solo diagnóstico), el residuo baja a 2,50–3,14 Hz según la combinación; solo una («arriba», 0,25 N/m) queda bajo el umbral, con escala 2,25 y A = 2,0 Å. En las seis, el mejor ajuste con escala está en el borde superior de la malla de amplitudes, y la escala crece de forma monótona con la amplitud.

Interpretación:
- A la simulación le falta atracción, y el déficit **no es una escala uniforme**: en la zona repulsiva (por debajo de 0,8 Å) medida y simulación coinciden (cociente 0,9–1,0), y entre 2 y 4 Å la medida es 3,5–3,9 veces la simulada. El cociente es de curvas medias; la dispersión entre puntos de la medida es de un factor 2 a 3.
- La escala y la amplitud están acopladas, y con estas 7 curvas no se separan. Tampoco se excluye que la amplitud real esté fuera de la malla (por encima de 2,0 Å).
- Causas posibles, sin comprobar y sin orden de preferencia: (a) atracción de van der Waals entre el cuerpo de la punta y la molécula, que la simulación no incluye (aquí solo se calcula la interacción de la partícula sonda; lo sé por cómo está configurada la corrida, `probeType 8` sin término de punta, no por una cita [SIN VERIFICAR en la bibliografía]); (b) la conversión de fuerza a Δf, que usa `kCantilever = 1800 N/m` y `f0 = 30229 Hz` de `params.ini`; no he comprobado que sean los del sensor; (c) los parámetros de Lennard-Jones del átomo de la punta; (d) que la resta de la curva del sustrato no quite la misma contribución sobre la molécula que sobre el cobre desnudo; (e) que la punta no termine en CO; (f) la calibración en z del piezo: un error de escala en z estira la curva medida; (g) amplitud fuera de la malla. No tengo un dato que las separe.
- Para N1 y N5: la ZNCC no depende de una escala ni de un nivel, pero este déficit cambia con la altura, así que **sí puede alterar el contraste relativo entre cortes y entre zonas**. No lo he cuantificado.

## P2a: cubos de densidad y laplaciano — CUMPLE (07:34)

Código: `scripts/p8_cubos_densidad.sh` (Multiwfn, malla de calidad media). Salida: `sims/paquete3/orca/<grupo>/density.cub` y `laplacian.cub` para H, NH2, OH y SH.

Observado (integral de la densidad con `afmstruct.cube.read_cube` frente al número de electrones): H 208,97 frente a 208 (+0,46 %); NH2 216,38 frente a 216 (+0,17 %); OH 221,24 frente a 216 (+2,43 %); SH 221,77 frente a 224 (−0,99 %). Mallas de unos 104 × 98 × 52 puntos con paso de 0,18 Å. Los ocho cubos existen. (El auditor verificó solo la de H.)

Evaluación: cumple (todas a menos del 3 %). El caso de OH queda cerca del límite. Interpretación: con un paso de 0,18 Å la integral depende de cuánto se acerque un nodo de la malla a cada núcleo; eso afecta a la integral total y poco a las superficies de densidad baja, lejos de los núcleos. No lo he comprobado con una malla más fina.

## P2b: alturas relativas medidas frente a la densidad DFT y frente a ppafm — contraste débil, como estaba previsto (recalculada a las 08:20)

Código: `scripts/p9_isodensidad.py`, bloque `isodensidad`. Tablas: `results/tables/p9_isodensidad_puntos.csv`, `p9_isodensidad_resumen.csv`. Figura: `results/figures/p9_isodensidad.png`. Registro: `sims/paquete3/p9_isodensidad.log`. **Auditado** (notas y código); recalculada después con la punta corregida. La geometría del script (giro rígido, ejes del cubo, origen, sentido de la búsqueda) la comprobó el revisor ejecutando pruebas (`sims/revision/rev_p9_*.py`).

Qué se compara. En cada uno de los 7 puntos: (1) la altura medida del mínimo de Δf(z) (`p7_vpdata_M4.csv`), con la semidiferencia entre bajada y subida como incertidumbre (0,07–0,10 Å); (2) la altura de la superficie ρ = constante del cálculo DFT de R = H, vista desde la punta; (3) la altura del pozo de la Δf simulada por ppafm. A cada serie se le resta su media: solo se comparan alturas relativas.

Limitaciones del diseño que hay que tener presentes:
- La punta y la amplitud de ppafm son, para cada cara, las de menor residuo en P1b (0,25 N/m sin carga en las dos; A = 1,2 Å «arriba», 1,4 Å «abajo»). **Se eligieron con las mismas 7 curvas con las que aquí se evalúa**: hay fuga entre ajuste y evaluación en los pares con ppafm.
- Las dos predicciones **no son independientes del todo**: comparten la geometría de la molécula (rmsd DFT–xTB de 0,053 Å), la pose del registro sobre la pila y las posiciones de los puntos. Lo independiente es el modelo físico (densidad sin punta frente a campo de fuerzas con punta).
- La altura medida no arrastra deriva de horas; la colocación lateral de los puntos sobre la molécula, sí.

Criterio (del plan): informar la correlación y el rms de las diferencias para 0,001, 0,003 y 0,01 u.a., con la incertidumbre de la medida; con 7–8 puntos se declara que el contraste es débil.

Observado (n = 7; r de Pearson con su intervalo del 95 % por Fisher; ρ de Spearman, que solo mira el orden; rms de la diferencia; r mínimo al quitar un punto):

| Cara | Par | r | Intervalo 95 % | ρ | rms (Å) | r mín. sin un punto |
|---|---|---|---|---|---|---|
| abajo | medida–densidad (0,001 u.a.) | 0,93 | 0,58 a 0,99 | 0,82 | 0,18 | 0,81 |
| abajo | medida–ppafm | 0,88 | 0,38 a 0,98 | 0,61 | 0,16 | 0,62 |
| abajo | densidad–ppafm | 0,98 | 0,86 a 1,00 | 0,68 | 0,08 | 0,77 |
| arriba | medida–densidad (0,001 u.a.) | 0,30 | −0,58 a 0,86 | 0,57 | 0,31 | 0,23 |
| arriba | medida–ppafm | 0,81 | 0,14 a 0,97 | 0,75 | 0,14 | 0,51 |
| arriba | densidad–ppafm | 0,65 | −0,20 a 0,94 | 0,75 | 0,23 | 0,18 |

- Con 0,003 y 0,01 u.a. la cara «abajo» da lo mismo (medida–densidad r = 0,93 y 0,93; rms 0,19 y 0,22 Å); la cara «arriba» empeora (r = 0,21 y 0,06; a 0,01 u.a. el punto 9 queda sin superficie válida y n = 6).
- Desviación típica de las alturas medidas entre puntos: 0,23 Å (n − 1); incertidumbre media de cada una: 0,09 Å. Los rms de las diferencias (0,14–0,31 Å) son del orden de esa dispersión, salvo densidad–ppafm en «abajo».
- Mover cada punto ±4 px (±0,55 Å) cambia la altura predicha por la densidad en 0,03–0,32 Å según el punto (media 0,11–0,14 Å) y la de ppafm en 0,04–0,10 Å de media.
- **Dependencia de un solo punto.** El punto 14 es el único claramente alto (+0,43 Å medidos; +0,83 con la densidad y +0,74 con ppafm en «abajo»). El r mínimo de la tabla se alcanza al quitarlo. Según el auditor, sin el punto 14 todos los intervalos del 95 % de los pares medida–predicción incluyen el cero (no lo he recalculado con las cifras nuevas; con n = 6 y r ≤ 0,81 el intervalo de Fisher llega a valores negativos o próximos a cero).

Interpretación:
- Lo que el dato sostiene: en la cara «abajo», las dos predicciones dan casi las mismas alturas relativas (rms 0,08 Å) y ambas reproducen que el punto 14 es el alto. El resto de los puntos se mueve dentro de ±0,3 Å, del orden de la incertidumbre de colocación, y ahí el orden solo se sigue a medias (ρ = 0,6–0,8).
- **No es una validación de la estructura.** Son 7 puntos, la correlación descansa sobre todo en uno, y no se han enfrentado señuelos a estas curvas: no sé si otra molécula de silueta parecida daría lo mismo. Esa es la prueba que le daría valor.
- Las dos caras difieren con la densidad (0,93 frente a 0,30) y se parecen con ppafm (0,88 frente a 0,81). Con 7 puntos no puedo afirmar que la diferencia sea real, y no tengo un contraste adecuado para dos correlaciones que comparten la serie medida. **No lo uso para elegir cara.**
- El revisor encontró que, sobre toda la malla y con A = 0,2 Å, la altura de isodensidad y el z del mínimo de ppafm correlacionan en negativo (−0,44 y −0,36). No lo he investigado; puede venir de los píxeles de fuera de la molécula. Queda como duda abierta.
- Sobre el sitio: con la pose de la cara «abajo», el punto 4 cae a unos 2 Å del carbono del anillo que lleva el sustituyente (14 px; `p7_vpdata_M4.csv` da 0,74 Å sin corregir la deriva, y N13 estimaba unos 3 Å). Es el punto más cercano al sitio, pero no está sobre el sustituyente, y la incertidumbre de colocación es del mismo orden que esa distancia. No se ha usado para decidir el grupo R.

## P2c: figura del laplaciano en el sitio (08:25)

Código: `scripts/p9_figura_laplaciano.py`, bloque `figura_laplaciano`. Figura: `results/figures/p9_laplaciano_sitio.png`. Registro: `sims/paquete3/p9_figura_laplaciano.log`.

Observado: cinco viñetas con el mismo centro (el carbono del anillo que lleva el sustituyente), orientación y escala: el recorte de Δf medido a Z = 41,3 Å, y ∇²ρ sobre el plano local del anillo para H, NH2, OH y SH (plano ajustado a los 6 carbonos; inclinación de 1,0–2,2° respecto al plano de la imagen; el átomo del sitio a 0,00–0,08 Å de ese plano). Solo se ha hecho con la cara «abajo» (la misma de la figura QTAIM de N11). La transformación a la imagen se ajusta con 8 marcadores y un residuo máximo de 0,02 px; el recorte medido puede estar desplazado hasta medio píxel (0,07 Å) por redondeo. La figura lleva escrita la advertencia que pedía el criterio.

Interpretación: figura explicativa. Muestra que el contorno de ∇²ρ alrededor del átomo unido al anillo cambia de un grupo a otro (más extenso en SH). No se ha comparado cuantitativamente con la imagen ni interviene en ninguna puntuación. La malla del cubo (0,18 Å) es gruesa para ∇²ρ cerca de los núcleos: los detalles finos, como los pares libres, no se resuelven en esta figura.

## Amplitud del instrumento (D18) y lo que cambia (09:45) — LECTURA CORREGIDA a las 10:20: las filas de 0,5 Å no son las del instrumento (ver la sección siguiente)

Observado (fuente: mensaje de Percy Zahl a Peter, 16-12, 09:29): la amplitud de oscilación es de unos 50–70 pm (0,5–0,7 Å); el valor 8 de `AMPLITUDE_FB_SETPOINT` está en mV tras la amplificación y no es la amplitud. La corriente de los `.nc` está en nA tras el escalado, lo que coincide con N13.

Consecuencias, leídas de tablas ya calculadas (no se ha corrido nada nuevo):
- **P1b.** Con A = 0,6 Å el mejor residuo es 3,53 Hz («arriba», 0,25 N/m), peor que el mínimo de 3,12 Hz en 1,2 Å; con 0,5 N/m el desfase de altura óptimo (1,45 Å) queda junto al borde del intervalo (±1,5 Å). Interpretación: el ajuste prefería amplitudes de 1,2–1,8 Å, dos o tres veces la real. Lo más probable es que la amplitud estuviera compensando la atracción que le falta al modelo y no midiendo nada del sensor. Refuerza el diagnóstico de P1b: el problema está en el modelo (o en k, f0 o la punta), no en la amplitud.
- **P3, señuelos (N1), con A = 0,5 Å** (`results/tables/p2_senuelos_v2.csv`, ZNCC local, mejor cara): el objetivo queda 3.º de 19 (0,372), por detrás de `mol4_sin_COOH` (0,388, la misma molécula sin el COOH) y de s08 (0,373). Con 1,25 y 2,0 Å quedaba 2.º. La diferencia con s08 es de 0,001.
- **P3, sitio (N5 v2), con A = 0,5 Å** (`results/tables/p4_aplicacion_M4_sitio.csv`; diferencia de ZNCC del sitio frente a R = H, media de las dos caras): NH2 +0,004, OH +0,002, SH −0,014, CHO −0,015, CN −0,021, COOH −0,026, OCH3 −0,044, CH3 −0,050, C2H5 −0,135. Con deriva por corte (N16) y con punta cargada (N9) el orden de cabeza se mantiene: H, NH2 y OH a menos de 0,01 entre sí.

Interpretación: fijar la amplitud del instrumento no cambia ninguna conclusión. La molécula del artículo no se separa de las más parecidas, y en el sitio estudiado no se asigna grupo. Las variantes solo se simularon en 0,5, 1,25 y 2,0 Å; no hay simulación a 0,7 Å para las variantes ni para los señuelos.

## Corrección: ppafm usa amplitud pico a pico (10:20)

Detectado por la revisión de código de P2d y comprobado en el código instalado: en ppafm 0.4.1 la amplitud es **pico a pico** («Amp = peak-to-peak oscillation amplitude (that is, twice the amplitude in the usual sense)», `ppafm/common.py:339`; la interfaz gráfica lo rotula igual). Todas las `amplitudes_A` del proyecto (0,5; 1,25; 2,0 y la malla fina de P1a) están en esa convención.

Supuesto, no confirmado con Percy Zahl: sus 50–70 pm son amplitud en el sentido habitual (cero a pico), que es la convención usual en HR-AFM. En la convención de ppafm equivalen a 1,0–1,4 Å, y la fila simulada más cercana es **1,25 Å**, no 0,5 Å. Si Percy diera pico a pico, valdría la lectura anterior.

Lo que cambia respecto a la sección anterior (relectura de tablas ya calculadas, sin cálculo nuevo):
- **P1b.** El mínimo del residuo está en 1,2 Å pico a pico (3,12 Hz), dentro del intervalo del instrumento. La frase «el ajuste prefería dos o tres veces la amplitud real; la amplitud compensaba la atracción» era **errónea**. Ahora: la amplitud que prefieren las curvas es compatible con la del instrumento. El simulador sigue sin reproducir las curvas (3,12 > 2,75 Hz) y el déficit de atracción se mantiene.
- **N1, señuelos con A = 1,25 Å:** la molécula del artículo queda 2.ª de 19 (0,412), por detrás de `mol4_sin_COOH` (0,424) y por delante de s08 (0,388).
- **N5, sitio con A = 1,25 Å** (diferencia de ZNCC frente a R = H; entre paréntesis, el error estándar mínimo por corte):
  - cara «abajo»: NH2 +0,010 (0,004), SH +0,007 (0,004), OH +0,001 (0,003), CN 0,000 (0,002), CHO −0,003 (0,005), COOH −0,008 (0,003), OCH3 −0,022 (0,010), CH3 −0,031 (0,020), C2H5 −0,244 (0,060).
  - cara «arriba»: OH +0,006 (0,003), NH2 −0,001 (0,002), CHO −0,024, SH −0,029, CN −0,036, COOH −0,042, CH3 −0,044 (0,024), OCH3 −0,053, C2H5 −0,039.
  - con deriva por corte, H, NH2 y OH quedan a ≤ 0,011 entre sí; con punta cargada, NH2 cae a −0,027 (0,004) en la cara «arriba» y H y OH quedan a ≤ 0,009.

Interpretación: con la fila correcta del instrumento, el sitio sigue sin asignarse. H, NH2 y OH quedan en cabeza salvo con punta cargada, donde NH2 se separa en una cara. En la cara «abajo», SH, CN y CHO no se separan de H. CH3 queda por debajo sin llegar a dos errores estándar. El etilo hacia la punta encaja claramente peor.

## P2d: señuelos frente a las curvas puntuales — CUMPLE con el residuo en la fila del instrumento; la correlación de alturas no es robusta (v3, 10:02)

Código: `scripts/p9_senuelos_curvas.py`, bloques `senuelos_curvas` y `senuelos_curvas_remuestreo`. Tablas: `results/tables/p9_senuelos_curvas.csv` (114 filas), `p9_senuelos_curvas_resumen.csv`, `p9_senuelos_curvas_remuestreo.csv`. Figura: `results/figures/p9_senuelos_curvas.png`. Registro: `sims/paquete2/p9_senuelos_curvas_v3.log`. Corridas anteriores en `sims/paquete2/p9_senuelos_curvas_resumen_corrida1.csv` y `_corrida2.csv`. **Auditado** (notas, resúmenes y código, 10:10–10:15); esta versión incorpora las correcciones.

Criterio (fijado en `informes/PLAN_VIGENTE.md` antes de correr): por métrica, cada candidata con lo mejor de 2 caras × 3 amplitudes; «discrimina» si la molécula del artículo queda entre los 3 primeros de 19.

Qué cambió tras las revisiones, y por qué:
- **Amplitud del instrumento.** ppafm usa amplitud pico a pico (D19); si los 50–70 pm son cero a pico (supuesto sin confirmar), la fila del instrumento es 1,25 Å y no 0,5 Å.
- **Filas de 0,5 Å.** No son comparables entre candidatas: en la corrida 2 el desfase quedaba en el borde (+1,5 Å) en 27 de las 38 filas (`sims/paquete2/p9_senuelos_curvas_corrida2.csv`). Según la revisión de código, que amplió el intervalo hasta 3,0 Å en una prueba (`sims/revision/p9sc_offs.py`), el límite real lo pone el tope de la pila simulada (`z_barrido_A` = 12,5 Å), que el script no marca; en la v3 la columna `desfase_en_el_borde` ya no lo detecta. Con A = 0,5 Å el objetivo queda 2.º (registro v3), pero esa fila no se usa. Ampliar el intervalo (a −1,5…+2,5 Å) no cambia las filas de 1,25 y 2,0 Å.
- **Remuestreo.** Ahora se hace solo en la fila de 1,25 Å. Se descartan las muestras con menos de 5 curvas distintas (antes, el 44 % tenía 4 o menos y la correlación se calculaba con 3–4 puntos). El objetivo cuenta como último si su métrica sale NaN, y los empates cuentan en su contra. Se añade un dejar-una-curva-fuera.

Observado:
- Lo mejor de las 6 combinaciones: residuo de la molécula del artículo 3,354 Hz (con A = 2,0 Å), puesto 1 de 19; `mol4_sin_COOH` 3,417.
- **Fila del instrumento (A = 1,25 Å):** molécula del artículo 3,396 Hz, puesto 1; `mol4_sin_COOH` 3,499; s07 3,699; pireno de control 3,761; s08 3,779. Ningún desfase en el borde. Correlación de alturas: 0,872, puesto 1; `mol4_sin_COOH` 0,854, s15 0,854, pireno de control 0,850.
- Remuestreo con A = 1,25 Å (2000 muestras válidas, semilla del proyecto; pose y desfase fijos): con el residuo, la molécula del artículo es 1.ª en el 99,6 % y está entre las 3 primeras en el 100 %; dejando fuera cualquier curva, sigue 1.ª. Con la correlación de alturas: 1.ª en el 26 %, entre las 3 primeras en el 68 %; dejando una curva fuera, su puesto va del 1 al 10.
- Ninguna candidata baja del umbral de reproducción de P1b (2,75 Hz).

Evaluación: **cumple** con el residuo, y es estable frente a qué curvas entren. Con la correlación de alturas también cumple en la letra, pero ese puesto no es robusto y no lo uso.

Interpretación:
- El residuo de las curvas Δf(z) es la primera medida del proyecto que pone a la estructura del artículo por delante de todos los señuelos de forma estable. La imagen (N1) la deja 2.ª con la amplitud del instrumento, con márgenes indistinguibles de cero.
- **Es compatible con el esqueleto propuesto; no lo establece.** La segunda candidata es la misma molécula sin el COOH (a 0,10 Hz en la fila del instrumento), así que no dice nada del grupo carboxilo. El primer señuelo sin relación queda a 0,30 Hz. No hay una incertidumbre del residuo independiente de la pose con la que comparar esos márgenes.
- El remuestreo es optimista: deja fijas la pose y el desfase elegidos con todas las curvas, y no incluye la incertidumbre de colocación de los puntos (deriva).
- Ninguna candidata reproduce las curvas: la comparación es relativa, entre candidatas, con un mismo modelo al que le falta atracción. Si ese defecto afectara de forma distinta a moléculas de distinto tamaño, el orden podría cambiar. No lo he comprobado.
- Hay circularidad parcial: la pose de cada candidata sale del registro sobre la pila de imágenes, con la misma regla para las 19. La altura medida del pozo sale de la curva sin restar el fondo del sustrato, igual para todas.

## P2e: validación con una molécula conocida (PTCDA) — cumple en la letra; el perileno, su esqueleto sin anhídridos, puntúa 0,030 por encima (10:32; interpretación corregida tras la auditoría de las 10:36)

Código: `scripts/p10_validacion_ptcda.py`, bloque `validacion_ptcda`. Datos: `data/raw/bnlbox_2026/` (zip de BNL Box, carpeta PTCDA, barrido 1342, PTCDA sobre Ag(111), una sola altura; manifiesto en `data/processed/bnlbox_2026_MANIFEST.csv`). Tablas: `results/tables/p10_validacion_ptcda.csv` (144 filas), `p10_validacion_ptcda_resumen.csv`. Figura: `results/figures/p10_validacion_ptcda.png`. Registro: `sims/paquete2/p10_ptcda.log`; primer intento anulado en `p10_ptcda_intento1_mascara_vacia.log`. **Auditado** (notas, 10:36). Revisión de código: solo consta un hallazgo, que el puesto podría depender de la máscara; se mide con `scripts/p10b_sensibilidad_mascara.py` (relanzado a las 10:43).

Criterio (fijado en `informes/PLAN_VIGENTE.md` antes de puntuar): PTCDA entre las 3 primeras de 24 con la ZNCC local, con el mismo espacio de búsqueda que N1; se informa aparte su puesto entre las 5 de su familia. Cambios hechos antes de puntuar: se añadieron cuatro señuelos de la familia de PTCDA, y la máscara de la molécula se calcula con un solo corte (con la regla de N1, de 2 cortes, salía vacía y la primera corrida no valía).

Observado:
- La ventana medida (Topo = z_setpoint = −7,7 Å) ocupa 221 × 186 px con paso de 0,125 Å; se remuestreó al paso de la simulación (0,137 Å). La máscara cubre molécula y halo (comprobado a ojo sobre la imagen; su área no está en el registro).
- ZNCC local, lo mejor de 2 caras × 3 amplitudes: perileno 0,645, s01 0,645, **PTCDA 0,615 (puesto 3 de 24)**, PTCDI 0,588, s03 0,559, s16 0,555, pireno de control 0,547; el ácido perilentetracarboxílico 0,539 (10.º) y NTCDA 0,377 (23.º). La molécula 4 del artículo queda 15.ª (0,505).
- Con la amplitud del instrumento (1,25 Å, si los 50–70 pm son cero a pico): el mismo orden en cabeza (perileno 0,640, s01 0,640, PTCDA 0,610).
- La molécula 4 y su versión sin COOH empatan aquí (0,505 las dos), como era de esperar para moléculas ajenas a la imagen.
- No hay curvas puntuales de PTCDA en la carpeta (solo la imagen y su topografía): la parte (2) del criterio no se puede aplicar.
- **s01 es perileno**: el mismo SMILES canónico (comprobado con RDKit) y las mismas puntuaciones. Entre moléculas distintas, PTCDA es 2.ª, por detrás de su propio esqueleto sin los dos grupos anhídrido (diferencia de 0,030). Entre las 5 de su familia, 2.ª.
- La altura de ajuste no toca el borde de la pila simulada en ninguna de las 144 filas.
- En la imagen medida, los dos puntos brillantes de los extremos están en esquinas opuestas de la molécula, no en las cuatro esquinas: la imagen no tiene la simetría de una PTCDA plana.

Evaluación: **cumple en la letra** (puesto 3 ≤ 3). Contando el duplicado como una sola molécula, PTCDA es 2.ª.

Interpretación:
- **El método reconoce el esqueleto de una molécula conocida, pero no la distingue de ese esqueleto sin sus grupos funcionales:** el perileno puntúa 0,030 por encima de PTCDA. No hay estimación del ruido de esa diferencia (una imagen, una altura), así que no sé si es significativa.
- No es un patrón demostrado. En la molécula 4, la versión sin COOH queda por encima en imagen por 0,012 (indistinguible de cero, N1), pero en las curvas la estructura completa queda por delante (P2d, 3,396 frente a 3,499 Hz). En el sitio (N5) tampoco hay sesgo visible hacia R = H: con 1,25 Å, NH2, SH, OH y CN puntúan por encima de H en la cara «abajo», y OH en la «arriba». *(Una primera redacción afirmaba un sesgo general hacia la ausencia de grupo y lo extendía al sitio; la auditoría mostró que las tablas lo contradicen.)*
- Lo que sí establece: en el único caso conocido probado, el método no ha demostrado distinguir un grupo funcional de su ausencia.
- Causas posibles de la ventaja del perileno, sin comprobar: (a) geometría de fase gas plana, cuando PTCDA sobre Ag(111) puede no ser plana (la asimetría de la imagen apunta a una distorsión, una inclinación o una punta asimétrica); (b) la métrica premia el contraste de los anillos, que comparten las dos moléculas, y un rasgo mal reproducido (los oxígenos) resta más de lo que suma; (c) la atracción de largo alcance que le falta al modelo (P1b). Lo separaría simular PTCDA adsorbida (losa de Ag(111)) o inclinada, estimar el ruido de la ZNCC con varias imágenes, o repetir con H2Pc y TOAT.
- Limitación: una sola imagen a una sola altura. En la molécula 4 se usan 11 cortes.

## P2e, sensibilidad a la máscara (11:02) — el orden PTCDA/perileno depende de la máscara

Código: `scripts/p10b_sensibilidad_mascara.py`, bloque `validacion_ptcda_mascara`. Tabla: `results/tables/p10b_sensibilidad_mascara.csv`. Registro: `sims/paquete2/p10b_mascara.log`. Origen: la revisión de código de P2e. Prueba posterior: ninguna erosión se fijó de antemano como la buena. Amplitud del instrumento (1,25 Å); 23 candidatas distintas (s01 = perileno, deduplicada); espejo libre también en el afinado.

Observado (ZNCC local, mejor de 2 caras):
| Erosión de la máscara | Área | PTCDA | Perileno | Puesto de PTCDA |
|---|---|---|---|---|
| 0 px | 13 790 px | 0,610 | 0,642 | 2.º de 23 |
| 7 px (≈1 Å) | 10 575 px | 0,625 | 0,649 | 2.º |
| 15 px (≈2 Å) | 7 677 px | **0,702** | 0,667 | **1.º** (PTCDI 2.º, 0,673) |

Interpretación:
- La ventaja del perileno viene del borde de la máscara (halo y silueta): al quedarse con el interior, PTCDA pasa a 1.ª y PTCDI, que también tiene grupos en los extremos, sube a 2.ª. Coherente con la causa (b) propuesta en P2e: la métrica premia lo que comparten las dos moléculas en el contorno.
- No permite decir que el método distingue los anhídridos: es una de tres máscaras, elegida después, con una sola imagen y sin estimación de ruido. Lo que sí dice es que la conclusión «el perileno gana» tampoco es robusta.
- Consecuencia práctica, para quien siga: fijar de antemano una máscara de interior y comprobarla en otra molécula conocida (H2Pc o TOAT, A9).

## A9: descriptores por átomo en moléculas conocidas — la imagen NO separa el elemento; Δf sí sigue a la densidad DFT (12:05; revisado a las 12:20)

Pedido por Peter (D20): analogía con huellas o descriptores tipo QSAR que relacionen la imagen con QTAIM y la estructura electrónica. Criterio en `informes/PLAN_VIGENTE.md` (A9), fijado antes de medir, con precisiones añadidas a las 11:30 y 11:59, también antes de medir.

Código: `scripts/p11_orca_conocidas.py`, `p12_registro_conocidas.py`, `p13_cubos_conocidas.sh`, `p13_descriptores_atomo.py`; configuración `configs/pilas_conocidas.yaml`, `configs/conocidas_inventario.yaml` y bloques `conocidas_*` de `configs/simulacion.yaml`. Tablas: `results/tables/conocidas_*`, `p12_registro_conocidas.csv`, `p12_poses_conocidas.json`, `p13_descriptores_atomo.csv`, `p13_separacion_elemento.csv`, `p13_correlaciones_dft.csv`, `p13_clases_simetria.csv`, `p13_info.json`. **Revisión de código hecha (12:20):** ningún error que cambie las cifras; colocación de los átomos, orden atómico, Kabsch, normal, cargas de Hirshfeld, cubos y puntos críticos comprobados ejecutando. Un problema estadístico, abajo.

Datos y estructuras:
- H2Pc sobre Au(111): pila de 8 cortes (Z −35,3 a −34,6 Å, paso 0,1 Å), ruido 0,24 Hz. Estructura de PubChem (CID 86280045, C32H18N8).
- TOAT sobre Au(111): pila de 8 cortes (Z 14,05 a 14,95 Å), ruido 0,12 Hz. Estructura construida a partir del nombre que dan Kurki 2024 y Hapala 2016 (1,5,9-trioxo-13-azatriangulene, C21H9NO3); **no verificada en una base de datos**.
- TOAT-Cl-2Br (14 cortes) queda fuera: no encuentro su estructura en una fuente.
- DFT con los niveles de D9 (r²SCAN-3c; ωB97X-D4/def2-TZVP con cargas de Hirshfeld), QTAIM con Multiwfn, cubos de densidad y potencial (malla de calidad media y baja). Fase gas.

Observado, colocación:
- Mejor pose (ZNCC local): H2Pc 0,390 (cara «abajo», A = 0,5 Å); TOAT 0,754 (cara «abajo», A = 0,5 Å).
- La mejor pose distinta puntúa igual o casi (0,390 y 0,749), pero asigna los mismos elementos a los mismos sitios en el 100 % de los átomos pesados en las dos moléculas: son equivalentes por la simetría de la molécula. Criterio (3): no se excluye ninguna.
- Residuo de la transformación afín: 0,78 px (H2Pc) y 0,44 px (TOAT).

Observado, criterio (1), separación del elemento (heteroátomo frente a carbono; entrenar con una molécula, probar en la otra):
| Variables | Prueba en H2Pc (n = 40, 8 N) | Prueba en TOAT (n = 25, 1 N + 3 O) |
|---|---|---|
| Δf y −LoG en el corte central (imagen) | AUC 0,47 [0,26–0,69] | AUC 0,41 [0,13–0,70] |
| Distancia al centroide (geometría) | 0,13 [0,03–0,28] | 0,36 [0,05–1,00] |
| Vecinos pesados (geometría) | 0,75 [0,67–0,83] | 0,82 [0,33–1,00] |

- Media por elemento de Δf en el corte central: H2Pc C −6,31 Hz, N −6,63 Hz; TOAT C −12,97, N −15,72 (un átomo), O −14,81 Hz.

Observado, criterio (2), relación con la estructura electrónica (Spearman sobre los 65 átomos, descriptores estandarizados dentro de cada molécula; 36 parejas, corrección de Holm):
- Sobreviven a la corrección dos: **Δf en el corte central frente a la densidad a 3 Å sobre el átomo, ρ = 0,54 [0,33–0,70]**, y frente a la elipticidad media de los enlaces del átomo, 0,53 [0,32–0,68]; p de Holm < 0,001 en las dos.
- Por molécula: Δf–densidad, 0,45 en H2Pc y 0,71 en TOAT.
- En H2Pc la densidad a 3 Å sigue casi exactamente a la distancia al centroide (0,92); en TOAT, no (0,11).
- Las demás parejas (carga de Hirshfeld, potencial electrostático, ρ y ∇²ρ en los puntos críticos, corriente) no sobreviven a la corrección.

Interpretación:
- **Criterio (1): no cumple.** Con una imagen de Δf y punta sin carga, los descriptores de la imagen no separan heteroátomos de carbonos en una molécula que no se usó para ajustar (AUC compatible con 0,5 en las dos direcciones). El número de vecinos pesados, que es pura conectividad, separa mejor (0,75 y 0,82): lo que distingue a estos heteroátomos es dónde están en el grafo, no cómo se ven.
- **Criterio (2): hay una relación, pero no es la del elemento.** Δf a altura intermedia sigue a la densidad electrónica que la punta encuentra sobre cada átomo, como se espera si el contraste viene sobre todo de la repulsión de Pauli. Es el análogo de un descriptor «tipo QSAR» que sí funciona, pero describe densidad local, no identidad atómica. En H2Pc puede estar mediado por la posición radial; en TOAT no lo parece. Los 65 átomos no son independientes (vecinos comparten píxeles y densidad), así que los intervalos son optimistas.
- La carga de Hirshfeld y el potencial electrostático, que son lo que más separaría N de O, no aparecen en la imagen con punta sin carga. Coherente con N9 y con la literatura que recurre a dos puntas o a KPFM para eso (Oinonen 2022, Schulz 2018).
- Consecuencia para el reto: distinguir el tipo de átomo de un sustituyente necesitaría electrostática (otra punta, carga de la punta modelada, o KPFM) o una corriente con contraste químico; con estos datos de Δf, no.
- **Corrección tras la revisión (12:20): pseudorreplicación.** Los 65 átomos no son 65 observaciones: la simetría los agrupa en 11 clases (H2Pc) y 7 (TOAT), con descriptores DFT idénticos dentro de cada clase. Los p, la corrección de Holm y los intervalos de arriba son demasiado estrechos. Con las medias por clase (comprobado por mí, `p13_clases_simetria.csv`): Δf en el corte central frente a la densidad a 3 Å, **ρ_s = 0,86 (n = 18 clases, p = 5e-6)**; por molécula, 0,84 (H2Pc, n = 11) y 0,93 (TOAT, n = 7); frente a la elipticidad, 0,75 (p = 4e-4). Controlando la distancia al centroide y los vecinos pesados, la correlación parcial baja a 0,41 *(cifra del revisor, calculada por átomo)*. La relación se sostiene; su tamaño está inflado en parte por la posición.
- **El criterio (1) es aún más débil de lo que parece:** los heteroátomos son 3 clases en H2Pc (N de dos tipos en el anillo y el N interior) y 2 en TOAT (O y el N central). El clasificador se entrena con dos o tres heteroátomos distintos de verdad. El «no cumple» se mantiene, pero no prueba que la imagen no pueda separar el elemento: prueba que con estas dos moléculas no se ve.
- El código no calcula el «AUC medio» que pedía el criterio, sino el AUC por molécula de prueba; los dos son compatibles con 0,5. La columna `mayoritaria` es una exactitud; la referencia del AUC es 0,5.
- La columna de corriente se llama `I_mid_nA`, pero el archivo de BNL Box declara pA y su escala no está verificada para estos datos; no afecta (se estandariza por molécula).
- Pendiente de comprobar: la estructura de TOAT; la sensibilidad a la máscara y a la altura del corte elegido (el central se fijó antes, pero es uno de ocho).

## A8: auditoría de N6, N9, N11–N13 y N16 (12:50)

Auditor independiente (`auditor-rigor`) sobre las secciones de la madrugada; criterios en `informes/COLA_NOCHE.md`. No hubo secciones N14 ni N15. Las cifras de las tablas coinciden con las notas en todas las secciones; los problemas son de definición, de fuente y de incertidumbre. Lo comprobado por mí lleva *(comprobado)*; el resto es testimonio del auditor y queda marcado.

**Corrige N6 (DFT, línea «los tres sustituyentes quedan casi en el plano»).**
- La altura se midió con los átomos pesados contra el plano medio de todo el esqueleto, que incluye el anillo saturado. No es la «altura del átomo más alto del sustituyente» que pedía el criterio.
- Contra el plano local del anillo que lo lleva: el N de NH2 está a 0,06 Å y **sus dos H a −0,31 y −0,27 Å, del mismo lado: la amina es piramidal** *(comprobado, `sims/paquete3/orca/NH2/opt.xyz`)*. O, S y sus H quedan en el plano (≤ 0,005 Å, según el auditor).
- Interpretación: el único sustituyente de los cuatro que se sale del plano es NH2, por sus hidrógenos. Es justo el tipo de grupo del entregable 3. Con punta de CO, 0,3 Å de H son poca cosa frente a los ~1 Å del etilo, y la imagen no separó NH2 de H; no cambia el empate.
- «Las simulaciones con xTB no deberían cambiar» es una inferencia sin prueba (no se simuló con la geometría DFT). Poincaré–Hopf es condición necesaria, no prueba de que estén todos los puntos críticos.

**Corrige N13 (curvas puntuales).**
- Los cocientes curva/imagen ≈ 1000 que da la nota no salen del script: `p7_vpdata_M4.py` compara con el primer corte de la pila (barrido 731, 3,5 h antes), y su tabla da otros cocientes (p. ej. −19,17 pA / −0,0158 = 1216 en la curva 7) *(comprobado)*. Los ~1000 se calcularon contra la imagen 748 a mano, sin guardarlo. **La conclusión «la corriente está en nA» se sostiene por D18 (Percy Zahl), no por este cálculo.**
- El desplazamiento de 2,7 Å no tiene registro propio; el de `sims/paquete2/p8_calibracion.log` da (9,1; 17,4) px, 2,69 Å frente a 2,71. La magnitud se mantiene, sin incertidumbre formal.
- «Ninguna curva cae sobre el sitio» descansa en una corrección de deriva hecha a mano. Sin corregir, la curva 4 está a 0,74 Å del sitio *(comprobado, `p7_vpdata_M4.csv`)*; con la corrección, a unos 2–3 Å (esta nota decía 3, P2b dice 2). Corregido en los dos resúmenes: ahora dicen que no se sabe.
- La dispersión de 0,7 Å en la altura del mínimo puede llevar deriva vertical entre curvas (14 curvas en unos 15 min); no se estimó. La curva del barrido 728 se mezcló con las del 748.
- Menores: Δf lejano no es +5,5 Hz en todos los archivos de M5 (un canal muerto en 756); no se reportó la constante de decaimiento de I(z).

**Corrige N9 y N16 (sensibilidad a la carga de la punta y a la deriva).**
- Las diferencias con H se dieron sin su incertidumbre, aunque las tablas traen `dif_sd` y `ee_min`. Según el auditor, el error es del orden de las diferencias citadas (≈ 0,01), y el ee por corte supone cortes independientes, que no lo son.
- «Empate» no tenía umbral fijado antes. En N9 (cara «abajo», punta cargada) NH2 supera a H por +0,008 a +0,010 con 8–9 de 11 cortes a favor; en N16, NH2–H llega a 0,011. Lectura correcta: **NH2 tiende a puntuar algo por encima de H, sin que la diferencia supere a su propio error**; sigue sin ser una asignación.
- Con la punta cargada también cambian SH y CHO, no solo NH2, y la pose se reajustó (el centro del sitio se movió 2–4 px): el efecto de la carga está mezclado con el del recorte.

**Menores.** N11: la pose se ajustó con toda la pila y la figura usa un solo corte; falta en ella la advertencia de que una línea nítida con punta CO no es un camino de enlace. N12: son 19 706 filas pero 14 167 fórmulas distintas. En N11, N12 y N16 el criterio y el resultado entraron en el mismo commit: no se puede verificar que el criterio fuera previo.

Efecto en los entregables: solo la frase de las curvas puntuales en los resúmenes (corregida). La escala en nA (D18), la deriva de unos 2,7 Å y el empate del sitio se mantienen.

## B1–B3 (16-12, tarde): detectabilidad, biblioteca con molestos y el método del sitio en moléculas conocidas

Pedido por Peter (D21). Criterios en `informes/PLAN_VIGENTE.md` (B1–B3), fijados a las 13:30 antes de calcular. Una revisión de código (18:38) retiró las primeras versiones de B1 y B2; la corrección de B1 se fijó antes de recalcular. Lo de la primera versión queda abajo, tachado en el sentido de «no usar».

### B3: el método del sitio en TOAT y H2Pc medidas — la verdad queda 1.ª en las 12 poses; fuera del ruido, solo frente a S y CH2 (18:45; revisado 18:58)

Código: `scripts/p15_sitio_conocidas.py`, bloque `sitio_conocidas`. Tablas: `results/tables/p15_sitio_conocidas.csv` y `_cortes.csv`. Registro: `sims/paquete4/p15_sitio.log`. La verdad re-simulada coincide con la de p12 a 0,02 Hz (TOAT) y 0,04 Hz (H2Pc). **Revisión de código en curso.**

Observado (ZNCC media del sitio sobre los 8 cortes; diferencia verdad − candidata ± sd entre cortes, cortes a favor de la verdad):
- **TOAT, carbonilo** (pose primaria: cara «abajo», A = 0,5 Å; ZNCC global 0,754): O 0,783; NH 0,777 (+0,006 ± 0,010; 5/8); CH2 exocíclico +0,027 ± 0,022 (7/8; en las otras poses, +0,04 a +0,06); S 0,615 (+0,168 ± 0,168; 8/8); CH2 sp3 0,553 (+0,231 ± 0,224; 7/8).
- En las 6 combinaciones de cara y amplitud, **O queda 1.º siempre**. Frente a NH la ventaja va de +0,006 a +0,025 y supera su sd solo en «arriba» 1,25 y 2,0 Å (8/8 cortes).
- **H2Pc, N meso** (pose primaria «abajo», 0,5 Å; ZNCC global 0,390): N 0,719 frente a CH 0,702 (+0,016 ± 0,020; 6/8). En las 6 combinaciones, **N queda 1.º siempre** (+0,007 a +0,016); supera la sd en «abajo» 1,25 y 2,0 Å (8/8 cortes).

Evaluación del criterio (pose primaria): **TOAT y H2Pc: «compatible, no identificada»**. La verdad queda 1.ª, pero su ventaja frente a la segunda (NH en TOAT, CH en H2Pc) no supera la dispersión entre cortes.

Interpretación:
- Es la primera prueba sobre **datos medidos** con respuesta conocida, y el método no se equivoca nunca de candidata en 12 de 12 poses. Pero solo descarta con margen los cambios grandes: S (radio de van der Waals mayor) y CH2 sp3 (sale del plano). O frente a NH y N frente a CH, que es justo la distinción de elemento con geometría casi igual, quedan dentro del ruido entre cortes.
- Coincide con A9 (la imagen sigue a la densidad, no al elemento) y con B1: con punta de CO neutra, un cambio de elemento sin cambio de forma apenas cambia la imagen.
- La probabilidad de acertar 12 de 12 por azar no se puede calcular así: las 12 poses comparten datos y no son independientes.
- Revisión de código (18:58): sin errores que cambien el orden; candidatas bien superpuestas (átomo cambiado a 0,06–0,41 Å del sitio) y recorte sobre el carbonilo y el N meso en la imagen medida. Cautelas: (i) la pose se ajustó con la verdad, aunque girarla ±1,5–3° no cambia el orden; (ii) **el veredicto depende de la pose primaria**: con A = 1,25 o 2,0 Å la ventaja frente a CH (H2Pc, «abajo») y frente a NH (TOAT, «arriba») sí supera la dispersión, con 8/8 cortes; como la amplitud de estas medidas no se conoce, «compatible, no identificada» es la lectura prudente; (iii) C=NH (E/Z) y los tautómeros de H2Pc-CH tienen un solo confórmero.

### B1 v3: cota de detectabilidad, por pliegue y con el contraste normalizado (18:58)

Código: `scripts/p14_detectabilidad.py` (`part1_v2(v3=True)`, opción por defecto). Tablas: `results/tables/p14_detectabilidad_v3.csv`, `p14_esp_xtb_frente_dft.csv`. Segunda revisión de código: la v2 medía en Hz sin normalizar y su dispersión intragrupo la dominaba la **escala** del contraste de la punta blanda (ZNCC 0,97 entre las dos puntas, pero normas muy distintas), a la que el método es insensible; y su criterio de «imagen repetida» (máx |dif| < 0,5 Hz) fundía confórmeros distintos. La v3 estandariza cada corte y deduplica por norma < 1 Hz. **Cambio posterior a ver la v2, declarado como tal.**

Observado:
- **9 distinguibles, 23 marginales, 13 indistinguibles** de 45 (mediana sobre caras, z0 y pliegues de d_molesto).
- Distinguibles: OCH3 frente a casi todos, H–COOH (2,69) y **H–CH3 (2,21)**.
- **NH2–OH 0,68 (indistinguible)**; H–OH 1,06 y H–NH2 1,39 (marginales); CH3–OH 1,99 y CH3–NH2 1,72 (marginales).
- Capa DFT, ya con los cuatro grupos centrados en el sitio: Spearman 0,64–0,94 y pendiente 0,18–0,48. **Ninguno fiable**: las cargas de xTB dan entre una quinta parte y la mitad del potencial ωB97X-D4 a 3 Å.

Interpretación:
- Con la métrica del método, la cota separa lo voluminoso o que sale del plano (OCH3, COOH, CH3 frente a H) y **no separa NH2 de OH** en ningún caso; H frente a OH y NH2 queda en la zona marginal. Es coherente con N5 (empate H/NH2/OH) y con la advertencia de PSJ.
- La cifra depende de cómo se defina la dispersión molesta (v2 daba 0/18/27 con otra métrica razonable). Lo robusto entre versiones es NH2–OH < 1 siempre, y que el ruido no es el límite.
- La electrostática de ppafm con cargas de xTB subestima mucho el potencial: las simulaciones con punta cargada (N9) no son un buen modelo de la carga de la punta.

### Versiones retiradas (no usar)

- **B1 v2 (18:47)**: 0 distinguibles, 18 marginales, 27 indistinguibles; sustituida por la v3 (métrica dominada por la escala del contraste de la punta blanda; deduplicación demasiado laxa).
- **B1 v1 (15:23)**: el potencial DFT de H, OH y SH se calculó alrededor del O del COOH, no del sitio (se usaba el átomo 0); y la dispersión mezclaba el pliegue del núcleo, que cambiaba al azar entre confórmeros, con el sustituyente. Sus cifras (1 distinguible, 27 marginales, 17 indistinguibles) no valen.
- **B2 (15:38)**: fuga. Los «confórmeros nuevos» c45 y c46 repiten imágenes de la biblioteca enriquecida (NH2, OCH3 y CN de c46 son idénticos a indep-43, comprobado: máx |dif| 0,03–0,05 Hz), porque xTB cae en 2–3 mínimos por grupo y otra semilla no da otro confórmero. La ganancia de +0,12 sale de esos grupos. **No hay resultado válido de B2.** Para rehacerlo: muestrear muchos más confórmeros, deduplicar y repartir los distintos entre plantillas, calibración y evaluación.

## C1: el sitio de M4 con la punta de Lieske 2025 (0,25 N/m) — sin asignación (19:35)

Motivo: la tesis de Lieske (2025, p. 48) simula con rigidez lateral 0,25 N/m; nuestro P1b ya la prefería. Criterio en `informes/PLAN_VIGENTE.md` (C1), fijado antes de correr. Código: `scripts/p4_aplicacion_sitio.py --punta 0.25 0.0`. Tablas: `results/tables/p4_aplicacion_M4_sitio*_k0.25_q0.0.csv`. Registro: `sims/paquete2/aplicacion_punta_blanda.log`. Sin auditar (mismo código que N9, ya revisado).

Observado (amplitud 1,25 Å, pose con los 11 cortes):
- Ajuste global algo mejor que con 0,5 N/m: ZNCC 0,4125 frente a 0,4054 (cara «abajo») y 0,3938 frente a 0,3853 («arriba»). No hay estimación de ruido para esa diferencia.
- Cara «abajo»: mejor NH2 (0,907); a menos de una sd entre cortes quedan H, CH3, OH, CHO, COOH, OCH3 y CN. SH (0,902) y C2H5 (0,708) quedan a más de una sd.
- Cara «arriba»: mejor OH (0,922); a menos de una sd, H, CH3, C2H5, SH, CHO, OCH3 y CN.
- Diferencias del mejor con H: +0,012 ± 0,015 (abajo) y +0,006 ± 0,010 (arriba).

Interpretación:
- **No se asigna grupo** (criterio C1). Con la punta más blanda el orden en cabeza cambia poco respecto de N5 v2 (allí NH2 y OH también encabezaban cada cara) y el empate con H persiste.
- Como la cara de apoyo no está determinada, ningún grupo queda descartado en las dos a la vez: la lectura prudente sigue siendo la de N5 v2, empate entre H, NH2 y OH, con el resto sin descartar formalmente a esta amplitud.
- La mejora del ajuste global con 0,25 N/m es pequeña y sin barra de error; no basta para cambiar la punta del método.

## C2: electrostática con el potencial DFT y punta dz² — ayuda poco; NH2–OH sigue marginal (v3, 02:25, 17-12)

Criterio en `informes/PLAN_VIGENTE.md` (C2), fijado antes de calcular. Código: `scripts/p17_elec_dft.py`, `p17_esp_malla.sh`, `p18_elec_dft_analisis.py`. Tablas: `results/tables/p18_*` (v3). Registros: `sims/paquete3/elec_dft/*_v3.log`; versiones anteriores en `v1_sin_resta_nuclear/` y `v2_nucleos_fuera_del_cubo/`.

Cómo se hizo: potencial ωB97X-D4/def2-TZVP de H, NH2, OH y SH (Multiwfn, malla de 0,45 Å en el marco DFT, molécula ± 9 Å); la parte nuclear Z/r se resta antes de interpolar y se suma analítica en la malla de 0,1 Å de ppafm; potencial nulo fuera del cubo; cambio de marco por Kabsch a las simulaciones v3 (RMSD 0,04–0,06 Å); geometría r²SCAN-3c; punta dz² con coeficiente −0,1 (cuadrupolo en la normalización de ppafm, σ = 0,7 Å, como Lieske 2025, p. 48) y, como control, 0 en la misma malla; rigideces 0,25 y 0,5 N/m.

Comprobaciones y correcciones:
- La vía (malla → XSF → ppafm) reproduce el campo de cargas puntuales de ppafm (r = 0,99). Con cube, ppafm 0.4.1 traspone el campo: se usa XSF en eV.
- Signo (punta s en los dos lados, DFT frente a xTB): r = 0,37–0,56 a 3 Å y 0,67–0,87 a 4–5 Å en los 8 casos; pasa. El campo DFT es 2–4 veces el de cargas puntuales a 3 Å y 1,3–2 veces a 4–5 Å.
- Revisión de código: v1 interpolaba linealmente la singularidad nuclear (error ~15 % de Fz a 3 Å, distinto según Z) → v2 la resta; v2 dejaba núcleos desnudos fuera del cubo y su propia prueba de signo la paró → v3. Frente a v1, el campo de v3 cambia un 11 % a 3 Å y las conclusiones no cambian.

Observado (v3):
- (a) Separación en simulación (contraste normalizado; dispersión molesta = las dos rigideces), mediana [mín–máx]:
  - **NH2–OH: 1,45 [0,69–2,28] con el término dz² frente a 1,02 [0,58–1,67] sin él → marginal** (umbral 2).
  - H–NH2 1,99 frente a 1,68; H–OH 1,27 frente a 1,13; con SH la separación baja (H–SH 2,08 frente a 2,41).
- (b) Pila real de M4, A = 1,25 Å, con el término dz²: **OH 1.º en las dos caras**. Sobre H: +0,006 ± 0,013 («arriba», 5/11 cortes) y +0,005 ± 0,007 («abajo», 10/11). Sobre NH2: +0,020 ± 0,020 (11/11) y +0,003 ± 0,006 (8/11). **No se asigna.**
- Ajuste global: 0,378 frente a 0,387 («arriba») y 0,399 frente a 0,406 («abajo»): algo peor con el término dz².

Interpretación:
- La electrostática DFT aumenta la separación NH2–OH (de 1,0 a 1,45) sin llevarla a la zona distinguible: aun con un modelo de punta como el de Lieske, NH2 y OH no se separan más allá de lo que mueve la rigidez de la punta.
- En la pila real OH encabeza en las dos caras solo con este término (sin él cada cara tenía otro líder), pero su ventaja sobre H está dentro de la dispersión entre cortes y el ajuste global empeora. **Bajo este modelo OH es el candidato más compatible, sin descartar H.** No es una asignación.
- Que el ajuste global empeore sugiere que el coeficiente −0,1 o la forma dz² no son los adecuados para esta punta; no se ajustaron.
- Cautelas: 4 grupos (los que tienen DFT); un confórmero por grupo; sin sustrato; la dispersión molesta solo incluye la rigidez (no es la misma métrica que B1 v3, que incluía confórmeros); las pruebas de signo de la v1 hechas a mano no tienen script (la de v3 sí, en `p18`).

## D1: mapa z* en el sitio de M4 — no distingue grupos (11:20, 17-12)

Criterio en `informes/PLAN_VIGENTE.md` (D1), fijado antes de calcular. Código: `scripts/p19_zstar_sitio.py`. Tabla: `results/tables/p19_zstar_sitio.csv`. Registro: `sims/paquete2/p19_zstar.log`. Sin auditar.

Observado:
- z* medido: en el recorte del sitio el 92 % de los píxeles cruza el mínimo; σ por ruido 0,012 Å (no incluye deriva).
- rms entre z* medido y simulado (forma, sin desfase), punta del método: casi todos los grupos entre 0,24 y 0,29 Å. Mejor NH2 (0,241, cara «arriba») y COOH (0,246, «abajo»); el segundo, a 0,001 y 0,003 Å.
- Cambio de la rms del mejor grupo entre variantes molestas (punta 0,25 N/m, −0,1 e, otro confórmero): 0,11 Å, unas 30–100 veces la ventaja.
- Solo se separan los extremos: C2H5 en «abajo» (0,66) y OCH3 en «arriba» (0,52).

Interpretación:
- **No se asigna** (criterio D1). El desajuste entre z* medido y simulado (~0,25 Å) es veinte veces el ruido y casi igual para todos los grupos: lo domina lo que el modelo no reproduce (atracción, deriva, geometría), no el grupo. El z* confirma, con otra observable, el límite de B1: solo los grupos voluminosos o que salen del plano se distinguen.

## E1: el método del sitio en M1 (molécula 13) — colocación poco fiable, sin conclusión (11:50, 17-12)

Criterio en `informes/PLAN_VIGENTE.md` (E1), fijado antes de correr. Sitio: tercer comodín del SMILES extraído (R sobre anillo aromático); los otros dos R en H (elección mía, anotada en la cola). Código: `p2_variantes_sitio.py` y `p4_aplicacion_sitio.py` con `--bloque _M1`; bloques `variantes_M1` y `aplicacion_M1` de `configs/simulacion.yaml`. Tablas: `results/tables/e1_*`. Registros: `sims/paquete5/*.log`. Sin auditar (mismo código que N5 v2, revisado; solo cambia el bloque de configuración).

Observado:
- Registro del esqueleto (R = H) sobre la pila de M1 (19 cortes), A = 1,25 Å: **ZNCC global 0,28 («arriba») y 0,29 («abajo»)**, frente a 0,39–0,41 en M4.
- Cara «arriba»: el sitio cae fuera de la ventana medida o pegado al borde; no hay puntuación.
- Cara «abajo»: ZNCC del sitio entre 0,28 (OCH3) y 0,58 (COOH), frente a ~0,9 en M4; COOH 1.º y H 2.º (+0,039 ± 0,270, 9/19 cortes). Las sd entre cortes (0,21–0,49) son del orden de las propias puntuaciones; varios grupos eligen el desfase de altura en el borde de la búsqueda (±0,5 Å).

Interpretación:
- **Criterio E1: no se asigna, y la colocación se declara poco fiable** (ZNCC global < 0,3 en las dos caras). Con un esqueleto que no encaja bien con la imagen, comparar grupos en un sitio no tiene sentido: la puntuación mide sobre todo el desajuste del resto de la molécula.
- Causas posibles, sin comprobar: la estructura extraída para la molécula 13 es tentativa en el propio artículo (tres R sin resolver y un aldehído posible); dos de los tres R se pusieron en H; la molécula tiene dos centros sp3 y un enlace biarílico que pueden girar.
- Lo que sí aporta: el flujo se aplica a otra molécula sin cambiar código y su propio control (la ZNCC global) avisa cuando el resultado no es interpretable.

## A-FDBM v2: modelo de densidad completa — mejora el encaje en H2Pc y TOAT (validación, 12:56, 17-12)

Corrección de la v1 (revisión de código): fuerzas de Pauli = −∇E por diferencias centradas (las de ppafm por FFT oscilaban vóxel a vóxel) y A = 12 pasado explícitamente al barrido. Resto igual. Tabla: `results/tables/p20_validacion_conocidas.csv` (v1 en `sims/paquete6/v1_fuerzas_fft/`).

Observado (ZNCC local, mismo registro restringido para los dos modelos, sin electrostática):
- **TOAT: FDBM 0,83–0,85 frente a LJ 0,72–0,75 en las 6 combinaciones** (+0,09 a +0,12).
- **H2Pc: FDBM 0,392–0,396 frente a LJ 0,386–0,393 en las 6** (+0,002 a +0,008).
- **Criterio (2): cumple** (mejor en la mayoría de combinaciones de las dos moléculas) → el FDBM se aplica a M4 (en curso).

Interpretación:
- Con la repulsión calculada desde la densidad DFT real, TOAT (con sus tres C=O) se reproduce claramente mejor. En H2Pc la mejora es mínima: su encaje lo limita otra cosa (la ZNCC no pasa de 0,39 con ningún modelo; hay un adsorbato al lado y quizá otra geometría adsorbida).
- Es la primera vez que un cambio de modelo mejora el encaje con datos medidos de forma clara. Coherente con Lieske (2025, p. 58), que atribuye el contraste que la partícula sonda no reproduce a la densidad completa.

### A-FDBM v2, paso (3): el sitio de M4 con el modelo de densidad completa (14:08, 17-12)

Pauli FDBM (−∇E, A = 12, β = 1,2) + vdW D3 + la electrostática de C2 (potencial DFT, punta dz² con coeficiente −0,1); control: el mismo FDBM sin electrostática. H, NH2, OH y SH, dos caras, rigideces 0,25 y 0,5 N/m. Tablas: `results/tables/p20_fdbm_separacion*.csv`, `p20_fdbm_sitio_M4.csv`. Registro: `sims/paquete6/analizar_m4.log`. Criterios: los de C2.

Observado:
- (a) Separación en simulación (métrica de C2: contraste normalizado, dispersión = las dos rigideces), mediana: **con FDBM + electrostática todas las parejas superan 2: NH2–OH 2,42, H–OH 2,12, H–NH2 2,13** (con LJ + electrostática, C2: 1,45, 1,27, 1,99). Sin electrostática, el FDBM solo da NH2–OH 1,22, H–OH 1,07.
- (b) Pila real de M4, A = 1,25 Å, FDBM + electrostática: **H 1.º en las dos caras**; OH a +0,008 ± 0,022 («arriba», 8/11) y +0,021 ± 0,040 («abajo», 9/11); NH2 a +0,012 ± 0,012 («arriba», 10/11) y +0,021 ± 0,048 («abajo»). **No se asigna** (criterio C2-b: OH no se separa).
- FDBM sin electrostática: OH 1.º en las dos caras, H a +0,006 ± 0,011 y +0,000 ± 0,007.
- Ajuste global de M4: FDBM sin electrostática 0,383/0,404 (igual que LJ, 0,387/0,406); con el término dz² baja a 0,331/0,347.

Interpretación:
- **En simulación, con la repulsión de densidad completa y una electrostática realista, los cuatro grupos se vuelven separables** (primera vez que NH2–OH pasa de 2). El límite que medimos en B1/C2 era, en parte, del modelo de repulsión de partícula sonda.
- **En la pila medida, aun así, no se asigna:** H y OH siguen dentro de la dispersión entre alturas; NH2 queda algo por detrás en una cara. Además, el término electrostático empeora el encaje global, así que su intensidad o su forma (−0,1, dz²) no son las de esta punta; con ese término mal calibrado, el orden en el sitio no es fiable.
- Lectura defendible: el modelo ya distingue los grupos; los datos no, porque la punta real (rigidez y carga) no está calibrada. Calibrar la punta en una molécula conocida medida con ella es el paso que decide.
- Revisión de código (14:30): sin errores que cambien cifras (−∇E, A = 12 una vez, recorte de M3, SMILES de la molécula 2 comprobados ejecutando). Matices que acotan lo anterior: «todas las parejas separables» vale solo con el término electrostático (sin él, NH2–OH 1,22 y mínimos por debajo de 1) y frente a una única fuente de dispersión (la rigidez de la punta, no la altura ni A); la mejora del FDBM en H2Pc (+0,003 a +0,008) no tiene estimación de ruido.

## A-FDBM v1 (RETIRADA, ver v2): modelo de densidad completa — empeora el encaje en H2Pc y TOAT (12:10, 17-12)

**Retirada a las 12:45 por la revisión de código:** las fuerzas de Pauli derivadas por FFT oscilaban de signo vóxel a vóxel y A quedó en 1, no en 12. Con fuerzas = −∇E y A = 12, el revisor obtuvo en TOAT/arriba 0,84 frente a 0,75 del LJ (sin comprobar en el resto). Lo de abajo queda como registro; no usar.

Criterio en `informes/PLAN_VIGENTE.md` (A-FDBM), fijado antes de cada paso. Código: `scripts/p20_fdbm.py`. Tablas: `results/tables/p20_validacion_conocidas.csv`. Registros: `sims/paquete6/*.log`. **Revisión de código en curso.**

Cómo: densidades ωB97X-D4/def2-TZVP (Multiwfn) de la muestra y de la punta (CO, O en el origen, C hacia +z), Pauli por solapamiento con A = 12 y β = 1,2 (ppafm 2024, sec. 2.2.4), corte de densidad 100, vdW D3 de ppafm; sin electrostática en la validación, igual que el LJ de referencia. ppafm aplica A dos veces si se deja el valor por defecto: aquí `conv-rho -A 1` y `Apauli 12` en params.ini.

Observado:
- Paso (1), convención: los máximos de la energía de Pauli a 3 Å quedan a 0,14 Å (mediana; máx. 0,43 Å) de los átomos y sin desplazamiento frente a la repulsión LJ (r = 0,92). Electrones integrados: 209,6 (esperados 208) en la muestra y 15,4 (14) en la punta. Pasa.
- Paso (2), validación (ZNCC local, mismo registro restringido para los dos modelos): **el FDBM puntúa peor que el LJ en las 12 combinaciones**. TOAT: 0,54–0,70 frente a 0,72–0,75; H2Pc: 0,25–0,35 frente a 0,39. La diferencia es mayor a amplitud pequeña (0,5 Å) y se reduce a 2 Å.
- **Criterio (2): no cumple → el FDBM no se aplica a M4.** Las simulaciones de M4 con FDBM que ya habían empezado se detuvieron.

Interpretación:
- Tal como está implementado (parámetros de ppafm ajustados frente a imágenes DFT, molécula en fase gas, sin sustrato), el FDBM no reproduce mejor las imágenes medidas de H2Pc y TOAT que el Lennard-Jones. Por tanto no puede usarse para afinar la distinción N/O en M4.
- No contradice a Lieske: su contraste N/C es en otra molécula y otro sustrato (heptazina sobre NaCl), y él tampoco lo reprodujo con el modelo de partícula sonda. Lo que muestra es que pasar a densidad completa, sin ajustar A y β ni la geometría adsorbida, no basta.
- Que la diferencia disminuya con la amplitud sugiere que el FDBM da un contraste más agudo de lo medido; con A y β ajustados a una molécula conocida podría cambiar (no hecho: requeriría fijar el ajuste antes de mirar M4).
- Pendiente: la revisión de código puede encontrar un error en unidades o en la colocación de la punta que explique parte de la diferencia.

## E2: el método del sitio en M3 (molécula 1) y M7 (molécula 2) (13:40, 17-12)

Criterio en `informes/PLAN_VIGENTE.md` (E2), fijado antes de correr. Estructuras por extracción vectorial del PDF (`configs/estructuras_pdf.yaml`): nº 1 completa (64 átomos pesados, tres R y un COOH; sitio = R del pireno, los otros dos en H); nº 2 con el enlace N–N de la piridazina añadido a mano (la extracción lo pierde bajo las etiquetas «N») y el OH que el artículo dibuja como tentativo como sitio. Pilas: `configs/pilas_extra.yaml` (M3: 23 cortes, recortados a los 17 hasta 3,9 Å porque la simulación cubre ~5,7 Å; M7: 12 cortes). Tablas: `results/tables/e2_*`. Sin auditar (mismo código que N5 v2; solo cambian configuración y el recorte de altura).

Observado:
- **M3 (nº 1): ZNCC global 0,16 («arriba») y 0,17 («abajo») → colocación poco fiable; no se interpreta el sitio** (criterio E2).
- **M7 (nº 2): ZNCC global 0,43 («arriba») y 0,36 («abajo»)**, el mejor encaje de esqueleto de las moléculas de Murchison probadas (M4: 0,39–0,41).
- Sitio de M7, A = 1,25 Å, 12 cortes: en «arriba» (la cara que mejor encaja) gana **H (0,844), con OH a +0,011 ± 0,027 (9/12)** y CN a +0,030 ± 0,056; se separan COOH (+0,12 ± 0,09, 12/12), OCH3 y C2H5. En «abajo» ganan OCH3 y CN (0,804), con C2H5, OH y SH a menos de una sd.
- **No se asigna** (el mejor grupo cambia con la cara).

Interpretación:
- El esqueleto de la molécula 2 propuesto en el artículo encaja con la imagen mejor que el de la 4; el de la 1 no encaja (0,16–0,17), como pasó con la 13 (0,28). Para dos de las cuatro moléculas probadas, el primer control del flujo (¿encaja el esqueleto?) ya dice que no tiene sentido mirar los grupos.
- En el sitio de la molécula 2, el OH que dibuja el artículo es compatible (empata con H en la cara que mejor encaja), pero no se distingue de H: el mismo límite que en M4.

## Tareas de la segunda tanda no hechas, y qué haría falta
- **N15, electrostática con el potencial DFT.** No hecha. Dos caminos: (1) potencial en malla con Multiwfn sobre toda la caja de simulación: por el tiempo medido con fenol (29 s para 133 000 puntos y 13 átomos), estimo del orden de una hora por molécula de 50 átomos, sin haberlo medido; (2) cargas ajustadas al potencial DFT (CHELPG) en lugar de las de xTB, mucho más barato. En ambos casos, ppafm espera la energía potencial del electrón (signo contrario al potencial electrostático) y su lector de cubos convierte de hartree a eV; hay que comprobarlo con una carga puntual antes de usarlo. Con cargas de xTB y punta de −0,1 e (N9) el empate H–OH no cambió.
- **N14, corriente en el sitio.** No hecha. Ahora que se sabe que los mapas están en nA y tienen un fondo de +1,07 pA, tiene más sentido.
- **N8, red preentrenada**, y **N10b, bibliografía.** No hechas.
- Propuesta nueva: usar las curvas puntuales como descriptor de altura (ver N13).

## Dudas abiertas
- Modelo de deriva en tres dimensiones. Lateral: anclas en los repetidos; M4 no tiene. Vertical: no sé todavía cómo medirla en ångström.
- Efecto de la amplitud de oscilación sobre z* (sin cuantificar).
- Por qué sube el nivel del sustrato con Z, y qué pasó en M5 entre #764 y #765.
- Franja en el borde superior de M5 #765.

## Falta para cerrar el paquete 1
- Modelo de deriva (espera a la revisión de código en curso).
- Verificación por Peter de los tres SMILES propuestos (`results/figures/estructuras_psj_comparacion.png`). Hasta entonces no se simula contra el experimento.
- Extracción del núcleo: cambiar de enfoque (comparar con la simulación de la estructura propuesta en lugar de extraer el grafo a ciegas) o aceptar el límite.
- Las dos auditorías, lanzadas y sin informe todavía.

## Coste
ORCA: unos 3 min de pared en total. Pilas y cuaderno: segundos. Coste de API: `/cost`.
