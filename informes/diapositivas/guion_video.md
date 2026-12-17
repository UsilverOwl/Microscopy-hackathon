# Guion del video (2 minutos) — borrador para Peter

Unas 280 palabras en inglés (~140 palabras por minuto). Entre corchetes, la diapositiva. Debajo, la traducción al español para preparar la lectura.

## English (to record)

[1] High-resolution AFM with a CO tip can image the skeleton of a single molecule. The hard part is the side groups: they sit slightly out of plane, and methyl, hydroxyl and amino groups look almost the same.

[2] We built a workflow that turns a candidate structure into a simulated image and scores it against the measured one, with the same search for every candidate. Every acceptance criterion was written before running, and independent reviews audited the code and the claims.

[3] First we asked how much the method can tell apart. Simulation against simulation, it finds the right group 82 percent of the time when the tip changes, but only 64 percent when the molecule's conformation changes, and then its probabilities are no longer calibrated. So we do not report probabilities on real data.

[4] The point spectra gave an independent check. The simulator reproduces the repulsive part but misses most of the long-range attraction. Even so, the structure proposed in the reference article fits the spectra better than eighteen decoy molecules, though not better than its own skeleton without the carboxyl group.

[5] For the side group on molecule 4, the answer is a tie: hydrogen, amino and hydroxyl score the same, and bulkier groups score slightly lower.

[6] On molecules of known structure, the method ranks PTCDA among the top three of twenty-four candidates. Atom by atom, the image follows the electron density from our DFT calculations, but in these two molecules it does not tell nitrogen or oxygen from carbon.

[7] What would settle it: adding the tip's van der Waals attraction, templates with several conformers, and point spectra right on the site. Everything is reproducible in our repository.

## Español (para preparar)

[1] El AFM de alta resolución con punta de CO puede ver el esqueleto de una molécula. Lo difícil son los grupos laterales: quedan algo fuera del plano, y metilo, hidroxilo y amino se ven casi iguales.

[2] Construimos un flujo que convierte una estructura candidata en una imagen simulada y la puntúa contra la medida, con la misma búsqueda para todas. Cada criterio de aceptación se escribió antes de correr, y revisiones independientes auditaron el código y las afirmaciones.

[3] Primero medimos cuánto distingue el método. En simulación contra simulación acierta el grupo el 82 % de las veces si cambia la punta, pero solo el 64 % si cambia la conformación, y entonces sus probabilidades dejan de estar calibradas. Por eso no damos probabilidades sobre datos reales.

[4] Las curvas puntuales dieron una comprobación independiente. El simulador reproduce la parte repulsiva pero no la mayor parte de la atracción de largo alcance. Aun así, la estructura del artículo encaja con las curvas mejor que dieciocho moléculas señuelo, aunque no mejor que su propio esqueleto sin el carboxilo.

[5] Para el grupo lateral de la molécula 4, la respuesta es un empate: hidrógeno, amino e hidroxilo puntúan igual, y los grupos más voluminosos algo peor.

[6] En moléculas de estructura conocida, el método pone a PTCDA entre las tres primeras de veinticuatro candidatas. Átomo por átomo, la imagen sigue a la densidad electrónica del cálculo DFT, pero en estas dos moléculas no distingue nitrógeno u oxígeno de carbono.

[7] Lo que lo resolvería: añadir la atracción de van der Waals de la punta, plantillas con varios confórmeros y curvas puntuales sobre el propio sitio. Todo es reproducible en nuestro repositorio.
