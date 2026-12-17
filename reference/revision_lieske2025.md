# Revisión de la tesis de L.-A. Lieske (Regensburg, 2025) frente al proyecto

> **Comprobado por el agente principal (16-12) contra el PDF:** p. 20 (incluir el sustrato en metales), p. 48 (ppafm: 0,25 N/m lateral, 30 N/m radial, −0,1 e con densidad dz², A = 0,5 Å, f0 30 kHz, k 1800 N/m), p. 49 (N más brillante que C en la heptazina sobre NaCl), p. 58 (sus simulaciones de partícula sonda no reproducen ese contraste N/C, que sí dan las de densidad completa, refs. 287–288; lo atribuye a la geometría de adsorción) y p. 81 (mínimo de Δf sobre un anillo de C «usually» a d ≈ 3,9 Å, por comparación con teoría). El resto de páginas citadas es testimonio del subagente, sin comprobar una a una.


**Fuente.** Lieske, L.-A. (2025). *Scanning probe microscopy applied to single molecules: contrast mechanism of functionalized tips, incipient soot elucidation and tip-induced chemistry*. Tesis doctoral, Universität Regensburg (dir. L. Gross y J. Repp). doi:10.5283/epub.77605. PDF local: `reference/papers/lieske2025_tesis_regensburg.pdf` (89 páginas).

**Cómo citar las páginas.** En este PDF el número de página del archivo coincide con el impreso (lo comprobé en las páginas 3, 11, 15 y 81). Todas las referencias «p. N» son, por tanto, las dos cosas a la vez.

**Cómo la leí.** Texto completo de las 89 páginas con `pdftotext -layout`, por tramos. De las figuras, solo miré como imagen la Figura 5.3 (p. 40). Del resto de figuras, incluidas las del apéndice B (p. 84–89), leí solo los pies y las etiquetas que extrae `pdftotext`. Distingo **Dice la tesis** (paráfrasis o cita con su página) de **Inferencia** (lo que deduzco yo).

**Veredicto.** La tesis respalda lo central de nuestro método y nuestra prudencia: el filtrado laplaciano, ppafm, el uso de varias alturas y dejar el grupo R sin asignar cuando el dato no alcanza. Pero corrige o matiza cuatro supuestos nuestros. Usa otra punta en ppafm: rigidez lateral de 0,25 N/m y carga de −0,1 e con distribución dz². Exige incluir el sustrato cuando hay metal debajo. Muestra contraste de elemento (N más brillante que C) que el modelo de partícula sonda no reproduce. Y da un ancla absoluta de altura (el mínimo de Δf sobre un anillo de carbono queda a unos 3,9 Å) que no estamos usando.

---

## 1. Resumen por capítulos

**Prefacio (p. 5).** Tres bloques. (i) El contraste de STM con punta CO pasa de onda p a distancias cortas a onda s al alejarse, y se reproduce con una mezcla fija de estados s y p de la punta. (ii) HR-AFM de una mezcla de hollín incipiente, con la estructura asignada apoyada en imágenes de orbitales por STM y DFT. (iii) Química inducida por la punta: generación de hasta tres nitrenos a partir de grupos azida.

**Capítulo 1: introducción a STM y nc-AFM (p. 7–13).** Teoría de Bardeen y de Tersoff–Hamann. I ∝ e^(−2κz) con κ ≈ 1 Å⁻¹ (p. 8). Las capas aislantes finas desacoplan la molécula del metal y permiten ver las resonancias iónicas, es decir, la imagen de los orbitales frontera (p. 8–9). Las imágenes «in-gap» se parecen a la forma de la molécula (p. 10). Para nc-AFM da Δf ≈ −(f0/2k0)·∂F/∂z en el límite de amplitud pequeña (ec. 1.7, p. 12), y las contribuciones al contraste: van der Waals (London ∝ −z⁻⁷), repulsión de Pauli y la fuerza electrostática por la diferencia de potencial de contacto, U_es = ½C(z)(V−V*)² (ec. 1.9, p. 13). Esa fuerza se anula en V = V*, base de la espectroscopía Kelvin (KPFS) (p. 13). Advierte que las amplitudes grandes promedian un intervalo vertical amplio y pierden sensibilidad al corto alcance (p. 12). *Para el reto:* es el marco físico de lo que simulamos. La fuerza electrostática por la diferencia de potencial de contacto no está en nuestra lista de causas del déficit de atracción (ver §3, E7).

**Capítulo 2: métodos experimentales (p. 15–18).** Equipo LT-UHV de IBM a 5 K. Sensor qPlus con f0 ≈ 30 kHz, k ≈ 1800 N/m y Q ≈ 30 000 (p. 17). Amplitud constante de 0,5 Å (p. 16). Imágenes de AFM a altura constante y V = 0 V, con Δz referido a la consigna de STM (p. 17). La punta CO se recoge de NaCl bicapa. La inclinación del CO distorsiona la imagen, pero también puede aumentar el contraste (p. 17). Sustratos Cu(111) y Au(111), con funciones de trabajo de 4,94 y 5,26 eV (p. 17). Moléculas depositadas por calentamiento rápido desde una oblea de silicio (p. 17). *Para el reto:* los parámetros del sensor son del mismo orden que los que usamos en ppafm (1800 N/m; 30 229 Hz). Los suyos son de otro equipo, así que esto no valida los nuestros.

**Capítulo 3: métodos de cálculo (p. 19–22).** DFT, funcionales e híbridos, bases y correcciones de dispersión (p. 19–20). Dice explícitamente que en moléculas sobre aislantes alcalinos la fase gas «often» basta («but not always»). En cambio, en metales la interacción puede ser fuerte y «it is advised to include the substrate in the simulations» (p. 20). Métodos multirreferencia para sistemas de capa abierta (p. 21). Sección 3.3: el modelo de partícula sonda (PPM, ppafm) con Lennard-Jones, cargas puntuales o potencial de Hartree, y opcionalmente el solapamiento de densidades. Las rigideces lateral y radial, la amplitud y f0 se ajustan «to reproduce the experimental Δf contrast» (p. 22). *Para el reto:* la frase de la p. 20 contradice directamente nuestra fase gas sobre Cu(111)/Ag(111) (§3, E3).

**Capítulo 4: contraste de STM con punta CO (p. 23–36; publicado como Paschke, Lieske et al., ACS Nano 2025).** Pentaceno y naftalocianina sobre NaCl(2 ML)/Cu(111). Con punta CO, por debajo de zC ≈ 4 Å domina el contraste p. Hacia zC ≈ 5,7 Å es mixto, y por encima de 7 Å se parece al de una punta metálica, de onda s (p. 24–28). La caída es más rápida en los sitios de tipo p, con κ = 1,23 ± 0,02 Å⁻¹ frente a 1,02 ± 0,01 Å⁻¹ en los de tipo s, ambos en la NIR (p. 24). Lo explica con los elementos de matriz de Bardeen: |M_p-p|² cae más rápido que |M_s-s|² (p. 29–30). Lo simula con una proporción s:p fija de 2,5:1, válida para las dos moléculas y para distintas puntas (p. 32–34). La inclinación del CO aparece por debajo de zC ≈ 3,9 Å, y las imágenes de AFM con resolución de enlace se toman a zC ≈ 3,5 Å (p. 34–35). Las energías de las resonancias se desplazan menos de ±50 meV con la distancia en la NIR, y de 50 a 100 meV en la PIR (p. 35). *Para el reto:* poco aplicable a nuestros datos, que no se tomaron sobre aislante. Sí sirve si algún día se simulan mapas de corriente con punta CO.

**Capítulo 5: hollín incipiente (p. 37–46; publicado como Lieske, Commodo et al., ACS Nano 2023).** Es el capítulo más cercano al reto: una mezcla desconocida resuelta molécula a molécula. Se midieron 44 moléculas sobre NaCl(2 ML)/Cu(111). A1–A31 se asignan «with high confidence» y A32–A44 «tentatively» (p. 39). La asignación combina imágenes de AFM filtradas con laplaciano a varias alturas, que ayudan a identificar los –CH2, porque el carbono sp³ con sus dos H fuera del plano da «a characteristic bright feature» (p. 39). La combina además con imágenes de orbitales por STM en las resonancias iónicas, comparadas con los orbitales DFT de cada estructura candidata. «In most cases, all except one of the possible structures could be ruled out» (p. 40). Los grupos laterales que no forman parte del sistema π apenas cambian los orbitales frontera (p. 40). Los grupos desconocidos se dejan como «-R»: A19, A20, A37 y A40 en la Fig. 5.3 (p. 40), y en el cociente H/C se cuentan como H (p. 41). Sobre la representatividad (p. 41): en la muestra de Z = 7 mm se resolvió en átomos alrededor del 80 % de las moléculas, frente a la mitad a Z = 8 mm por su carácter tridimensional. El AFM rinde mejor con moléculas planas de 200 a 1000 Da, y la muestra sobrerrepresenta las moléculas grandes y planas. Clasifica los motivos encontrados: anillos de 5 y 7 miembros, entrecruzamientos y acenaftenos (p. 42–44). También clasifica los radicales π según la localización del espín: población de Mulliken máxima de 0,26 (deslocalizado, A20, p. 44), 0,41 (parcial, A4R, p. 45) y de 0,47 a 0,67 (localizado, p. 46). Genera el radical A4R por deshidrogenación de un –CH2 con un pulso de 4,5 V durante 35 s (p. 45). *Para el reto:* es el precedente metodológico más próximo, y muestra el estándar del grupo de Gross: dos niveles de confianza cualitativos, sin probabilidades, y grupos R sin asignar.

**Capítulo 6: generación de nitrenos con la punta (p. 47–59; no publicado, «To be submitted», p. 75).** Precursor 2,5,8-triazido-s-heptazina sobre NaCl(2 ML)/Au(111) y sobre Au(111) desnudo. Las simulaciones de ppafm se describen en la p. 48 (parámetros en la tabla de §4). Sobre NaCl el núcleo se resuelve. Los N del heterociclo dan «a brighter contrast (more positive Δf signal)» que los C, de acuerdo con estudios teóricos sobre s-triazina (refs. 287 y 288). Los heterociclos con N producen distorsiones aparentes, que la punta CO exagera (refs. 189 y 290) (p. 49). Una zona más oscura se interpreta como más cercana a la superficie (p. 49). Sobre Au(111) desnudo, las moléculas aparecen inclinadas y en forma de cúpula. Probablemente el N del nitreno se enlaza covalentemente al oro y el radical queda apagado. Solo se resuelven en parte (p. 50–51). La geometría de adsorción se calcula con DFT sobre la losa (CP2K, PBE-D3, TZV2P-MOLOPT-GTH; tres capas de NaCl de 6 × 6 celdas) partiendo del sitio medido (p. 48), y el ppafm se corre sobre esa geometría. **Las simulaciones con PPM no muestran el N más brillante que el C, que sí se ve en el experimento y en las simulaciones basadas en la densidad completa. Tampoco dan contraste atómico en los nitrenos**, lo que atribuye a que en el cálculo los N quedan más cerca del sustrato que en el experimento (p. 58). El estado de carga se identifica por la dispersión de los electrones del estado de interfaz, un halo oscuro y el desplazamiento de V* en KPFS (p. 54–55). Las variaciones de contraste entre estados de espín simulados las atribuye a diferencias en la geometría de adsorción (p. 58). *Para el reto:* es la fuente más directa sobre heteroátomos, sustrato metálico y límites del PPM.

**Capítulo 7: resumen (p. 61–62).** Repite las conclusiones de los capítulos 4 a 6 sin información nueva.

**Apéndice A: calibración de la altura (p. 81).** La curva Δf(z) con punta CO sobre el anillo central del pentaceno tiene su mínimo en z*. «Comparison with theory [60, 74, 111] showed that the minimum of Δf above a carbon ring is usually at a distance d ≈ 3.9 Å» entre el centro del O de la punta y el plano molecular. Se define zC = d − z* + z, y z* depende de la punta y se mide para cada una. La distancia O–Cu de la punta es LCO ≈ 3 Å. Con DFT obtiene O–C = 1,15 Å y C–Cu = 1,83 Å, en total 2,98 Å (p. 24).

**Apéndice B: datos completos de las 44 moléculas de hollín (p. 83–89).** Para cada molécula, STM en la NIR, in-gap y en la PIR, AFM a dos Δz y los orbitales DFT. Las Figs. B.5 y B.6 (p. 88–89) muestran las estructuras alternativas consideradas (A7a, A27a–e, A29a y A31a–g) y sus orbitales calculados.

---

## 2. Lo que el proyecto hace bien según la tesis

1. **Filtrar la imagen con un laplaciano.** La tesis presenta todas sus imágenes de trabajo «Laplace-filtered» (Fig. 5.2, p. 39; Figs. 6.3 y 6.5, p. 50 y 52). Nuestra ZNCC sobre la imagen filtrada con −LoG (`NOTAS_FASE_2.md`, N1 v2) sigue la misma práctica. *Inferencia:* la tesis no compara filtros ni justifica el laplaciano de forma cuantitativa. Coincidimos en la práctica, pero eso no la valida.

2. **Usar varias alturas.** «The evolution of the AFM contrast for different tip heights is beneficial for the structural assignment» (p. 39). Trabajamos con pilas de 11 cortes (N5 v2) y 8 cortes (A9, B3).

3. **Ver lo que sale del plano y no el elemento con la misma forma.** La tesis identifica los –CH2 sp³ por un rasgo brillante (p. 39). Nuestro B3 descarta con margen el CH2 sp³ y el C=S en TOAT, y B1 v3 separa OCH3, COOH y CH3 de H (B1–B3 en `NOTAS_FASE_2.md`). El patrón coincide: la geometría fuera del plano es lo que la punta CO neutra detecta con más facilidad.

4. **Dejar el grupo R sin asignar.** La tesis dibuja «-R» los sustituyentes que no puede resolver (A19, A20, A37 y A40 en la Fig. 5.3, p. 40) y los cuenta como H en el análisis (p. 41). Nuestro «no asignamos grupo» en el sitio de M4 (`informes/resumen_2paginas.md`, «Resultado sobre la molécula 4») sigue la misma práctica del grupo de referencia.

5. **Considerar estructuras alternativas.** La tesis enumera candidatas (A7a, A27a–e, A29a y A31a–g, p. 88–89) y las descarta con un segundo observable, los orbitales por STM (p. 40). Nuestra regla 7 y las listas de «alternativas no descartadas» (N1 v2, N5 v2) tienen la misma estructura lógica. Nos falta el segundo observable independiente (§3, E11).

6. **Desconfiar de la electrostática del PPM con cargas puntuales.** La tesis muestra que su PPM no reproduce el contraste del N en la heptazina (p. 58). Nuestro B1 v3 encontró que las cargas de xTB dan entre una quinta parte y la mitad del potencial electrostático ωB97X-D4 a 3 Å, y declaramos no fiable la fila de punta cargada (`NOTAS_FASE_2.md`, B1 v3). Llegamos por otro camino a la misma advertencia.

7. **Pensar que el límite es sistemático, no el ruido.** La tesis atribuye las diferencias de contraste simulado a la geometría de adsorción (p. 58) y a la posición vertical de los átomos (p. 58, nitrenos). Nuestro N3 v3 y B1 concluyen que «el ruido no es el límite» (resumen, «¿Es el empate un límite del dato?»). Coinciden, y coincide también lo que escribió Percy Zahl sobre la sensibilidad a «Z».

8. **Calificar la confianza.** La tesis usa dos niveles cualitativos (p. 39) y su «statistical significance» (sección 5.4, p. 41) trata de si la muestra es representativa, no de la confianza en cada estructura. *Inferencia:* nuestras pruebas sintéticas y nuestra calibración (N4 v3) van más allá de lo que hace la tesis. No hay en ella un estándar cuantitativo con el que compararnos, y nuestro «las probabilidades no están calibradas» no queda por debajo de la práctica del campo.

---

## 3. Dónde podemos estar equivocados

Los ordeno por el efecto que podrían tener en nuestros resultados, de mayor a menor.

**E3. Geometría de fase gas sin sustrato metálico.**
- *Nosotros:* «Fase gas, sin metal debajo» (`informes/resumen_2paginas.md`, «Límites»). Geometrías GFN2-xTB (resumen, «Flujo»). Murchison sobre Cu(111)/Ag(111).
- *La tesis:* en metales se aconseja incluir el sustrato (p. 20). Sobre Au(111) los nitrenos se enlazan al metal, la molécula se curva en cúpula y se resuelve solo en parte (p. 50–51). Sobre NaCl, las diferencias de contraste entre simulaciones las explica la geometría de adsorción (p. 58). Una zona más oscura indica que esa parte está más cerca de la superficie (p. 49). Para el hollín usa la fase gas, pero las moléculas estaban sobre NaCl, donde la interacción es débil (p. 20 y 38).
- *Efecto posible:* alto en el sitio, sin cuantificar. Un grupo polar (NH2, OH, COOH) o un borde radical sobre Cu puede doblarse hacia el metal, desprotonarse o enlazarse. Eso cambia su altura en décimas de ångström, justo la magnitud que separa los grupos en nuestra cota (B1 v3). También deja de tener sentido la ambigüedad entre las caras «arriba» y «abajo», y con ella el resultado del etilo (N5 v2), porque el sustrato fija la cara. **El empate H/NH2/OH podría romperse en cualquier sentido.** No lo sabemos.

**E8. «La imagen ve la forma y la densidad, no el elemento».**
- *Nosotros:* «La imagen con punta neutra ve forma y densidad, no el elemento» (`informes/resumen_2paginas.md`, «¿Es el empate un límite del dato?»). Se apoya en A9 (AUC de 0,47 y 0,41 en H2Pc y TOAT sobre Au(111)) y en B3 (O frente a NH y N frente a CH dentro de la dispersión).
- *La tesis:* en la heptazina sobre NaCl, los N dan un Δf más positivo que los C (p. 49), de acuerdo con simulaciones basadas en la densidad completa (Ellner, Pou y Pérez 2017 y 2019, refs. 287 y 288). El PPM no lo reproduce (p. 58). Los heterociclos con N producen además distorsiones aparentes (p. 49).
- *Efecto posible:* moderado en la redacción y bajo en las cifras. A9 trata de descriptores *medidos* en H2Pc y TOAT sobre Au(111). Ese resultado sigue en pie, pero la frase general no. Hay casos medidos con contraste de elemento, y nuestro simulador (Lennard-Jones con cargas de xTB) es ciego a él por construcción. La frase defendible sería: «en H2Pc y TOAT sobre Au(111) la imagen no separa el elemento, y nuestro modelo no podría reproducir ese contraste aunque existiera». *Inferencia:* en H2Pc y TOAT los N y O medidos tienen un Δf algo **más negativo** que los C (A9: −6,63 frente a −6,31 Hz y −15,72 frente a −12,97 Hz). Es el sentido contrario al de la heptazina sobre NaCl, con sustrato, molécula y altura distintos. No sé si esa diferencia es real.

**E1. Rigidez lateral de la punta: 0,5 frente a 0,25 N/m.**
- *Nosotros:* 0,5 N/m y radial de 20 N/m (`configs/simulacion.yaml`, líneas 8 y 10). Elegimos 0,5 por N2, una prueba de coherencia interna sobre imágenes simuladas de coroneno y perileno que «no valida el simulador frente a experimento» (corrección de la auditoría de las 05:25).
- *La tesis:* el ppafm de la p. 48 usa una rigidez lateral de 0,25 N/m y una radial de 30 N/m.
- *Nuestro propio dato:* en P1b, el mejor residuo frente a las curvas medidas sale con 0,25 N/m (3,12 Hz, cara «arriba»), no con 0,5 (`NOTAS_FASE_2.md`, P1b).
- *Efecto posible:* bajo a moderado. En simulación contra simulación, cambiar la punta a 0,25 N/m no altera el acierto (N4 v3, «V1 punta blanda»: top-1 de 1,00). En la imagen real, el efecto de la rigidez sobre el sitio no está medido. N1 v2 dice que «no hay v2 con 0,25 N/m». Las simulaciones de los diez grupos con 0,25 N/m ya existen (`sims/paquete2/variantes_v3/<grupo>/<cara>/df_k0.25_q0.0_A*.npz`). Es una prueba barata (§4, I1).

**E2. Carga de la punta y su forma.**
- *Nosotros:* punta neutra en el método. En N9 y como molestia, −0,1 e como **monopolo** (`src/afmstruct/simulate.py`, línea 156: `--tip s`) con cargas de xTB.
- *La tesis:* −0,1 e en el O de la punta, «using a tip-electrostatics model with a dz²-like charge density» (p. 48). No dice si la electrostática de la muestra se tomó de cargas puntuales o del potencial de Hartree. La p. 22 menciona las dos opciones.
- *Efecto posible:* moderado, solo en grupos polares. La forma de la carga (s frente a dz²) cambia el signo y la extensión lateral de la interacción sobre O y N. *Inferencia, no la he comprobado en ppafm.* Pesa más el error de las cargas de xTB que medimos en B1 (de 0,18 a 0,48 veces el potencial DFT). Cambiar solo a dz² sin corregir las cargas no resolvería N frente a O.

**E7. Causas del déficit de atracción en las curvas Δf(z).**
- *Nosotros:* entre 2 y 4 Å la atracción medida es de 3,5 a 3,9 veces la simulada. Las causas (a) a (g) de P1b, en su diagnóstico, no incluyen la electrostática entre punta y muestra.
- *La tesis:* la fuerza electrostática por la diferencia de potencial de contacto es atractiva, de largo alcance y proporcional a (V − V*)² (ec. 1.9 y 1.10, p. 13). Su AFM se mide a V = 0 V (p. 17), y ella misma usa KPFS para ver desplazamientos de V* (p. 54–55).
- *Efecto posible:* sobre P1b y P2d, no sobre el orden en el sitio, porque la ZNCC es insensible a la escala. Si las curvas de Murchison se midieron con una tensión distinta de V*, hay una atracción capacitiva que ppafm no modela. Es una causa (h) que añadir. `[DATO FALTANTE: tensión de las curvas .vpdata y de las imágenes de M4, en los metadatos de los .nc/.vpdata]`. *Inferencia:* el déficit que no es uniforme en z (cociente de 0,9 a 1,0 cerca y de 3,5 a 3,9 lejos) encaja con cualquier término de largo alcance que falte, sea van der Waals del cuerpo de la punta o electrostático. La tesis no los separa.

**E5. Altura absoluta.**
- *Nosotros:* desfase de altura libre (N5 v2: ±0,5 Å por grupo; P1b: desfase óptimo de 0,80 a 0,90 Å). Malla de alturas de la sonda de 3,0 a 3,8 Å (B1, N4).
- *La tesis:* el mínimo de Δf sobre un anillo de carbono queda «usually» a d ≈ 3,9 Å (O de la punta al plano molecular). Esa es la referencia de calibración (p. 81). La inclinación del CO empieza por debajo de 3,9 Å y la resolución de enlace se obtiene hacia 3,5 Å (p. 34–35).
- *Efecto posible:* bajo para las conclusiones y útil como prueba. Nuestra malla de 3,0 a 3,8 Å queda en el régimen de resolución de enlace que describe la tesis, lo cual es coherente. Pero tenemos curvas medidas con mínimo sobre la molécula (N13: de 42,07 a 42,78 Å en Z del piezo), y no las hemos usado para fijar el cero absoluto. P1b observa que el mínimo medido queda de 0,1 a 0,5 Å más lejos que el simulado. Si el mínimo simulado sobre un anillo no cae cerca de 3,9 Å, hay un sesgo del modelo (parámetros de Lennard-Jones) independiente de nuestros datos. La referencia de 3,9 Å viene de pentaceno sobre NaCl con A = 0,5 Å (p. 81), y z* depende de la punta. No es una constante universal.

**E4. Radicales y carga local.**
- *Nosotros:* biblioteca de capa cerrada con R ∈ {H, CH3, …}. No hay variantes con un H de menos.
- *La tesis:* el hollín contiene radicales π estables (p. 44–46). Sobre metal, un centro radical puede enlazarse y quedar apagado, con la molécula deformada (p. 51). La parte más cercana a la superficie se ve más oscura (p. 49). Esto concuerda con lo que Percy Zahl escribió en Slack sobre radicales y bordes que se doblan hacia abajo. Hasta donde la he leído, la tesis no muestra un radical de hollín más oscuro sobre metal: los radicales del capítulo 5 se miden sobre NaCl.
- *Efecto posible:* desconocido. Un borde oscuro cerca del sitio podría leerse como «grupo que no encaja» cuando es un carbono radical bajado. Con geometrías de fase gas, una variante deshidrogenada seguiría plana y no reproduciría el efecto. Hace falta la losa (E3).

**E6. Amplitud.**
- *Nosotros:* supuesto D19. Los 50–70 pm de Percy Zahl serían de cero a pico, lo que en ppafm (pico a pico) equivale a 1,25 Å.
- *La tesis:* amplitud experimental de 0,5 Å (p. 16) y «oscillation amplitude A = 0.5 Å» en ppafm (p. 48), sin decir la convención. *Inferencia:* si pasó 0,5 a ppafm con el mismo significado que en el experimento, o su simulación usó la mitad de la amplitud o su versión de ppafm usaba otra convención. La tesis no permite decidirlo, así que no confirma ni refuta D19.
- *Efecto posible:* bajo. Nuestras conclusiones no cambiaron entre 0,5, 1,25 y 2,0 Å (`NOTAS_FASE_2.md`, «Corrección: ppafm usa amplitud pico a pico»).

**E9. Líneas de enlace y distorsiones.** La inclinación del CO distorsiona los anillos (p. 17 y 49), y los heterociclos con N añaden distorsiones aparentes (p. 49). La tesis no habla de caminos de enlace QTAIM. Nuestra advertencia de N11 y P2c («línea de AFM ≠ camino de enlace») no queda contradicha. Efecto bajo.

**E10. Sesgo de muestreo.** El AFM favorece las moléculas planas de 200 a 1000 Da, y las no planas son difíciles a altura constante (p. 41). Si en algún momento afirmamos algo sobre la composición de Murchison a partir de las moléculas resueltas, arrastra ese sesgo. Efecto nulo sobre el sitio de M4.

**E11. Expectativas sobre la corriente (N14).** La tesis discrimina candidatas con imágenes de orbitales en las resonancias iónicas, sobre NaCl (p. 40), y los grupos que no forman parte del sistema π no cambian esos orbitales (p. 40). *Inferencia:* sobre Cu(111) desnudo no hay resonancias desacopladas (p. 8–9). Las imágenes «in-gap» se parecen a la forma (p. 10). Un mapa de corriente en el sitio difícilmente separará NH2 de OH. La tesis no estudia este caso de forma directa.

---

## 4. Lo aprovechable e implementable

### Antes del 17-12 (horas, con lo que ya existe)

- **I1. Sensibilidad del sitio a la rigidez de la tesis.** `scripts/p4_aplicacion_sitio.py --punta 0.25 0.0` lee `df_k0.25_q0.0_A*.npz`, que ya existen para los diez grupos v3. Criterio por fijar antes de correr, como en N9: informar si cambia el grupo en cabeza o se rompe el empate H/NH2/OH. Fuente del valor: p. 48. No he ejecutado nada.
- **I2. Prueba de cordura de la altura.** En simulaciones ya hechas (coroneno y perileno de N2, o M4 con R = H), medir a qué altura de la sonda (el O) cae el mínimo de Δf sobre el centro de un anillo, con cada punta y amplitud. Comparar con d ≈ 3,9 Å (p. 81), con la cautela de que ese valor depende de la punta. Lo que sale de esta prueba es si el modelo tiene un sesgo vertical. No sirve para calibrar los datos de Murchison.
- **I3. Ajustar la redacción** del resumen y las diapositivas.
  - Acotar la frase sobre el elemento (E8) y citar la p. 49 y la p. 58 junto con Ellner 2017 y 2019.
  - Citar Lieske 2023 (ACS Nano) como precedente de dos niveles de confianza y de «-R» sin asignar.
  - Añadir «geometría de adsorción» como primera causa posible del empate.
- **I4. Añadir la causa (h)**, la fuerza electrostática por la diferencia de potencial de contacto (ec. 1.9, p. 13), al diagnóstico de P1b, y buscar en los metadatos la tensión de las curvas. Si V ≠ 0, cuantificarla sin KPFS no es posible, y hay que decirlo.

### Después del reto

- **Losa metálica.** Relajar las variantes del sitio sobre Cu(111) y correr ppafm sobre esa geometría, como hace la tesis sobre NaCl: CP2K, PBE-D3, TZV2P-MOLOPT-GTH, capa inferior fija, partiendo del sitio medido (p. 24 y 48). Es la prueba que más podría cambiar el sitio (E3). Percy Zahl menciona además potenciales de ML como atajo, con fallos. La tesis no los usa.
- **Electrostática bien hecha.** Punta dz² con −0,1 e (p. 48) y potencial de Hartree DFT o cargas CHELPG en lugar de xTB (N15). Además, un modelo basado en la densidad completa como el de Ellner, Pou y Pérez para el contraste de los heteroátomos (refs. 287 y 288, p. 49 y 58).
- **Variantes radicales** (con un H de menos) relajadas sobre el metal (E4). La tesis da el marco para clasificarlas por localización del espín (p. 44–46).
- **Más moléculas identificadas para validar o entrenar.** Las 44 estructuras de hollín A1–A44 (Fig. 5.3, p. 40, e imágenes en la Fig. 5.2, p. 39, y B.1–B.4, p. 84–87) son hidrocarburos sobre NaCl/Cu(111) con anillos de 5 y 7 miembros, –CH2 y algunos sustituyentes cortos. *Inferencia por la Fig. 5.3, mirada a baja resolución:* A2, A8, A25, A29, A31 y A33 llevan un trazo corto que parece –CH3. La p. 44 confirma que varias moléculas asignadas tienen –CH3. Sirven para el esqueleto y para CH3 frente a H, no para OH ni NH2. Los datos brutos no están en la tesis. Habría que pedirlos o buscar el material suplementario de Lieske 2023, que no he comprobado.
- **Simulación de STM con punta CO** con mezcla s:p de 2,5:1 (p. 32–34), solo si se miden orbitales sobre aislante.

### Parámetros con valor y fuente

| Parámetro | Tesis (página) | Proyecto |
|---|---|---|
| Rigidez lateral de la sonda | 0,25 N/m (p. 48) | 0,5 N/m |
| Rigidez radial | 30 N/m (p. 48) | 20 N/m |
| Carga de la punta | −0,1 e, densidad tipo dz² (p. 48) | 0 (método); −0,1 e monopolo (N9) |
| Amplitud | 0,5 Å, experimento y ppafm, sin convención declarada (p. 16 y 48) | 1,25 Å pico a pico (supuesto D19) |
| k del sensor y f0 | 1800 N/m y 30 kHz (p. 17 y 48); Q ≈ 30 000 (p. 17) | 1800 N/m y 30 229 Hz |
| Paso lateral en ppafm | 0,1 Å (p. 48) | 0,137 Å |
| Altura del mínimo de Δf sobre un anillo C (O–plano) | ≈ 3,9 Å, «usually», según la teoría (p. 81) | no usada |
| Comienzo de la inclinación del CO | zC < 3,9 Å (p. 34) | — |
| Altura típica con resolución de enlace | zC ≈ 3,5 Å (p. 35) | malla de 3,0 a 3,8 Å |
| O–C y C–Cu en la punta | 1,15 y 1,83 Å; O–Cu 2,98 Å (DFT, p. 24) | — |
| Funciones de trabajo | Cu(111) 4,94 eV; Au(111) 5,26 eV (p. 17); el NaCl las rebaja ~1 eV (p. 55) | — |
| Masa idónea para AFM | 200 a 1000 Da (p. 41) | — |

### Criterios de la tesis para grupos y elementos

- –CH2 sp³: rasgo brillante que cambia con la altura (p. 39).
- N en un heterociclo: Δf más positivo que el C sobre NaCl, y distorsiones aparentes (p. 49). El PPM no lo reproduce (p. 58).
- Parte de la molécula más cercana al sustrato (nitreno inclinado): más oscura (p. 49).
- Capa abierta: imágenes de PIR y NIR casi iguales (p. 40 y 44). Exige un aislante.
- Anillo periférico de 5 frente a 6 miembros: se distingue en el LUMO (p. 40).
- Molécula cargada sobre NaCl: dispersión del estado de interfaz, halo oscuro y V* desplazado en KPFS (p. 54–55).
- Grupo R fuera del sistema π: no cambia los orbitales frontera (p. 40), así que el STM de orbitales no lo determina.

### Referencias de la tesis que conviene leer

La bibliografía de la tesis no trae DOI: da revista, año, volumen y página. Busqué cada una en Crossref (`query.bibliographic`) exigiendo que coincidieran volumen y página, y después resolví cada DOI en `https://api.crossref.org/works/<doi>` (16-12-2026). Todas las de esta lista coinciden en título, volumen y página. Las marcadas «ya en bibliografía» están en `docs/01_bibliografia.md`.

Prioridad alta:
- [85] Lieske, Commodo et al. *ACS Nano* 2023, 17, 13563–13574. «Portraits of Soot Molecules Reveal Pathways to Large Aromatics, Five-/Seven-Membered Rings, and Inception through π-Radical Localization». doi:10.1021/acsnano.3c02194.
- [287] Ellner, Pou, Pérez. *ACS Nano* 2019, 13, 786–795. «Molecular Identification, Bond Order Discrimination, and Apparent Intermolecular Features in Atomic Force Microscopy Studied with a Charge Density Based Method». doi:10.1021/acsnano.8b08209. El PDF ya está en `reference/papers/ellner2019_acsnano.pdf`, pero el DOI no figura en la bibliografía.
- [288] Ellner, Pou, Pérez. *Phys. Rev. B* 2017, 96, 075418. «Atomic force microscopy contrast with CO functionalized tips in hydrogen-bonded molecular layers: Does the real tip charge distribution play a role?». doi:10.1103/physrevb.96.075418.
- [111] Schuler et al. *Phys. Rev. Lett.* 2013, 111, 106103. «Adsorption Geometry Determination of Single Molecules by Atomic Force Microscopy». doi:10.1103/physrevlett.111.106103.
- [189] Schulz et al. *ApJ Lett.* 2021, 908, L13. «Imaging Titan's Organic Haze at Atomic Scale». doi:10.3847/2041-8213/abd93e. Heterociclos con N en una muestra de tipo astroquímico.
- [176] Kaiser et al. *Meteorit. Planet. Sci.* 2022, 57, 644–656. «Visualization and identification of single meteoritic organic molecules by atomic force microscopy». doi:10.1111/maps.13784. **Ya en bibliografía.**

Prioridad media:
- [124] Paschke, Lieske et al. *ACS Nano* 2025, 19, 2641–2650. doi:10.1021/acsnano.4c14476 (capítulo 4).
- [60] Moll et al. *New J. Phys.* 2010, 12, 125020. doi:10.1088/1367-2630/12/12/125020. Mecanismo de Pauli. PDF local `moll2010_njp.pdf`; el DOI no figura en la bibliografía.
- [289] Moll et al. *Nano Lett.* 2014, 14, 6127–6131. «Image Distortions of a Partially Fluorinated Hydrocarbon Molecule in Atomic Force Microscopy with Carbon Monoxide Terminated Tips». doi:10.1021/nl502113z.
- [290] Kocić et al. *JACS* 2016, 138, 5585–5593. doi:10.1021/jacs.5b13461. La tesis la cita (p. 49) por las distorsiones aparentes en los heterociclos con N, pero el título que da Crossref trata de reactividad y regioselectividad en superficie. No he comprobado qué dice sobre las distorsiones.
- [77] Neu et al. *Phys. Rev. B* 2014, 89, 205407. doi:10.1103/physrevb.89.205407. PDF local `neu2014_prb.pdf`.
- [78] Boneschanscher et al. *ACS Nano* 2014, 8, 3006–3014. doi:10.1021/nn500317r. La corrugación de la muestra cambia la longitud aparente de los enlaces.
- [190] Moreno et al. *Nano Lett.* 2015, 15, 2257–2262. doi:10.1021/nl504182w. [192] Martin-Jimenez et al. *Phys. Rev. Lett.* 2019, 122, 196101. doi:10.1103/physrevlett.122.196101. Las dos tratan cómo resolver moléculas no planas.
- [66] Fatayer et al. *Science* 2019, 365, 142–145. doi:10.1126/science.aax5895. Estructura con control del estado de carga.
- [37] Mohn et al. *Appl. Phys. Lett.* 2013, 102, 073109. doi:10.1063/1.4793200. Otras puntas.
- [122] Jelínek. *J. Phys.: Condens. Matter* 2017, 29, 343002. doi:10.1088/1361-648x/aa76c7. Revisión.

Conjuntos de moléculas identificadas, útiles para la búsqueda de datos de validación (`reference/busqueda_moleculas_conocidas.md`):
- [171] Commodo et al. *Combust. Flame* 2019, 205, 154–164. doi:10.1016/j.combustflame.2019.03.042.
- [165] Martin et al. *JACS* 2021, 143, 12212–12219. doi:10.1021/jacs.1c05030.
- [173] Schuler et al. *Energy Fuels* 2017, 31, 6856–6861. doi:10.1021/acs.energyfuels.7b00805.
- [174] Fatayer et al. *JACS* 2018, 140, 8156–8161. doi:10.1021/jacs.8b02525.
- [83] Zhang et al. *Ind. Eng. Chem. Res.* 2018, 57, 15935–15941. doi:10.1021/acs.iecr.8b03962.
- [73] Zhang et al. *Energy Fuels* 2019, 33, 6088–6097. doi:10.1021/acs.energyfuels.9b00816.
- [191] Gross et al. *Nat. Chem.* 2010, 2, 821–825. doi:10.1038/nchem.765. Estructura de un producto natural.
- [187] Pavliček et al. *Nat. Nanotechnol.* 2017, 12, 308–311. doi:10.1038/nnano.2016.305. Triangulene; la tesis la cita para el rasgo de los –CH2.
- [224] Pavliček et al. *ACS Nano* 2017, 11, 10768–10773. doi:10.1021/acsnano.7b06137.
- [323] Hapala et al. *Phys. Rev. Lett.* 2014, 113, 226101. doi:10.1103/physrevlett.113.226101.

No verificadas: la ref. [177] (Schulz et al., *Proc. Combust. Inst.* 2019, 37, 885) y la [172] (Schuler et al., *JACS* 2015, 137, 9870) no las busqué. La 172 ya está en la bibliografía con doi:10.1021/jacs.5b04056. La 177 queda **[SIN VERIFICAR]**.

---

## 5. Lo que no pude leer o comprobar

- **Figuras.** Solo miré como imagen la Fig. 5.3 (p. 40). No vi las imágenes de AFM ni de STM, las Figs. 1.1–6.14 ni las del apéndice B. La lectura de los –CH3 en la Fig. 5.3 está hecha a baja resolución y es una inferencia.
- **Las fuentes primarias.** No comprobé que las referencias digan lo que la tesis les atribuye: el valor de 3,9 Å a partir de las refs. 60, 74 y 111, ni el contraste del N a partir de las 287 y 288. La 290 tiene un título que no coincide con el uso que le da la tesis.
- **La convención de amplitud de la tesis en ppafm**, ni qué versión de ppafm usó.
- **Si el PPM de la p. 48 usó cargas puntuales o el potencial de Hartree** para la muestra. La tesis no lo dice.
- **Los valores por defecto de ppafm para la punta CO.** No los comprobé en el código instalado.
- **Datos brutos y SMILES** de las 44 moléculas de hollín. No están en la tesis.
- **La tensión de las medidas de Murchison** (para E7). No miré los metadatos.
- **El capítulo 6 no está publicado** («To be submitted», p. 75). Sus resultados no han pasado revisión por pares.
- No ejecuté ninguna de las pruebas propuestas (I1, I2 e I4).
