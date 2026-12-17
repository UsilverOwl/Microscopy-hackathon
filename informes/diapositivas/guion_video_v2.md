# Guion del video (2 minutos) para el mazo nuevo (`diapositivas_v2_en.pdf`) — borrador para Peter

Unas 280 palabras en inglés (~140 por minuto), una o dos frases por diapositiva; entre corchetes, el número de la
diapositiva. Las cifras son las de `NOTAS_FASE_2.md` (A9, B1 v3, B3, C2). Debajo, la versión en español para preparar
la lectura.

## English (to record)

[1] We are D. Aragón Giraldo and Pedro Guzmán-Cacua, and this is our work on Challenge 1.4.

[2] High-resolution AFM with a CO tip shows the carbon skeleton of meteoritic molecules, but the side groups, like methyl, hydroxyl or amino, sit slightly out of plane and are hard to tell apart.

[3] We built a workflow that turns each candidate structure into a simulated image and scores it against the measurement, with the same search for every candidate, and we validated it before using it.

[4] The simulation reproduces what the tip sees at every height.

[5] Quantum chemistry shows that the candidate groups have clearly different electron-density topology at the site.

[6] But, atom by atom, the measured image follows the electron density a few ångströms above the molecule, not the element.

[7] On measured molecules of known structure, the true one ranks first every time; yet oxygen versus NH, or nitrogen versus CH, stays within the noise between heights.

[8] For our site, NH2 and OH cannot be separated: their difference is smaller than what the tip stiffness and the rotamer change.

[9] With better physics, repulsion from the full DFT electron density plus real electrostatics, all groups become separable in simulation, and the model fits a known molecule clearly better.

[10] On the measured stack of molecule 4, though, hydrogen and hydroxyl still tie: we give a distribution, not a single group, because the tip itself is not calibrated.

[11] We ran the same workflow on three more molecules: two proposed skeletons do not fit their images, and the one that fits shows the same limit.

[12] A calibrated tip, electrostatic measurements and spectra on the site itself would settle it. Everything is reproducible in our repository.

## Español (para preparar)

[1] Somos D. Aragón Giraldo y Pedro Guzmán-Cacua, y este es nuestro trabajo en el reto 1.4.

[2] El AFM de alta resolución con punta de CO muestra el esqueleto de carbono de las moléculas del meteorito, pero los grupos laterales, como metilo, hidroxilo o amino, quedan algo fuera del plano y cuesta distinguirlos.

[3] Construimos un flujo que convierte cada estructura candidata en una imagen simulada y la puntúa contra la medida, con la misma búsqueda para todas, y lo validamos antes de usarlo.

[4] La simulación reproduce lo que ve la punta a cada altura.

[5] La química cuántica muestra que los grupos candidatos tienen una topología de la densidad electrónica claramente distinta en el sitio.

[6] Pero, átomo por átomo, la imagen medida sigue a la densidad electrónica unos ångströms por encima de la molécula, no al elemento.

[7] En moléculas medidas de estructura conocida, la verdadera queda primera siempre; aun así, oxígeno frente a NH, o nitrógeno frente a CH, quedan dentro del ruido entre alturas.

[8] En nuestro sitio, NH2 y OH no se pueden separar: su diferencia es menor que lo que cambian la rigidez de la punta y el rotámero.

[9] Con mejor física, la repulsión calculada desde la densidad electrónica completa más la electrostática real, todos los grupos se vuelven separables en simulación, y el modelo encaja claramente mejor con una molécula conocida.

[10] Pero en la pila medida de la molécula 4 hidrógeno e hidroxilo siguen empatados: damos una distribución, no un único grupo, porque la punta misma no está calibrada.

[11] Aplicamos el mismo flujo a tres moléculas más: dos esqueletos propuestos no encajan con su imagen, y el que encaja muestra el mismo límite.

[12] Una punta calibrada, medidas electrostáticas y curvas sobre el propio sitio lo decidirían. Todo es reproducible en nuestro repositorio.
