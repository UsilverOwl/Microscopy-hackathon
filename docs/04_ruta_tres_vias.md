# Ruta de las tres vías: propuesta para aprobación

*Estado: PROPUESTA, pendiente del aprobado de Peter (P4 en `docs/DECISIONES.md`). Escrita el 2026-12-15 en servidor-calculo. No se ha ejecutado nada de lo que aquí se plantea.*

**En una frase:** tres vías que responden a la misma pregunta —qué grupo hay en cada sitio lateral— con información distinta, cada una evaluada por separado con las mismas pruebas y la misma métrica, y un lenguaje común (el grafo molecular con atributos) que permite que cada una alimente a las otras y que se comparen entre sí.

Cada afirmación lleva su fuente. «Verificado» significa que lo comprobé yo hoy: el DOI en Crossref, la cita en el PDF o el dato en el código instalado. Lo que solo conozco por el informe de un subagente va marcado `[TESTIMONIO]`. Lo que no se ha comprobado va marcado `[SIN VERIFICAR]`.

---

## 1. Qué condiciona el diseño

### 1.1 Lo que dan los datos (fase 1, `NOTAS_FASE_1.md`)
- Pilas de Δf a altura constante con 12 a 26 alturas en nueve carpetas; paso de 0,1 a 0,3 Å; píxel de 0,137 Å. Corriente túnel en la misma malla.
- La altura Z es la del piezo, con offset desconocido y deriva (PSJ, apéndice C; verificado en el PDF).
- **No hay amplitud de oscilación** ni en los archivos ni en el artículo. Zahl & Zhang 2019, del mismo grupo, declaran «about 50 pm» en otro trabajo sobre Au(111) (verificado en el PDF). Es una referencia para acotar, no nuestro dato.
- **No hay ninguna molécula de estructura verificada.** El PSJ llama «potenciales» a todas.
- Escala de la corriente sin verificar.

### 1.2 Lo que dice la literatura y obliga a decisiones
| Hecho | Fuente | Consecuencia |
|---|---|---|
| El mapa de los mínimos de Δf(z) por píxel tiene contraste característico de la especie química, y la altura del mínimo da diferencias de altura de adsorción con precisión de pm | van der Heijden 2016, Schuler 2013 (DOI verificados; contenido `[TESTIMONIO]`, PDF no descargados) | Existe un descriptor físico que no depende del simulador. Es la base de la vía C |
| La inclinación del CO agranda el tamaño aparente de partes de la molécula hasta un 50 % | Moll 2014 (DOI verificado; cifra `[TESTIMONIO]`) | Las longitudes aparentes no se comparan con longitudes DFT. Siempre a través de la simulación |
| Con una sola punta de CO, la red que predice el mapa electrostático da sobre experimento predicciones «not very sensible»; los autores concluyen que el segundo canal «is necessary» | Oinonen 2022 *ACS Nano* (verificado en el PDF) | Se descarta predecir electrostática por red. La electrostática entra solo por simulación con potencial DFT |
| El cGAN falla en varias moléculas experimentales y confunde N–H con O | Carracedo-Cosme 2024 `[TESTIMONIO]` | La vía de redes no se usa como juez, solo como proponente y contraste |
| El modelo de densidad completa (FDBM) reproduce la longitud aparente de enlace que Lennard-Jones + Hartree no reproduce sin una carga de punta irreal | ppafm 2024 `[TESTIMONIO]`; Ellner 2019 (DOI verificado) | Hay dos niveles de simulador físicamente distintos. Sirven para medir el error de modelo (§4, prueba V1) |
| Järvi 2021 infiere la configuración de adsorción de una molécula conocida, no la estructura química, y no cuantifica incertidumbre | Verificado en el PDF (resumen) + `[TESTIMONIO]` | No hay un método publicado que copiar para nuestra pregunta. Corrige lo que decía `docs/02` |
| Los posteriores estimados con redes pueden ser infieles (demasiado estrechos) | Hermans 2022 (arXiv verificado; contenido por título) | La calibración se mide, no se supone |

### 1.3 Lo que hay instalado (verificado hoy)
- ppafm 0.4.1: Lennard-Jones y Hartree por CPU; FDBM solo por la vía OpenCL (GPU); trae un generador de datos de entrenamiento (`ppafm/ml/Generator.py`). Parámetro `Amplitude` en Å, por defecto 1,0; `kCantilever` 1800 N/m.
- ORCA 6.1.1 en `~/soft/orca`: funciona en serie. Incluye `orca_plot`, `orca_vpot`, `orca_2aim`. **En paralelo falla** (`error termination in Startup` con el OpenMPI 4.1.8 de `~/soft/openmpi`): por resolver.
- Multiwfn 2026.9.20 en `~/soft/multiwfn`: presente, no probado.
- GPU RTX 2070 SUPER de 8 GB, con 0,85 GB ocupados ahora. El entorno `afm` no tiene PyTorch.
- Pesos preentrenados descargables sin registro (fichas de Zenodo verificadas, CC-BY-4.0): ASD-AFM (`zenodo.org/records/10514470`, 0,5 MB) dentro del paquete `ml-spm` (MIT). Graph-AFM tiene pesos pero **no tiene licencia** `[TESTIMONIO]`.
- Datos experimentales externos de molécula conocida: 1S-alcanfor sobre Cu(111) con punta CO (`zenodo.org/records/10562769`, ficha verificada; contenido no abierto).

---

## 2. Las tres vías

Notación común. Para cada molécula, la imagen da un núcleo y un conjunto de sitios laterales k = 1…m. La pregunta es P(R_k | datos) para cada sitio, con R en una biblioteca fija {–H, –CH3, –OH, –NH2, –CHO, –COOH, –C2H5, …}. **Las tres vías devuelven esa misma distribución, en el mismo formato**, para poder puntuarlas igual.

### Vía A: análisis por síntesis (la imagen se explica simulándola)
- **Qué usa:** la pila Δf(x, y, z) completa, píxel a píxel, en Hz.
- **Cómo:** candidatas → geometría → simulación ppafm → residuo frente al dato → verosimilitud → posterior. Los parámetros desconocidos θ se barren en una rejilla idéntica para todas las candidatas y se marginalizan.
- **θ y sus intervalos:** offset de Z y deriva entre cortes (libres); rigidez lateral del CO 0,24–0,5 N/m (Hapala 2014, 2016; ppafm 2024 `[TESTIMONIO]`); carga o cuadrupolo de la punta; amplitud 30–200 pm `[intervalo propuesto: centrado en los 50 pm de Zahl 2019, ampliado porque no es nuestro instrumento en esa fecha]`; registro lateral e inclinación.
- **Dos niveles de simulador:** A1, Lennard-Jones + cargas puntuales (CPU, segundos por candidata), para cribar; A2, potencial de Hartree de ORCA, y FDBM si la GPU lo permite, para las finalistas.
- **Qué puede fallar:** que la verdad no esté entre las candidatas; que el error del simulador sea mayor que la diferencia entre –OH, –NH2 y –CH3.

### Vía B: aprendizaje sobre simulaciones (la red aprende el mapa imagen → respuesta)
- **B1, red publicada.** ASD-AFM preentrenada (Alldritt 2020) aplicada a nuestras pilas → esferas de van der Waals, mapa de alturas, discos atómicos. Su entrada son 10 cortes en 1–1,5 Å `[TESTIMONIO]`; habrá que remuestrear nuestras pilas a ese formato. Se entrenó con A = 50 pm en el experimento `[TESTIMONIO]`. Se usa como **proponente** de posiciones atómicas, no como juez.
- **B2, clasificador local por sitio, entrenado aquí.** Con el núcleo fijo, se simulan miles de variantes de un sitio con θ aleatorio dentro de los mismos intervalos que la vía A, más el ruido medido. Una red pequeña recibe el recorte del sitio en todas las alturas y devuelve P(R_k). Es inferencia basada en simulación (Cranmer 2020, verificado): la red aproxima el mismo posterior que la vía A calcula por rejilla.
- **Descartado, con motivo:** mapa electrostático por red (§1.2); cGAN e identificación por nombre IUPAC (sin código publicado `[TESTIMONIO]`); huellas moleculares de González Lastre 2024 (exigen cribado contra una base de moléculas cuasiplanas; queda como extensión).
- **Qué puede fallar:** la brecha entre imagen simulada y real. Es el fallo conocido de toda esta familia.

### Vía C: descriptores físicos y química cuántica (se mide sobre la imagen y se compara con DFT)
- **C1, mapa de alturas.** Para cada píxel se ajusta la curva Δf(z) y se extrae la altura del mínimo, z*(x, y), y su profundidad. No usa simulador ni necesita la amplitud en primera aproximación `[SIN VERIFICAR: la amplitud finita desplaza el mínimo; hay que cuantificarlo con Giessibl 2001]`. Limitación propia: exige que la pila cruce el mínimo en ese píxel; sobre grupos salientes la punta suele saltar antes.
- **C2, grafo esquelético con atributos.** Esqueleto de las líneas de enlace → vértices y aristas con longitud aparente, brillo y altura z*. Con las pilas se puede aplicar la corrección de distorsión de Neu 2014 (fuerza lateral calculada del mapa 3D de Δf), que tenemos en PDF.
- **C3, DFT con ORCA para cada candidata finalista.** Geometría, alturas relativas de los átomos, potencial electrostático, energías relativas de rotámeros y tautómeros.
- **C4, QTAIM con Multiwfn** sobre la densidad de ORCA (vía `orca_2aim`): grafo molecular (caminos de enlace y puntos críticos), y en cada punto crítico de enlace ρ, ∇²ρ y elipticidad; índices de deslocalización entre pares de átomos. Tres usos:
  1. **Atributos electrónicos de arista** para el lenguaje común (§3): la elipticidad y el índice de deslocalización miden el carácter π y el orden de enlace, que es lo que Gross 2012 relaciona con el brillo y la longitud aparente de la línea en AFM.
  2. **Enlaces de hidrógeno intramoleculares** (p. ej. O–H···O=C entre un hidroxilo y un carboxilo vecinos): un camino de enlace con su punto crítico fija el rotámero y la planaridad del grupo, y eso cambia la imagen. Decide qué conformaciones entran como subhipótesis.
  3. **Figura de entrega:** el diagrama QTAIM de cada candidata superpuesto a la imagen experimental y a la simulada.
- **Advertencia que irá en el informe:** las líneas nítidas de una imagen AFM con punta CO **no** son caminos de enlace. Aparecen también donde no hay enlace, por la flexión del CO sobre crestas del potencial (Hapala 2014; Ellner 2019, cuyo título ya habla de «apparent intermolecular features»). La comparación QTAIM–imagen se hace entre el grafo QTAIM de la candidata y el esqueleto de su **imagen simulada**, y de ahí con el experimental. Una coincidencia directa entre línea AFM y camino de enlace no es evidencia.
- **Qué puede fallar:** ORCA es un código molecular; no hay losa periódica de Cu(111). Las geometrías serán en fase gas, con el núcleo restringido a un plano como aproximación de la adsorción. La altura de los grupos laterales sobre cobre real puede diferir.

---

## 3. Cómo se enriquecen: el grafo con atributos como lenguaje común

```
                 pila Δf(x,y,z) + corriente I            fórmulas de masas (FT-ICR)
                          │                                        │
        ┌─────────────────┼──────────────────┐                     │
        ▼                 ▼                  ▼                     │
   C1 mapa z*        B1 red ASD-AFM     C2 esqueleto               │
   (alturas)         (átomos, alturas)  (anillos, aristas)         │
        └────────┬────────┴─────────┬────────┘                     │
                 ▼                  ▼                              ▼
          GRAFO OBSERVADO: núcleo + sitios k, con atributos ──► candidatas (núcleo × R × rotámeros)
          (altura z*, longitud y brillo aparentes, I)                  │
                 ▲                                                     ▼
                 │                                     xTB → A1 criba (LJ) → finalistas
                 │                                                     │
                 │                              C3 ORCA: geometría, Hartree, densidad
                 │                              C4 QTAIM: grafo y atributos electrónicos
                 │                                                     │
                 │                              A2 simulación fina (Hartree / FDBM)
                 │                                                     │
                 └── comparación en el mismo lenguaje ◄── GRAFO PREDICHO de cada candidata
                                                                       │
      P_A(R_k)  vía A, rejilla ─┐                                      │
      P_B(R_k)  vía B2, red ────┼──► tabla de acuerdo + combinación ponderada (§5)
      P_C(R_k)  vía C, alturas ─┘
```

Flujos de información entre vías, cada uno con su comprobación:

1. **C1 → A y B2.** El mapa z* localiza los sitios laterales y fija el offset de Z entre cortes. Reduce el espacio de θ. *Comprobación:* la vía A se ejecuta con y sin esa información; si el resultado cambia de candidata ganadora, se reporta.
2. **B1 → candidatas.** Las posiciones atómicas que propone la red amplían la lista de núcleos cuando el esqueleto de C2 es ambiguo (anillos de 5 frente a 6). *Comprobación:* se cuenta cuántas candidatas ganadoras vinieron solo de B1.
3. **A1 → C3/C4.** La criba barata decide qué candidatas merecen DFT. *Comprobación:* para una molécula se hace DFT de todas las candidatas de un sitio, no solo las finalistas, y se mide si la criba habría descartado a la ganadora del nivel fino.
4. **C3 → A2 y B2.** El potencial de Hartree de ORCA sustituye a las cargas puntuales en la simulación y en el conjunto de entrenamiento.
5. **C4 → lenguaje común.** Los atributos QTAIM visten el grafo predicho.
6. **Vía C como juez independiente.** P_C(R_k) sale de comparar la altura z* medida en el sitio con la altura DFT del átomo más alto de cada R. No pasa por ppafm.

**La razón de fondo del diseño.** Las vías A y B comparten simulador: si ppafm se equivoca, se equivocan juntas y su acuerdo no confirma nada. La vía C1 es la única que no depende de él. Por eso el acuerdo A–B se reporta como coherencia interna, y solo el acuerdo de cualquiera de ellas con C cuenta como apoyo independiente.

---

## 4. Cómo se valida cada vía por separado

Sin moléculas de estructura conocida en el dataset, la validación se arma con cuatro pruebas de distinta naturaleza. Cada vía pasa las cuatro, sola, con los mismos casos.

| Prueba | Qué se hace | Qué mide | Qué no mide |
|---|---|---|---|
| **V0 Recuperación sintética** | Se simula una pila de una candidata con θ sorteado y el ruido medido; la vía la analiza a ciegas. Cientos de casos por molécula objetivo | Exactitud por sitio, matriz de confusión entre grupos R, calibración | Nada sobre el error del simulador: el dato y el método usan el mismo modelo |
| **V1 Desajuste de simulador** | Igual, pero el «experimento» sintético se genera con el nivel fino (Hartree o FDBM, geometría DFT) y se analiza con el nivel barato | Cuánto se degradan exactitud y calibración cuando el modelo es imperfecto. Da el factor de inflado del error (σ_eff) | El error real frente a la naturaleza; solo una cota inferior |
| **V2 Experimento externo conocido** | 1S-alcanfor/Cu(111) de Alldritt 2020: molécula conocida, con metilos, punta CO. Se le aplican las tres vías | Comportamiento sobre datos reales con respuesta conocida | Otro instrumento y otra molécula; no es nuestro caso `[contenido del archivo SIN VERIFICAR]` |
| **V3 Predicción de cortes retenidos** | En nuestros datos reales: se ajusta con la mitad de las alturas y se predicen las otras. Además, M5 (molécula 6 del PSJ, sin R pendientes) como caso casi conocido | Si el modelo ganador predice datos que no vio; no requiere conocer la verdad | No prueba que la estructura sea correcta, solo que explica la imagen mejor que las otras |

**Métricas, fijadas antes de ver resultados:**
- Exactitud top-1 y top-3 por sitio, con intervalo de confianza por bootstrap sobre casos.
- Matriz de confusión entre grupos R. Es el resultado que cuantifica el límite –CH3 / –OH / –NH2.
- Calibración: diagrama de fiabilidad y puntuación de Brier (Brier 1950; Gneiting & Raftery 2007, DOI `[TESTIMONIO]`). Un método está calibrado si, de los casos en que dice 80 %, acierta el 80 %.
- Para la vía A, calibración basada en simulación (Talts 2018, arXiv verificado): si el posterior es correcto, el rango del valor verdadero dentro de las muestras del posterior es uniforme. Una distribución en U delata un posterior demasiado estrecho.
- Coste por molécula en horas de CPU y GPU.

**Reglas contra el autoengaño:**
- Los casos sintéticos de calibración y los de evaluación son conjuntos distintos, con semillas distintas, generados antes de ajustar nada.
- Los umbrales de «pasa / no pasa» se escriben en `configs/validacion.yaml` y se confirman en git **antes** de correr V0.
- Si una vía no supera V0 con claridad en la distinción –H frente a grupo voluminoso, no se aplica a las moléculas problema.
- Si V1 muestra que el nivel barato pierde la capacidad de distinguir –OH de –NH2, la respuesta para ese par es la distribución conjunta, no un grupo.

---

## 5. Comparación y combinación
1. **Primero, por separado.** Una tabla por molécula y sitio con P_A, P_B, P_C, y la tabla de rendimiento de cada vía en V0–V3.
2. **Acuerdo.** Para cada sitio, la divergencia entre las tres distribuciones y si coinciden en el grupo más probable. Los desacuerdos se reportan como hallazgo, con la medida que los resolvería.
3. **Combinación.** Promedio ponderado de las tres distribuciones, con pesos ajustados en los casos V1 para minimizar la puntuación de Brier y evaluados en casos V1 distintos. No se multiplican las probabilidades: multiplicar supone independencia, y A y B no lo son.
4. **Entrega.** La combinada y las tres individuales, siempre juntas. Si la combinada no mejora a la mejor individual en V1, se entrega la mejor individual y se dice.

---

## 6. Paquetes de trabajo

Orden de ejecución. Las duraciones son estimaciones mías sin medida previa; se corrigen tras el paquete 0.

| Nº | Paquete | Produce | Criterio para seguir |
|---|---|---|---|
| 0 | **Infraestructura.** ORCA en paralelo; cubo de Hartree de ORCA leído por ppafm en una molécula pequeña; Multiwfn sobre una salida de ORCA; PyTorch en un entorno aparte; abrir los datos de alcanfor | Una prueba que pasa por cada pieza y los tiempos medidos | Cada pieza funciona o se declara fuera con su motivo |
| 1 | **Fase 2 ampliada.** Recorte de ventana, alineamiento entre alturas, ruido por imagen; C1 (mapa z*) y C2 (esqueleto) para M4, M1, M5 | Grafo observado con atributos e incertidumbre | El núcleo extraído coincide con el dibujado en el PSJ, o la discrepancia está explicada |
| 2 | **Simulador y pruebas V0–V2** para la vía A1 y la vía C | Tablas de exactitud y calibración; σ_eff | Umbrales de `configs/validacion.yaml` |
| 3 | **Candidatas y criba A1** sobre las moléculas problema | Lista ordenada por sitio | La estructura del PSJ está entre las candidatas |
| 4 | **ORCA + QTAIM + A2** para las finalistas | Geometrías, potenciales, diagramas QTAIM, simulación fina | Cálculos terminados con normalidad y sin frecuencias imaginarias |
| 5 | **Vía B.** B1 sobre nuestras pilas; entrenamiento y validación de B2 | P_B por sitio y su V0–V3 | Igual que el paquete 2 |
| 6 | **Comparación, combinación, V3 e informe** | Tablas del §5, figuras, límites | Auditoría con `auditor-rigor` sin hallazgos que bloqueen |

Los paquetes 4 y 5 no dependen entre sí y pueden ir en paralelo. Cada paquete cierra con la habilidad `cerrar-fase`.

---

## 7. Riesgos y cuándo paro
- **La vía B1 no acepta nuestras pilas** (paso de altura o amplitud distintos). Se reporta como resultado negativo; B2 no depende de ella.
- **ORCA en paralelo no se resuelve.** Los cálculos van en serie, varios a la vez; se reduce el número de finalistas.
- **FDBM no cabe en la GPU de 8 GB o la GPU está ocupada.** A2 se queda en Hartree por CPU.
- **V2 falla en las tres vías.** Paro y lo discutimos: significaría que el simulador no sirve con datos reales.
- **Paro siempre** al cerrar cada paquete, y antes si un resultado contradice una hipótesis de este documento.

---

## 8. Decisiones que necesito de Peter
1. **Aprobar o corregir esta ruta** (P4).
2. **Moléculas objetivo** (P3): M4 (molécula 4), M1 (molécula 13), M5 (molécula 6, control).
3. **Nivel de teoría en ORCA.** Es tu terreno. Mi propuesta de partida: geometría con un método compuesto barato (r²SCAN-3c) y densidad y potencial con un híbrido y base triple-zeta. ¿Qué funcional y base quieres para la densidad que alimenta QTAIM y el potencial?
4. **Fase gas con núcleo plano** como aproximación de la adsorción, o intentar un cúmulo de cobre bajo la molécula.
5. **PyTorch y GPU.** Instalar PyTorch en un entorno aparte y usar la RTX 2070 cuando esté libre.
6. **Escribir a Percy Zahl** (P2) para pedir la amplitud y la escala de corriente. Quita un parámetro libre a las tres vías.
7. **Graph-AFM sin licencia:** lo dejo fuera salvo que digas lo contrario.

---

## 9. Referencias añadidas para esta ruta
DOI verificados hoy en Crossref (título, primer autor, revista, volumen y año coinciden). Pendientes de pasar a `docs/01_bibliografia.md` y a Zotero con la habilidad `anadir-referencia` cuando se apruebe la ruta.

- Schuler et al. 2013, *Phys. Rev. Lett.* 111, 106103. doi:10.1103/PhysRevLett.111.106103. Sin PDF local.
- van der Heijden et al. 2016, *ACS Nano* 10, 8517. doi:10.1021/acsnano.6b03644. Sin PDF local.
- Moll et al. 2010, *New J. Phys.* 12, 125020. doi:10.1088/1367-2630/12/12/125020. PDF local.
- Moll et al. 2014, *Nano Lett.* 14, 6127. doi:10.1021/nl502113z. Sin PDF local.
- Neu et al. 2014, *Phys. Rev. B* 89, 205407. doi:10.1103/PhysRevB.89.205407. PDF local.
- Ellner, Pou, Pérez 2019, *ACS Nano* 13, 786. doi:10.1021/acsnano.8b08209. PDF local (versión de autor).
- Carracedo-Cosme et al. 2023, *ACS Appl. Mater. Interfaces* 15, 22692. doi:10.1021/acsami.3c01550. PDF local.
- González Lastre et al. 2024, *J. Cheminform.* 16, 130. doi:10.1186/s13321-024-00921-1. PDF local (versión arXiv).
- Cranmer, Brehmer, Louppe 2020, *PNAS* 117, 30055. doi:10.1073/pnas.1912789117. PDF local (arXiv).
- Talts et al. 2018, arXiv:1804.06788. PDF local.
- Hermans et al. 2022, arXiv:2110.06581. PDF local.
- Giessibl 2001, *Appl. Phys. Lett.* 78, 123. doi:10.1063/1.1335546. PDF local.
- Giessibl 2019, *Rev. Sci. Instrum.* 90, 011101. doi:10.1063/1.5052264. PDF local.
- Ebeling et al. 2018, *Nat. Commun.* 9, 2420. doi:10.1038/s41467-018-04843-z. PDF local.
- Schuler et al. 2017, *Chem. Sci.* 8, 2315. doi:10.1039/C6SC04698C. Sin PDF local.
- Zahl et al. 2021, *Nanoscale* 13, 18473. doi:10.1039/D1NR04471K. Sin PDF local.

Citadas a partir del informe del subagente y **no** verificadas por mí: Brier 1950; Gneiting & Raftery 2007; Welker 2012 (PDF local); Boneschanscher 2014; Mohn 2011.

No tengo referencia verificada para QTAIM ni para Multiwfn en la bibliografía del proyecto `[DATO FALTANTE: citas de Bader y de Multiwfn; añadirlas antes de usarlas en el informe]`.

Correcciones que esta revisión impone a `docs/01_bibliografia.md`, sin aplicar todavía:
- Järvi 2021 infiere configuración de adsorción, no estructura química.
- Schulz 2018 trata B frente a N en nitruro de boro hexagonal, no moléculas `[TESTIMONIO]`.
- El artículo del cGAN se publicó en 2024 (*npj Comput. Mater.* 10, 19) `[TESTIMONIO]`.
