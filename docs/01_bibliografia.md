# Revisión bibliográfica priorizada

Estado de verificación:
- **[V]** verificado (DOI y contenido comprobados durante la revisión previa).
- **[C]** referencia clásica muy citada; DOI escrito de memoria, **verificar en la fase 0** antes de citarla en el informe.

Prioridad: ★★★ leer antes de empezar · ★★ leer antes de la fase en la que se usa · ★ consulta.

---

## A. El problema concreto y los datos

| Prio | Referencia | Por qué importa |
|---|---|---|
| ★★★ | **[V]** Frye-Jones, Aguilera, Zahl, Marshall, Rodgers (2026). SOM de los meteoritos Murchison y Aguas Zarcas por FT-ICR MS + HR-AFM. *Planetary Science Journal* 7:213 (31 pp). doi:10.3847/PSJ/ae9a8d | Es el artículo de los datos. Define las moléculas con grupos R pendientes, las condiciones de medida (punta CO, Cu(111), 5 K, qPlus) y las fórmulas de MS que sirven de prior. |
| ★★ | **[V]** Kaiser et al. (2022). HR-AFM de materia orgánica de Murchison. *Meteoritics & Planetary Science*. doi:10.1111/maps.13784 | Antecedente directo del mismo tipo de muestra; muestra qué motivos estructurales aparecen y cómo se asignaron. |
| ★★ | **[V]** Zahl & Zhang (2019). Identificación de heteroátomos en moléculas de petróleo por AFM/STM. *Energy & Fuels*. doi:10.1021/acs.energyfuels.9b00165 | Mismo grupo (Zahl, BNL). Criterios empíricos para distinguir N, O, S en imágenes AFM/STM: base para el mapa de corriente I. |
| ★ | **[V]** Schuler, Meyer, Peña, Mullins, Gross (2015). Estructuras de asfaltenos por AFM. *JACS* 137, 9870-9876. doi:10.1021/jacs.5b04056 | Referente de la estrategia "mezcla compleja → imagen molécula a molécula → asignación química"; útil para la sección de limitaciones. |

## B. Física de la imagen y simulación (validación con PPAFM)

| Prio | Referencia | Por qué importa |
|---|---|---|
| ★★★ | **[V]** ppafm: Probe-Particle Model para simulación AFM/STM (2024). *Computer Physics Communications* 305, 109341. doi:10.1016/j.cpc.2024.109341 · código: https://github.com/Probe-Particle/ppafm · `pip install ppafm` (v0.4.1 en PyPI a dic. 2026) | Herramienta de validación que pide el reto. Simula Δf con punta CO flexible (Lennard-Jones + electrostática opcional desde potencial de Hartree). |
| ★★★ | **[V]** Hapala, Kichin, Wagner, Tautz, Temirov, Jelínek (2014). Mecanismo de la imagen de alta resolución con puntas funcionalizadas. *Phys. Rev. B* 90, 085421. doi:10.1103/PhysRevB.90.085421 | Explica por qué la flexión de la punta CO produce las "líneas de enlace" y artefactos (enlaces aparentes, distorsiones). Imprescindible para no sobreinterpretar. |
| ★★ | **[V]** Gross, Mohn, Moll, Liljeroth, Meyer (2009). Estructura química de una molécula resuelta por AFM. *Science* 325, 1110. doi:10.1126/science.1176210 | Origen de la técnica con punta CO (pentaceno). |
| ★★ | **[V]** Gross et al. (2012). Discriminación de orden de enlace por AFM. *Science* 337, 1326-1329. doi:10.1126/science.1225621 | Longitud aparente y brillo del enlace frente a orden de enlace; útil para asignar el núcleo aromático. |
| ★★ | **[V]** Hapala et al. (2016). Mapeo del campo electrostático de moléculas con STM/AFM de alta resolución. *Nat. Commun.* doi:10.1038/ncomms11560 | La electrostática de la punta CO cambia el contraste sobre heteroátomos y grupos polares (–OH, –NH2): pista clave para nuestro foco. |
| ★ | **[V]** Schulz, Ritala, Krejčí, Seitsonen, Foster, Liljeroth (2018). Identificación elemental combinando AFM y KPFM (*Elemental Identification by Combining Atomic Force Microscopy and Kelvin Probe Force Microscopy*). *ACS Nano*. doi:10.1021/acsnano.7b08997 (título corregido en fase 0 según Crossref) | Contraste electrostático; ayuda a modelar la carga de la punta en ppafm. |
| ★ | **[V]** Sader & Jarvis (2004). Fórmulas exactas de conversión Δf → fuerza. *Appl. Phys. Lett.* 84, 1801. doi:10.1063/1.1667267 | Si hay series en z (Δf(z)), permite pasar a fuerza y comparar con simulación de forma más física. |
| ★★★ | **[V]** Lieske, L.-A. (2025). *Scanning probe microscopy applied to single molecules: contrast mechanism of functionalized tips, incipient soot elucidation and tip-induced chemistry*. Tesis doctoral, Universität Regensburg (dir. L. Gross, J. Repp). doi:10.5283/epub.77605 (DataCite; comprobado en api.datacite.org) · CC BY-ND 4.0 · PDF local `reference/papers/lieske2025_tesis_regensburg.pdf` | Recomendada por Percy Zahl (Slack del reto, 16-12). Mecanismo de contraste con puntas funcionalizadas y elucidación de moléculas de hollín incipiente, un problema análogo al nuestro. Revisión frente al proyecto: `reference/revision_lieske2025.md` |
| ★★ | **[V]** Ellner, M.; Pou, P.; Pérez, R. (2019). Molecular Identification, Bond Order Discrimination, and Apparent Intermolecular Features in Atomic Force Microscopy Studied with a Charge Density Based Method. *ACS Nano* 13, 786–795. doi:10.1021/acsnano.8b08209 (Crossref, 17-12) | Modelo de densidad completa (FDBM) que usamos en A-FDBM; contraste N/C según Lieske 2025 |

## C. Aprendizaje automático: de la imagen a la estructura

| Prio | Referencia | Por qué importa |
|---|---|---|
| ★★★ | **[V]** Alldritt et al. (2020). Reconocimiento automatizado de estructura en AFM con redes neuronales. *Science Advances* 6, eaay6913. doi:10.1126/sciadv.aay6913 | Pilas de imágenes a distintas alturas → descriptores (átomos, alturas, electrostática). Base del enfoque de ML entrenado con simulaciones ppafm. |
| ★★ | **[V]** Oinonen et al. (2022). Mapeo electrostático (ED-AFM) con dos puntas. *ACS Nano*. doi:10.1021/acsnano.1c06840 | Electrostática de la molécula desde AFM: identificación de heteroátomos. |
| ★★ | **[V]** Oinonen et al. (2022). Grafo molecular a partir de imágenes AFM. *MRS Bulletin*. doi:10.1557/s43577-022-00324-3 | Predice directamente el grafo (átomos + enlaces): equivalente ML de nuestra salida. |
| ★★ | **[V]** Kurki, Oinonen, Foster (2024). Automated Structure Discovery for Scanning Tunneling Microscopy (ASD-STM). *ACS Nano* 18, 11130-11138. doi:10.1021/acsnano.3c12654 | Uso conjunto de corriente túnel e imagen AFM; relevante porque tenemos mapas I. |
| ★ | **[V]** Carracedo-Cosme et al. (2022). QUAM-AFM: base de datos de imágenes AFM simuladas. *J. Chem. Inf. Model.* doi:10.1021/acs.jcim.1c01323 | Datos de entrenamiento y pruebas sintéticas ya hechas. |
| ★ | **[V]** Generación imagen→estructura con cGAN. *npj Comput. Mater.* doi:10.1038/s41524-023-01179-1 | Alternativa generativa. |
| ★ | **[V]** Traducción de estilo simulado→experimental para AFM. arXiv:2509.02240 | Atacar la brecha de dominio simulación/experimento, el riesgo principal del ML. |

## D. Inferencia y confianza estadística

| Prio | Referencia | Por qué importa |
|---|---|---|
| ★★★ | **[V]** Järvi et al. (2021). Determinación de estructura molecular en superficies con inferencia bayesiana. *Adv. Funct. Mater.* doi:10.1002/adfm.202010853 | Marco bayesiano para comparar estructuras candidatas con datos: modelo directo para nuestras "estimaciones de confianza". |
| ★ | Guo et al. (2017), "On Calibration of Modern Neural Networks", ICML (arXiv:1706.04599) **[V]** | Calibración de probabilidades (temperature scaling, diagramas de fiabilidad) para las salidas de ML. |

## E. Métodos y programas

Verificadas el 2026-12-16 contra Crossref (`api.crossref.org/works/<doi>`: título, autores, año, revista, volumen, número, páginas) y con el DOI resuelto en doi.org (302 a la página del editor). Las páginas finales de las dos de PCCP salen de la URL del editor, porque Crossref solo da la primera. Sin PDF local.

| Prio | Referencia | Por qué importa |
|---|---|---|
| ★★ | **[V]** Bader, R. F. W. (1990). *Atoms in Molecules: A Quantum Theory*. International Series of Monographs on Chemistry 22. Oxford: Clarendon Press, 438 pp. ISBN 0-19-855168-1 (978-0-19-855168-3); sin DOI. Verificada por ISBN en Open Library. | Texto fundacional de QTAIM: puntos críticos de la densidad, cuencas atómicas y laplaciano ∇²ρ que usamos como descriptores. |
| ★★ | **[V]** Bader, R. F. W. (1991). A quantum theory of molecular structure and its applications. *Chem. Rev.* 91(5), 893-928. doi:10.1021/cr00005a013 | Revisión citable con DOI de la misma teoría; alternativa breve al libro para las diapositivas. |
| ★★ | **[V]** Lu, T.; Chen, F. (2012). Multiwfn: A multifunctional wavefunction analyzer. *J. Comput. Chem.* 33(5), 580-592. doi:10.1002/jcc.22885 | Programa con el que calculamos puntos críticos QTAIM, laplaciano y mapas de densidad. |
| ★★ | **[V]** Lu, T. (2024). A comprehensive electron wavefunction analysis toolbox for chemists, Multiwfn. *J. Chem. Phys.* 161(8), 082503. doi:10.1063/5.0216272 | Cita actualizada de Multiwfn; conviene darla junto a la de 2012. |
| ★★ | **[V]** Neese, F. (2025). Software Update: The ORCA Program System—Version 6.0. *WIREs Comput. Mol. Sci.* 15(2), e70019. doi:10.1002/wcms.70019 | Cita oficial de ORCA 6; el proyecto usa ORCA 6.1.1 (`~/soft/orca`). |
| ★ | **[V]** Neese, F. (2022). Software update: The ORCA program system—Version 5.0. *WIREs Comput. Mol. Sci.* 12(5), e1606. doi:10.1002/wcms.1606 | Solo si se citan cálculos hechos con ORCA 5; no es la versión en uso. |
| ★★ | **[V]** Bannwarth, C.; Ehlert, S.; Grimme, S. (2019). GFN2-xTB—An Accurate and Broadly Parametrized Self-Consistent Tight-Binding Quantum Chemical Method with Multipole Electrostatics and Density-Dependent Dispersion Contributions. *J. Chem. Theory Comput.* 15(3), 1652-1671. doi:10.1021/acs.jctc.8b01176 | Método de relajación rápida de geometrías y confórmeros de los candidatos. |
| ★★ | **[V]** Grimme, S.; Hansen, A.; Ehlert, S.; Mewes, J.-M. (2021). r2SCAN-3c: A "Swiss army knife" composite electronic-structure method. *J. Chem. Phys.* 154(6), 064103. doi:10.1063/5.0040021 | Método compuesto con el que optimizamos geometrías en ORCA antes del cálculo de densidad. |
| ★★ | **[V]** Najibi, A.; Goerigk, L. (2020). DFT-D4 counterparts of leading meta-generalized-gradient approximation and hybrid density functionals for energetics and geometries. *J. Comput. Chem.* 41(30), 2562-2572. doi:10.1002/jcc.26411 | Define ωB97X-D4: el resumen dice que presenta los parámetros de amortiguamiento D4 para construir las contrapartes D4 de ωB97X-V y ωB97M-V. Es el funcional de nuestras densidades y ESP. |
| ★ | **[V]** Mardirossian, N.; Head-Gordon, M. (2014). ωB97X-V: A 10-parameter, range-separated hybrid, generalized gradient approximation density functional with nonlocal correlation, designed by a survival-of-the-fittest strategy. *Phys. Chem. Chem. Phys.* 16(21), 9904-9924. doi:10.1039/c3cp54374a | Funcional de partida sobre el que Najibi y Goerigk construyen ωB97X-D4; citarlo junto a ellos. |
| ★ | **[V]** Caldeweyher, E.; Ehlert, S.; Hansen, A.; Neugebauer, H.; Spicher, S.; Bannwarth, C.; Grimme, S. (2019). A generally applicable atomic-charge dependent London dispersion correction. *J. Chem. Phys.* 150, 154122. doi:10.1063/1.5090222 | Modelo de dispersión D4 que usan ωB97X-D4 y r2SCAN-3c; opcional en las diapositivas. |
| ★★ | **[V]** Weigend, F.; Ahlrichs, R. (2005). Balanced basis sets of split valence, triple zeta valence and quadruple zeta valence quality for H to Rn: Design and assessment of accuracy. *Phys. Chem. Chem. Phys.* 7(18), 3297-3305. doi:10.1039/b508541a | Bases def2 (def2-TZVP en nuestros cálculos de densidad). |
| ★★ | **[V]** Hirshfeld, F. L. (1977). Bonded-atom fragments for describing molecular charge densities. *Theor. Chim. Acta* 44(2), 129-138. doi:10.1007/BF00549096 | Partición de Hirshfeld para las cargas atómicas que entran en los descriptores por átomo. |
| ★ | **[V]** RDKit: Open-source cheminformatics. https://www.rdkit.org · Zenodo, DOI conceptual (todas las versiones) doi:10.5281/zenodo.591637; versión en uso 2026.09.3 (Zenodo resuelve a la versión Release_2026_09_3, doi:10.5281/zenodo.24569577, 2026-11-26). | SMILES canónicos, conectividad y descriptores de los candidatos. ASE no se cita: no hay `import ase` en `src/`, `scripts/` ni `configs/`. |

## Lagunas detectadas
- Pocos trabajos cuantifican la incertidumbre de la asignación de **grupos laterales** (–CH3 / –OH / –NH2) con datos experimentales reales; aquí está la contribución posible de la hackathon.
- Brecha simulación-experimento (ruido, deriva, inclinación de la punta, adsorción no plana): es el riesgo principal tanto del ajuste con ppafm como del ML.

## Tarea de la fase 0 (hecha el 2026-12-15)
Todas las [C] verificadas contra Crossref (título, autores, año, revista, volumen, páginas) y arXiv (Guo 2017). PDF de acceso abierto en `reference/papers/` (no versionados); detalle en `NOTAS_FASE_0.md`.

Verificar todas las **[C]**, descargar los PDF de acceso abierto disponibles a `reference/papers/` (sin saltarse muros de pago) y actualizar las marcas a **[V]**.

Actualización 2026-12-15 (fase 1): añadido el PDF de Schulz 2018 (CC-BY). Pendientes de descarga manual: Kaiser 2022 y Oinonen 2022 *MRS Bull.*
