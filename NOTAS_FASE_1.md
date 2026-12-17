# Notas de la fase 1: reconocimiento del dataset (2026-12-15, servidor-calculo)

Fase de solo lectura. `data/raw/` verificado al final: `registrados 3272 | presentes 3272 | faltan 0 | nuevos 0 | alterados 0`.

## Qué se hizo
1. Dataset y manifiesto: hechos en la sesión anterior (Zenodo 18891055; Nextcloud pide contraseña).
2. Lector `src/afmstruct/io.py` ampliado con más metadatos (monitores de la PLL, servo z, pendientes, tiempo de barrido). 3 pruebas pasan (`pytest tests`).
3. `scripts/fase1_inventario.py` (parámetros en `configs/fase1.yaml`) → `results/tables/inventario.csv` (2042 imágenes, 0 errores de lectura), `inventario_barridos.csv` (337 barridos) y `pilas_z.csv` (58 grupos de ventana).
4. `scripts/fase1_galeria.py` → `results/figures/galeria/<M>_canales.png` (barridos × canales; no versionadas, 25 MB, se regeneran en 10 s) y `<M>_df_pila.png` (Δf a altura constante, versionadas).
5. `scripts/fase1_hoja_contacto.py` → `galeria/hoja_contacto_df.png`.
6. Relación carpeta ↔ Figura 10 del PSJ → `results/tables/mapeo_carpetas_fig10.csv`.
7. PDF: ver la sección final.

## Contenido del dataset
Observado:
- 3272 archivos. Bajo `MurchisonAcetonHRAFMMaps/`: 2042 `.nc` (GXSM, NetCDF3), 555 PNG y 552 PDF de vista previa, 40 `.vpdata` (espectroscopía puntual, texto; no analizados), 6 GIF, 3 MP4. Fuera: 65 tablas de fórmulas de FT-ICR MS (`*.mrt.txt`, `Formulas-CnHnNnOn-DBE-*.txt`), 4 CSV, `ReadMe.md` (solo describe las tablas de MS; no dice nada de las imágenes).
- 13 carpetas (M0–M11, M2b), 337 barridos, medidos entre el 30-01-2024 y el 05-02-2024 (usuario `percy`, sesión `20240117-Cu111-clean-MurchisonPAH`).
- Canales y unidad declarada en el archivo: `Xp-McBSP-Freq` (Δf, Hz; 342), `M-Xp-Topo` (Z, Å; 337), `Xp-MixmIn-0mITunnel` (corriente, "pA"; 300), `Ampl` ("mV"; 296), `Exec` ("mV"; 296), `Phase` (°; 296). Además 175 archivos derivados `FreqX1`, `ExecX1`, `FreqX1X1` sin metadatos de instrumento (imágenes procesadas por los autores; no se usan).
- Marco típico 330 × 330 px, 45 Å, píxel 0,1368 Å (1479 de 2042 imágenes). Resto: vistas generales de 60 a 900 Å. Rotación 0 y dirección `TopDown` en todas.
- Sesgo: 0,02 V en 1790 imágenes; 0,1 o 0,2 V en las vistas generales con realimentación.
- PLL: `FREQUENCY_CENTER` = 30 229 Hz; consigna de amplitud = 8 (sin unidad); controladores de amplitud y de Δf apagados según el archivo.
- Del artículo (sec. 2.x): qPlus con f0 = 30 210 Hz, k ≈ 1800 N/m, Q ~ 10 000; punta CO; Cu(111). El artículo **no** da la amplitud de oscilación (busqué "amplitude" y "oscillat" en el texto: sin resultados).

## Hallazgo principal: cada imagen es un mosaico
Observado:
- GXSM no borra el búfer entre barridos. Cada `.nc` contiene una **ventana recién medida** y, alrededor, píxeles de barridos anteriores (a otras alturas). Se ve en `M1_df_pila.png`.
- En los barridos a altura constante (`z_servo_CP = 0`: 294 de 337, de los cuales 290 tienen canal Δf), el canal `Topo` vale exactamente `z_setpoint` en los píxeles recién medidos. La máscara `|Topo − z_setpoint| < 0,002 Å` da un rectángulo lleno (relleno > 0,999) en 214 barridos; 199 quedan como «ventana completa» al exigir además que no haya píxeles saturados. *(Corregido el 2026-12-15 tras la auditoría: antes decía 290 y 219.)* Los demás son barridos interrumpidos, repetidos a la misma consigna (la máscara arrastra píxeles viejos) o con píxeles saturados a ≈ +49,6 Hz (líneas blancas; 26 barridos).
- Consecuencia: las estadísticas de imagen completa de `inventario.csv` mezclan alturas. Las válidas son las columnas `win_*` de `inventario_barridos.csv`.

Interpretación: las líneas saturadas son saltos de la punta o contactos con un grupo saliente; el artículo avisa de que ocurre con grupos fuera del plano. No lo he comprobado.

## Respuestas a las preguntas de la fase
**¿Hay pilas en z?** Sí. Alturas distintas con ventana completa por carpeta: M5 26, M3 25, M1 21, M11 18, M2 16, M10 16, M4 15, M9 14, M7 12, M2b 5, M6 5, M8 3, M0 0. Paso típico de 0,1 a 0,3 Å (hay pares a 0,01 Å, p. ej. 21,69 y 21,70 en M5, que el recuento toma como alturas distintas). La pila más limpia es M1, barridos 612–630: 19 alturas con ventana idéntica (28 × 30 Å), Z de 36,0 a 39,9 Å, más una de fondo a 50 Å (#632). Z mayor = punta más lejos (el contraste repulsivo cae al subir Z). Z es la posición absoluta del piezo "con offset desconocido" y sujeta a deriva y creep (PSJ, apéndice C): la distancia punta-molécula no se conoce y debe ser un parámetro θ.

**¿Mapas I alineados con Δf?** Sí: 287 barridos tienen I en la misma malla y offset que Δf (adquisición simultánea). Limitación: la unidad declarada es pA pero las medianas del mínimo y del máximo en ventana son −0,0022 y +0,0019, incompatibles con consignas de 24–124 pA. La escala de I está **[SIN VERIFICAR]**; por ahora solo sirve el contraste relativo.

**¿Metadatos físicos suficientes para comparar en Hz?** Parcialmente. Están Δf en Hz, píxel, f0 y sesgo; k viene del artículo. Faltan dos cosas: la amplitud de oscilación en Å `[DATO FALTANTE: calibración mV→Å del canal Ampl; no está en los .nc ni en el PSJ]` y la altura absoluta. Sin amplitud, el Δf simulado por ppafm no queda fijado en escala: habrá que tratarla como θ (con un intervalo) o dejar la escala libre.

**Ruido.** Una sola medida directa: ventana de fondo a Z = 50 Å (M1 #632), σ(Δf) = 0,27 Hz. Incertidumbre de ese valor no estimable con una ventana; la fase 2 debe medirlo por imagen.

**¿Cuántas moléculas tienen R pendientes?** Según el PSJ (tabla `psj_fig10_moleculas.csv`): 10 de 14 con al menos un R sin resolver (1, 4, 5, 7, 8, 9, 11, 12, 13, 14), 3 con asignaciones tentativas (2, 3, 10) y 1 sin R pendientes (6).

## Relación carpeta ↔ Figura 10
Observado: los nombres de carpeta **no** siguen la numeración de la figura. Las Fig. C3 y C4 llevan rotulada en rojo la Z de cada corte; coinciden con las consignas `z_setpoint` de una sola carpeta en cada caso.

| Carpeta | Fig. 10 | Confianza | R según PSJ | Alturas completas |
|---|---|---|---|---|
| M1 | 13 | alta (7 Z coinciden + forma) | posible aldehído + 3 R | 21 |
| M4 | 4 | alta (6 Z + forma) | COOH + 2 R (quizá –CH3, –NH2) | 15 |
| M7 | 2 | alta (5 Z, las 5 solo en M7 + forma) | tentativos | 12 |
| M3 | 1 | alta (7 Z, 4 de ellas solo en M3 + forma) | ≥ 2 R | 25 |
| M0 | 5 | alta (4 Z solo en M0 + forma; son barridos de ventana incompleta) | 1 R | 0 |
| M5 | 6 | alta (10 Z, 7 de ellas solo en M5 + forma) | 0 | 26 |

*Corrección del 2026-12-15:* en la primera lectura de las figuras C3 y C4 conté menos etiquetas de las que hay (1 en lugar de 10 para la molécula 6, 1 en lugar de 7 para la 1, 4 en lugar de 5 para la 2). El auditor las leyó a 500 ppp; yo comprobé en `inventario_barridos.csv` que todas existen en la carpeta asignada y cuáles son exclusivas. No he vuelto a leer las etiquetas yo mismo.

M2, M2b, M6, M8, M9, M10 y M11 quedan sin asignar: el emparejamiento solo por forma no me pareció defendible. Parte pueden ser las cuatro moléculas extra de la Fig. C2 (no cotejada).

## Moléculas objetivo propuestas
1. **M4 (Fig. 10 nº 4)**: compacta, 15 alturas, y el artículo plantea justo la disyuntiva –CH3 frente a –NH2 en dos sitios, más un COOH. Es el caso que mejor encaja con el reto.
2. **M1 (nº 13)**: la mejor pila (21 alturas, ventana fija), 3 R sin resolver y un posible aldehído.
3. **M5 (nº 6)** como control: sin R pendientes y núcleo bien resuelto, 26 alturas.
4. Reserva: **M7 (nº 2)**, pequeña, 12 alturas.

Descartadas: M0 (nº 5) no tiene ninguna ventana completa; M3 (nº 1) es de tipo archipiélago, grande y con partes fuera del plano.

## Cambios que propongo a `docs/02_metodologia_pipeline.md` (no aplicados)
- Paso [2]: añadir como primera operación el recorte a la ventana recién medida (máscara Topo = consigna) y descartar barridos con relleno < 0,999 o píxeles saturados.
- Paso [3]/fase 3: **el dataset no contiene ninguna molécula de estructura verificada**; el propio PSJ llama "potenciales" a todas sus estructuras. La validación de ppafm con "conocidas" (regla 5) no puede hacerse con estos datos tal como está escrita.
- θ: añadir la amplitud de oscilación y tratar Z como relativa (offset libre, con deriva entre cortes).
- Canal I: solo evidencia cualitativa hasta aclarar la escala.

## Dudas abiertas
- Escala real de `Ampl` y de `ITunnel` (las unidades declaradas no cuadran con las consignas).
- Qué son exactamente los derivados `FreqX1` (filtro aplicado por los autores): no investigado.
- Los 40 `.vpdata` (¿curvas Δf(z) puntuales?): no leídos. Si lo son, darían la referencia de distancia.
- Las carpetas `M5-NC-map-export` y `M11-NC-map-export` (57 `.nc`): inventariadas, no comparadas con sus originales.

## Decisiones para Peter
1. **Validación sin moléculas conocidas** (cambia la fase 3): (a) validar ppafm con imágenes publicadas de moléculas de estructura cierta medidas por el mismo grupo o con punta CO (habría que conseguirlas), (b) usar M5/nº 6 como "casi conocida", o (c) solo validación sintética y declararlo como límite.
2. ¿Escribimos a Percy Zahl para pedir la amplitud en Å y la escala de I? Son dos números y quitan un parámetro libre.
3. ¿Apruebas M4, M1 y M5 como objetivo?

## PDF de la bibliografía
En `reference/papers/` hay 14 de los 20 (no versionados por derechos). Hoy se añadió Schulz 2018 (CC-BY, descargado de pubs.acs.org y comprobado por título). Siguen faltando: Kaiser 2022 (Wiley/HAL/PMC) y Oinonen 2022 *MRS Bull.* (Springer), ambos de acceso abierto pero con página antibot que bloquea la descarga automática; y los 4 de pago (Schuler 2015, Gross 2009, Gross 2012, Sader 2004), que no se descargan sin suscripción. Un intento con un identificador de arXiv bajó un artículo equivocado; lo borré.

## Coste
Sin corridas caras: inventario 2 s y galería 10 s con 16 procesos a prioridad baja. Coste de API: consultar `/cost`.
