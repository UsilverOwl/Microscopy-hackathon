---
title: "Qué hicimos y cómo funciona, explicado sin jerga"
subtitle: "Reto 1.4 · guía de lectura para no especialistas"
author: "D. Aragón Giraldo · Pedro A. Guzmán-Cacua"
date: "17 de diciembre de 2026"
lang: es
---

## 1. La pregunta, en una frase

Tenemos fotografías de moléculas individuales tomadas con un microscopio de fuerza atómica, y queremos saber **qué grupo químico cuelga de un punto concreto de una de ellas**: un hidrógeno (H), un grupo amino (NH₂), un hidroxilo (OH), un metilo (CH₃), etc. Las moléculas vienen del meteorito de Murchison, y un artículo previo propuso su esqueleto. El esqueleto se ve bien; lo que cuelga de él, no.

## 2. Cómo se «fotografía» una molécula

**El microscopio (AFM sin contacto con punta de CO).** Imagina leer braille con un dedo que nunca toca el papel. Una aguja finísima, terminada en una sola molécula de monóxido de carbono (CO), vibra muy rápido a pocos ångströms (diezmilmillonésimas de metro) de la molécula. Cuando se acerca a una nube de electrones, la nube la empuja y la vibración cambia un poco de frecuencia. Ese cambio, **Δf**, medido punto a punto, forma la imagen: claro donde empuja más, oscuro donde menos.

**Por qué se ven los enlaces.** El CO de la punta se inclina como un péndulo cuando choca lateralmente con la nube; eso dibuja líneas nítidas entre los átomos. Ojo: esas líneas son un efecto de la inclinación, no «fotos del enlace».

**La pila de alturas.** Repetimos la imagen a 11 alturas. Lejos solo se ve una mancha; cerca aparecen los anillos. Esa pila es nuestro dato.

**Por qué los grupos laterales son difíciles.** El H, el NH₂ y el OH son pequeños y salen un poco del plano. Para la punta, un N y un C rodeados de densidad parecida se sienten casi igual. El propio artículo advierte que CH₃, OH y NH₂ son difíciles de distinguir.

## 3. Nuestra estrategia: simular cada candidato y comparar

No intentamos «leer» el grupo en la imagen. Hacemos lo contrario: **para cada candidato fabricamos la imagen que debería producir y miramos cuál se parece más a la medida**. Es como identificar a alguien comparando su sombra con las sombras que proyectarían varios sospechosos.

![](../results/figures/flujo_en.png){width=100%}

Los pasos, de izquierda a derecha:

1. **Candidatos.** La molécula se escribe como un texto químico (SMILES). Cambiamos el grupo del sitio por 10 opciones.
2. **Geometría (xTB, DFT).** Un programa calcula la forma 3D más estable de cada candidato. **xTB** es rápido y aproximado; **DFT** (teoría del funcional de la densidad) es más lento y preciso, y lo usamos en los casos clave.
3. **Imagen simulada (ppafm).** Un simulador reproduce la punta de CO como una bolita con muelle que se pasea sobre la molécula y calcula el Δf en cada punto, a cada altura.
4. **Registro.** Giramos, reflejamos, desplazamos y ajustamos la altura de la simulación hasta superponerla a la medida, **igual para todos los candidatos**, para que ninguno salga favorecido.
5. **Puntuación (ZNCC).** Medimos el parecido con una correlación normalizada: 1 es idéntico, 0 es nada en común. Comparamos cada grupo con H y repetimos en las 11 alturas, así sabemos cuánto varía el resultado.

![La molécula 4 medida (arriba) y simulada con la estructura propuesta (abajo), a cuatro alturas.](../results/figures/m4_medida_simulada_en.png){width=95%}

## 4. La capa de química cuántica: qué «ve» la punta

**DFT** calcula cómo se reparten los electrones (la densidad electrónica, ρ) alrededor de cada átomo.

**QTAIM** (teoría cuántica de átomos en moléculas, de Bader) lee esa densidad como un mapa topográfico. Los **puntos críticos de enlace** son pasos de montaña entre dos átomos: allí la densidad es mínima a lo largo del enlace y máxima de lado. Su altura (ρ) dice cuán fuerte es el enlace, y su laplaciano (∇²ρ, negativo = carga concentrada) dice si es covalente. Los **puntos críticos de anillo** marcan el centro de cada anillo. Lo calculamos con el programa **Multiwfn**.

![Grafos QTAIM del sitio para los cuatro grupos con cálculo DFT.](../results/figures/qtaim_grafos_sitio_en.png){width=72%}

**Qué nos dice.** Los cuatro grupos son químicamente muy distintos: el enlace C–N, C–O y C–S tiene densidad 0,309, 0,292 y 0,197. La pregunta es si la punta, a 3 Å de altura, alcanza a notarlo.

**El potencial electrostático.** La DFT también da el campo eléctrico que rodea la molécula. Lo pasamos al simulador con un modelo de punta con carga distribuida, como en la tesis de Lieske (2025), para ver si la electrostática ayuda a separar N de O.

## 5. Cómo nos aseguramos de no engañarnos

**Criterios escritos antes de mirar.** Antes de cada prueba fijamos por escrito qué resultado contaría como éxito. Es como apostar antes de lanzar el dado: evita interpretar a posteriori lo que convenga.

**Probar con respuesta conocida.** Antes de aplicar el método a lo desconocido, lo probamos donde sabemos la respuesta:

- **Simulación contra simulación:** fabricamos «experimentos» falsos con un grupo conocido y vemos si el método lo encuentra. Acierta el 82 % si cambia la punta, pero solo el 64 % si cambia la conformación de la molécula, y entonces sus probabilidades dejan de ser fiables. Por eso **no damos probabilidades** sobre la molécula real.
- **Moléculas medidas conocidas (TOAT y H₂Pc):** cambiamos un átomo a propósito (un O por S o por NH; un N por CH) y comprobamos que el método prefiere la verdadera. Lo hace en 12 de 12 casos, pero O frente a NH y N frente a CH quedan dentro del ruido.

**Revisiones independientes.** Otros agentes revisaron el código y las notas sin conocer nuestras conclusiones. Encontraron errores reales (una interpolación que falseaba el campo, una comparación sesgada, confórmeros repetidos que inflaban un resultado) y los corregimos o retiramos el resultado. Todo queda anotado.

## 6. Qué encontramos

1. **La imagen sigue a la densidad, no al elemento.** En moléculas conocidas, el brillo de cada átomo acompaña a la densidad de electrones 3 Å por encima (correlación 0,86), pero no distingue un N o un O de un C.
2. **Hay un límite físico.** Comparamos cuánto difieren dos grupos con cuánto cambia la imagen de un mismo grupo si cambian la punta o la orientación del grupo. **NH₂ y OH no se pueden separar** (0,7 en una escala donde hace falta 2); H frente a OH o NH₂ queda en zona marginal. El ruido no es el problema; lo es no conocer la punta exacta ni la conformación.
3. **La electrostática ayuda poco.** Con el campo eléctrico real, NH₂–OH pasa de 1,0 a 1,45: mejora, pero sigue sin separarse.
4. **Resultado para la molécula 4: sin asignación.** H, NH₂ y OH empatan dentro del ruido. Con electrostática, OH sale primero en las dos orientaciones, pero por menos de lo que varía entre alturas. **Respuesta honesta: OH es el más compatible; H y NH₂ no se descartan.** Una distribución, no un único grupo.

## 6b. Lo que se añadió el último día

- **Un modelo de punta más realista.** El simulador clásico trata la repulsión entre la punta y cada átomo como una bolita de tamaño fijo. El modelo de densidad completa la calcula a partir de la nube de electrones real (DFT) de la molécula y de la punta. Con él, una molécula conocida (TOAT) se reproduce claramente mejor, y en simulación los cuatro grupos del sitio ya se distinguen entre sí.
- **Pero los datos medidos siguen sin decidir.** En la molécula 4 real, H y OH siguen empatados. El término eléctrico de la punta empeora el encaje, señal de que no conocemos bien la punta real.
- **Tres moléculas más.** El mismo flujo, sin tocar el código, se aplicó a las moléculas 2, 13 y 1 del artículo. Primero se mira si el esqueleto propuesto encaja con la imagen: en la 2 sí (mejor que en la 4), en la 13 y la 1 no, y entonces no tiene sentido mirar los grupos. En la 2, el OH que propone el artículo es compatible pero no se distingue de H.

## 7. Qué lo resolvería

- **Calibrar la punta** midiendo una molécula conocida con la misma punta y el mismo día.
- **Medir la electrostática directamente** (KPFM o mapas con dos puntas), que distingue elementos donde el Δf no llega.
- **Simular la molécula apoyada sobre el metal**, no flotando, porque eso cambia su altura y su inclinación.
- **Tomar curvas de fuerza justo encima del sitio**, que no sufren la deriva de 2,7 Å de las pilas.

\newpage

## Glosario mínimo

| Término | En una línea |
|---|---|
| Δf | Cambio de frecuencia de la punta al acercarse; es lo que se mide. |
| ppafm | Simulador que imita la punta de CO como una bolita con muelle. |
| xTB / DFT | Cálculos de la forma y los electrones de la molécula: rápido / preciso. |
| QTAIM | Lectura de la densidad electrónica como un mapa de montañas y pasos. |
| ZNCC | Medida de parecido entre dos imágenes, de 0 (nada) a 1 (idénticas). |
| Registro | Superponer la simulación a la medida girando y desplazando. |
| Desviación estándar (SD) | Cuánto varía un resultado al repetirlo; si una diferencia es menor, no es real. |

Código, datos de procedencia y el script de cada figura: github.com/UsilverOwl/Microscopy-hackathon. Detalle técnico: `NOTAS_FASE_2.md`.
