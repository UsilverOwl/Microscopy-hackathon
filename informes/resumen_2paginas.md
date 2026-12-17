---
title: "Grupos laterales en moléculas desconocidas por HR-NC-AFM: un flujo que mide sus propios límites"
subtitle: "Reto 1.4 · resumen"
author: "D. Aragón Giraldo$^{a}$ y Pedro A. Guzmán-Cacua$^{b,*}$"
date: "17 de diciembre de 2026"
---

\footnotesize $^{a}$Grupo de Investigación en Fisicoquímica Aplicada y Computacional, Programa de Química, Facultad de Ciencias Básicas y Tecnologías, Universidad del Quindío, Armenia, Colombia. $^{b}$Grupo de Bioquímica Teórica (GBQT), Escuela de Química, Facultad de Ciencias, Universidad Industrial de Santander, Carrera 27 Calle 9, Bucaramanga, Colombia. $^{*}$Contacto: pedroguzmanchem@gmail.com
\normalsize


## Problema

Las imágenes de AFM sin contacto con punta CO resuelven el esqueleto de moléculas aromáticas planas, y el artículo de referencia (PSJ, doi 10.3847/PSJ/ae9a8d) propone con ellas estructuras para moléculas de la materia orgánica soluble del meteorito de Murchison. **Pero** los grupos laterales, algo fuera del plano, dan un contraste débil, y el propio artículo señala que –CH3, –OH y –NH2 son difíciles de distinguir. **Por eso** construimos un flujo que pone a prueba estructuras candidatas con métricas definidas, mide cuánto puede discriminar antes de aplicarse a lo desconocido, y entrega un empate cuando el dato no da para más.

## Datos

Dataset HR-AFM de Murchison (Zenodo 18891055): 2042 imágenes de Δf y corriente y 40 curvas puntuales Δf(z). Trabajamos sobre la molécula 4 de la Figura 10 del artículo (pila de 11 alturas), con un sitio piloto: el sustituyente del anillo bencénico terminal. Para validar, PTCDA, H2Pc y TOAT, moléculas conocidas que compartieron los organizadores.

Ruido: 0,20–0,25 Hz por píxel; deriva: 2,7 Å en 3,6 h, la mayor fuente de error, sin acotar. Percy Zahl (BNL) confirmó la corriente en nA y una amplitud de 50–70 pm; si es de cero a pico (sin confirmar), corresponde a la simulación de 1,25 Å pico a pico.

## Flujo

SMILES → geometría (GFN2-xTB, fase gas) → imagen simulada (ppafm 0.4.1, punta CO) → registro sobre la medida (giro, espejo, desplazamiento y altura, igual para todas las candidatas) → correlación normalizada (ZNCC) de la imagen filtrada dentro de la molécula. Para el sitio, diez variantes del grupo R: H, CH3, C2H5, NH2, OH, SH, CHO, COOH, OCH3 y CN; cuatro también con DFT (ωB97X-D4/def2-TZVP), QTAIM y laplaciano de la densidad como capa explicativa. Cada criterio de aceptación se escribió antes de correr, y revisores independientes auditaron el código y las notas de los pasos principales. Encontraron errores reales, ya corregidos.

## Validación: cuánto puede discriminar el método

**Simulación contra simulación** (10 grupos, 200 casos por condición). Con una punta cargada, el grupo se acierta en 0,825 [0,60–0,98] de los casos, frente a 0,10 del azar. Con otra conformación, en 0,635 [0,37–0,87], y entonces las probabilidades dejan de estar calibradas (ECE 0,33 frente a un umbral de 0,15). Un sustituyente nunca se confunde con H (180 de 180).

**Molécula conocida (PTCDA, 24 candidatas).** PTCDA queda 3.ª (criterio: entre las 3 primeras); su esqueleto sin anhídridos (perileno) puntúa más con la máscara completa y menos con la interior (prueba posterior): el método reconoce el esqueleto, pero no distingue de forma robusta los grupos de su ausencia.

**Señuelos y curvas puntuales Δf(z).** La estructura del artículo queda 2.ª de 19 en imagen y 1.ª en las curvas, en los dos casos tras o junto a la misma molécula sin COOH: compatible con el esqueleto, nada sobre el carboxilo. La atracción medida es 3,5–3,9 veces la simulada.

## Resultado sobre la molécula 4

**En el sitio estudiado no asignamos grupo.** H, NH2 y OH quedan a 0,011 de ZNCC o menos entre sí, también con deriva por corte, con un error estándar por corte de 0,002–0,004. SH, CN y CHO tampoco se separan de H en una de las dos orientaciones. CH3 (−0,03 ± 0,02 y −0,04 ± 0,02), OCH3 y COOH quedan algo por debajo, sin llegar a dos errores estándar en CH3. El etilo encaja claramente peor (−0,24 ± 0,06) en una orientación. Como las probabilidades no están calibradas, no las damos. **No descartados: {H, NH2, OH, SH, CHO, CN}.**

## ¿Es el empate un límite del dato?

**En buena parte, sí.** Con las simulaciones de los diez grupos comparamos, en el sitio, la diferencia entre dos grupos con lo que cambia la imagen de un mismo grupo al variar la rigidez de la punta y el rotámero, con el contraste normalizado como lo ve la ZNCC. De 45 parejas, 9 se separan (OCH3, COOH, H–CH3), 23 son marginales y 13 no. **NH2 frente a OH no se separa** (0,68, umbral 1); H frente a OH y NH2 queda en la zona marginal. El ruido medido no es lo que limita. Las cargas de xTB que usa ppafm para la punta cargada dan entre un quinto y la mitad del potencial electrostático de ωB97X-D4 a 3 Å del sitio: la electrostática simulada no es fiable.

**En moléculas medidas de estructura conocida** (TOAT y H2Pc sobre Au(111)), cambiamos un átomo del sitio y aplicamos el mismo método: la estructura verdadera queda 1.ª en las 12 combinaciones de cara y amplitud. Descarta con margen C=S y CH2 sp3, pero C=O frente a C=NH y N frente a CH en posición meso quedan dentro de la dispersión entre alturas con la pose principal. Átomo por átomo, Δf sigue a la densidad electrónica DFT a 3 Å (Spearman 0,86 sobre 18 clases de simetría), pero no separa heteroátomos de carbonos. **En estas dos moléculas sobre Au(111), la imagen sigue a la forma y la densidad, no al elemento**; en otros sistemas se ha visto contraste N/C (Lieske 2025, tesis, p. 49) que nuestro simulador, sin electrostática fiable, no reproduciría. No encontramos datos públicos de pilas Δf(z) de aromáticos con –OH, –NH2 o –CH3 para validar más.

**Mejor física y más moléculas (17-12).** Con la repulsión de Pauli calculada desde la densidad DFT (modelo de densidad completa de ppafm), TOAT medido se reproduce mejor (0,84 frente a 0,74), y con ella más la electrostática DFT todas las parejas del sitio se separan en simulación (NH2–OH 2,4). En la pila real de la molécula 4 sigue sin asignarse: H primero, OH dentro de la dispersión, y el término electrostático empeora el encaje global (la punta no está calibrada). El mismo flujo, sin cambiar código, se aplicó a las moléculas 2, 13 y 1 del artículo: el esqueleto encaja en la 2 (0,43) pero no en la 13 ni en la 1 (< 0,3, sitio no interpretable); en la 2, su OH tentativo es compatible pero no se distingue de H.

## Límites y qué los resolvería

- **Atracción de largo alcance.** Falta la van der Waals del cuerpo de la punta.
- **Geometría y sustrato.** Fase gas, sin metal debajo; una losa de Ag(111) o Cu(111) lo pondría a prueba.
- **Punta y elemento.** Calibrar la punta en una molécula conocida medida el mismo día; para el elemento, electrostática (potencial DFT en ppafm, o KPFM / dos puntas).
- **Conformación y quiralidad.** La molécula 4 tiene un estereocentro que el artículo no fija: hacen falta los dos enantiómeros y confórmeros realmente distintos (xTB cae en 2–3 mínimos por grupo).
- **Deriva.** No sabemos si alguna curva puntual cae sobre el sustituyente (la más cercana, a 0,7 o 2–3 Å según la corrección); curvas sobre el sitio lo decidirían.

**Código y reproducibilidad:** https://github.com/UsilverOwl/Microscopy-hackathon · versiones y semillas fijas; cada figura indica su script.
