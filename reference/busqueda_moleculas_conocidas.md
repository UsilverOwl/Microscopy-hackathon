# Búsqueda: datos y artículos con moléculas conocidas para entrenar y validar (HR-AFM, punta CO)

Fecha: 2026-12-16. Autor: subagente bibliógrafo. Complementa `docs/01_bibliografia.md` (no repite lo que ya está salvo para añadir disponibilidad de datos).

**Cómo se verificó.** Artículos: DOI resuelto en Crossref (`api.crossref.org/works/<doi>`: título, autores, revista, volumen, páginas). Conjuntos de datos: registro de la API de Zenodo (`zenodo.org/api/records/<id>`: título, licencia, lista y tamaño de archivos) y resolución `doi.org` (HTTP 302 al registro); QUAM-AFM por la API Dataverse de e-cienciaDatos. arXiv:2612.13363 por la API de arXiv. Los archivos de menos de 200 MB marcados "inspeccionado" se descargaron a un directorio temporal fuera del repositorio y se abrieron con numpy (forma de los arreglos); **no se guardó ningún dato ni PDF en el repositorio**. "Resumen" = dato tomado del abstract (OpenAlex/Crossref), sin leer el texto completo. "PDF local" = PDF ya presente en `reference/papers/`, con página.

---

## A. Datos EXPERIMENTALES públicos y descargables (prioridad para validar)

| # | Dato (DOI) / artículo (DOI) | Moléculas, sustrato | Formato y alturas (observado) | Tamaño, licencia |
|---|---|---|---|---|
| A1 | 10.5281/zenodo.10609676 / Oinonen et al., ACS Nano 16, 89-97 (2022), 10.1021/acsnano.1c06840 (ya en bibliografía) | Experimental: **1-bromo-3,5-diclorobenceno (BCB, Br + 2 Cl)**, PTCDA (anhídridos C=O), cúmulo de 7 H2O; todos sobre Cu(111) (PDF local `oinonen2022_acsnano.pdf`, pp. 5-8). Solo simulados: NCM (amida, Cl, N-metilo), PTH (piridina, hidrazida, tiofeno), TTF-TDZ | `.npz` con `data` (x,y,z), `lengthX/Y` en Å; geometría `mol.xyz` con cargas parciales. Inspeccionado: BCB-CO 512×512×**13** (13,5 Å); PTCDA-CO 256×154×**16**; agua-CO 512×512×**21**; también punta Xe (BCB 16, PTCDA 15, agua 21 alturas). **Los archivos no guardan el valor de z ni las unidades de Δf** (valores crudos del orden de 10^4) [SIN VERIFICAR: unidades y z absolutas; buscar en la SI] | `edafm-data.tar.gz` 108,7 MB (+ `molecules_rebias.tar.gz` 133 MB, geometrías de entrenamiento). CC-BY-4.0 |
| A2 | 10.5281/zenodo.13897824 / Grabarics et al., Nat. Commun. 15, 9482 (2024), 10.1038/s41467-024-53555-0 | β-ciclodextrina (glicano, **muchos –OH**, enlaces H intramoleculares) sobre Au(111), punta CO, altura constante (texto del artículo, p. 2) | **.sxm crudos de Nanonis** por figura (Fig1.zip inspeccionado: 5 archivos .sxm). Número de alturas no comprobado | 357 MB en 4 zip (Fig4.zip 291 MB, no descargado). CC-BY-4.0 |
| A3 | 10.5281/zenodo.10562769 / Alldritt et al., Sci. Adv. 6, eaay6913 (2020) (ya en bibliografía) | 1S-alcanfor (C=O, 3 CH3, esqueleto sp3) sobre Cu(111) | 5 `.npy` inspeccionados, forma (1, H, W, **10**); sin metadatos de tamaño ni z en el archivo | `afm_camphor.tar.gz` 1,1 MB (+ `molecules.tar.gz` 98 MB de geometrías). CC-BY-4.0 |
| A4 | 10.5281/zenodo.5172233 / Mallada et al., Science 374, 863-867 (2021), 10.1126/science.abk1479 | tetrakis(4-bromofenil)metano y tetrakis(4-fluorofenil)metano sobre Ag(111); **Br frente a F**, KPFM con punta Xe (preprint arXiv:2106.12984, p. 2-3) | Archivos WSxM (`.stp`, `.wsxm`) de las figuras experimentales y simuladas, parábolas KPFM `.dat` (README del registro) | 5,0 MB. CC-BY-4.0 |
| A5 | 10.5281/zenodo.10054847 / Priante et al., ACS Nano (2024), 10.1021/acsnano.3c10958 | Cúmulos de agua en Cu(111) y Au(111) (sin sustituyentes orgánicos; sirve para H-enlace y 3D) | 9 `.npz` inspeccionados, de **7 a 21** alturas | 66,6 MB. CC-BY-4.0 |
| A6 | 10.5281/zenodo.3926678 / Nakamura et al., JACS 142, 11363 (2020), 10.1021/jacs.0c02534 [SIN VERIFICAR en Crossref] | diaza[8]circuleno sobre Au(111) (N en el anillo) | Un `.gwy` de medida + entradas de DFT y PP-STM | 258 MB (incluye LOCPOT de 235 MB). CC-BY-4.0 |
| A7 | 10.5281/zenodo.16828078 / Huang et al., npj Comput. Mater. 12, 395 (2026), 10.1038/s41524-026-02243-2 | Imágenes experimentales PNG (dominio "B"): 679 archivos `A*.dat.png` (Createc, sistema no identificado) y 49 de H2O/Au(111) | PNG sueltos, sin pila z etiquetada | `PPAFM2Exp_CoAll.zip` 27,9 MB. CC-BY-4.0. **Nota:** el preprint arXiv:2509.02240 de la bibliografía ya está publicado con este DOI |

## B. Artículos experimentales con sustituyentes o distinción de elemento (sin datos públicos encontrados salvo lo indicado)

Ninguno reporta una tasa de acierto sobre un conjunto de moléculas; son estudios de caso.

- **Fatayer et al., JACS 140, 8156-8161 (2018), 10.1021/jacs.8b02525.** Productos de pirólisis de n-decano: PAH "highly methylated"; la estructura asignada por AFM se sintetizó y se verificó de nuevo por AFM (resumen). Es la validación más fuerte encontrada para –CH3: asignación ciega confirmada por síntesis.
- **Grabarics et al. 2024** (A2): posición de cada –OH deducida de las imágenes con simulación PP (resumen). Datos crudos públicos.
- **Zhang et al., Science 342, 611-614 (2013), 10.1126/science.1242603.** 8-hidroxiquinolina (–OH y N piridínico) en Cu(111); contraste de enlaces H intermoleculares. (Título y DOI por Crossref; detalle de molécula de memoria: [SIN VERIFICAR] en el texto.)
- **Han et al., Science 358, 206-210 (2017), 10.1126/science.aai8625.** Halogenobencenos autoensamblados en Ag; enlace halógeno (Crossref).
- **van der Heijden et al., ACS Nano 10, 8517-8525 (2016), 10.1021/acsnano.6b03644.** Mapas de Δf_min extraídos de cubos 3D Δf(z): moléculas estructuralmente parecidas pero químicamente distintas dan rasgos diferentes (resumen). Método directamente aplicable a nuestras pilas.
- **Kawai et al., Sci. Adv. 4, eaar7181 (2018), 10.1126/sciadv.aar7181.** Nanocintas con B, N, (y otros) sustituidos: AFM con punta funcionalizada resuelve diferencias elementales correlacionadas con radios de vdW y densidad electrónica local (resumen).
- **Schulz et al., ApJL 908, L13 (2021), 10.3847/2041-8213/abd93e.** N-PAH de análogos de neblina de Titán; mezcla compleja, N asignados por AFM (resumen). Análogo metodológico al reto (mezcla extraterrestre).
- **Hanssen et al., Angew. Chem. Int. Ed. 51, 12238 (2012), 10.1002/anie.201203960.** Breitfusina A (Br, I): AFM + cálculo para elucidar un producto natural halogenado (Crossref; título).
- **Gross et al., Nat. Chem. 2, 821-825 (2010), 10.1038/nchem.765.** Cefalandol A: primera determinación de estructura orgánica por AFM (Crossref).
- **Ebeling et al., Nat. Commun. 9, 2420 (2018), 10.1038/s41467-018-04843-z** (PDF local `ebeling2018_natcommun.pdf`). Configuración absoluta de moléculas alifáticas (sp3, sustituyentes fuera del plano).
- **Mallada et al., Nat. Commun. 14, 4954 (2023), 10.1038/s41467-023-40593-3.** π-hole por KPFM (Crossref; título). Junto con A4: el KPFM con punta adecuada distingue halógenos por su anisotropía de carga.
- **Chen et al., Nat. Commun. 14, 1460 (2023), 10.1038/s41467-023-37023-9.** Firmas orbitales de átomos metálicos en ftalocianinas (Crossref; título).
- Ya en bibliografía y relevantes aquí: Schulz 2018 (AFM+KPFM, identificación elemental), Zahl & Zhang 2019 (guía de heteroátomos N/O/S en aromáticos), Kaiser 2022, Schuler 2015.
- Revisiones para el estado del arte: **Gross et al., Angew. Chem. Int. Ed. 57, 3888-3908 (2018), 10.1002/anie.201703509**; **Fan et al., J. Chem. Phys. 164, 021002 (2026), 10.1063/5.0300899** (resumen: menciona grupos funcionales, heteroátomos y tip-tilting; acceso cerrado).
- Solo teoría, pero útil para criterios: **Fan & Chelikowsky, Small 17, 2102977 (2021), 10.1002/smll.202102977**: S e I se distinguen de C con punta CO; para N proponen otra funcionalización de punta (resumen).

## C. Conjuntos SIMULADOS para entrenar

| Dato | Contenido (fuente) | Tamaño, licencia, acceso |
|---|---|---|
| QUAM-AFM, 10.21950/UTGMZ7 (Carracedo-Cosme 2022, ya en bibliografía) | 686 000 moléculas, 24 pilas por molécula = 4 rigideces de inclinación del CO (0,40-1,00 N/m) × 6 amplitudes (0,40-1,40 Å) × 10 alturas (2,80-3,70 Å), 165 millones de imágenes 256×256; cuasiplanas (≤1,83 Å de corrugación) (PDF local `quamafm2022_jcim.pdf`, p. 4) | 294,5 GB comprimido en Dataverse (`QUAM.zip`); el artículo dice 713 GB (p. 8). **CC-BY-NC-SA-4.0** (no comercial). QUAM-AFM Lite: 10.21950/BFAU11, 0,71 GB |
| AFM-ice-Cu(111), 10.5281/zenodo.10047850 (+ Au(111) mono/bicapa 10049832, 10049856) | 1837 estructuras de hielo, 10 juegos de parámetros aleatorios, 15 alturas a 0,1 Å, formato webdataset (descripción Zenodo) | 2,2 GB; 2,2 GB; 1,7 GB. CC-BY-4.0. Sin sustituyentes orgánicos |
| "How to make good AFM tip terminations?", 10.5281/zenodo.24972483 / arXiv:2612.13363 (Manikandan, Nicolini, Hapala, 2026-12-08) | 185 pares punta-muestra; **13 muestras de grupos terminales/nucleobases**; DFT (PSI4) energía vs. altura 1,6-6,0 Å a 0,1 Å; GridFF; pilas Δf y Fz con k_lat = 0,5, 2 y 8 N/m, A = 0,5 Å (descripción Zenodo). Qué 13 grupos: [SIN VERIFICAR, en README.txt del zip] | 7,5 GB. CC-BY-4.0. El más cercano a "grupo funcional frente a contraste" con DFT explícito |
| ED-AFM molecules_rebias (A1) y ASD-AFM molecules (A3) | Geometrías `.xyz` con cargas para generar las simulaciones de entrenamiento | 133 MB y 98 MB. CC-BY-4.0 |
| ASD-STM, 10.5281/zenodo.11035026 | ~81 000 moléculas Z ≤ 35 (PDF local `asdstm2024_acsnano.pdf`, p. 3); `band.h5` con autovectores KS y cargas Mulliken | 5,8 GB. CC-BY-4.0 |
| Iones hidratados, 10.5281/zenodo.7533191 / Tang et al., Natl. Sci. Rev. 10, nwac282 (2022), 10.1093/nsr/nwac282 | Agua e hidratos de Na/K sobre Au, imágenes simuladas a varias alturas + POSCAR | 19,1 GB. CC-BY-4.0 |
| ppafm, ejemplos: 10.5281/zenodo.14222456 y 10.5281/zenodo.10563098 | Rejillas Hartree/densidad de piridina, piridina-Br-Cl, CH3Br (KPFM), PTCDA, FFPB (fluorado), ácido fórmico dímero, ftalocianina; fuerzas DFT para punta CO | 1,26 GB y 1,09 GB (archivos sueltos de 45-300 MB). CC-BY-4.0. Útiles como referencia DFT para validar ppafm sobre halógenos y N |
| CGAN simulador rápido: Carracedo-Cosme, Hapala, Pérez, Mach. Learn.: Sci. Technol. 5, 025025 (2024), 10.1088/2632-2153/ad3ee6 | Emula imágenes QUAM-AFM desde un dibujo 2D; falla con corrugación interna (resumen) | Datos no buscados |

## D. Aprendizaje automático validado con datos experimentales de moléculas conocidas

| Trabajo | Moléculas experimentales (cuántas) | Qué reportan |
|---|---|---|
| Alldritt 2020, 10.1126/sciadv.aay6913 | C60 (Fig. 2, p. 9) y 1S-alcanfor/Cu(111) en varias configuraciones (p. 11; 8 configuraciones distinguidas por STM+AFM). **2 moléculas** | Cualitativo, sin tasa de acierto en experimento (PDF local) |
| Oinonen 2022 ED-AFM, 10.1021/acsnano.1c06840 | PTCDA, BCB, agua (pp. 5-8). **3 sistemas** | Mapa electrostático; en BCB el campo positivo se asigna al Br y negativo a los Cl (p. 7). Cualitativo |
| Carracedo-Cosme 2023, ACS AMI 15, 22692, 10.1021/acsami.3c01550 | dibenzotiofeno y 2-yodotrifenileno de la literatura (p. 9). **2** | 95 % de acierto en grupos químicos **sobre imágenes teóricas** (p. 2 y p. 5); en experimento: dibenzotiofeno perfecto (4-gram 1,00), yodotrifenileno con un guion de menos (p. 9) |
| Carracedo-Cosme & Pérez 2023, npj Comput. Mater., 10.1038/s41524-023-01179-1 | 5 moléculas publicadas (aza-hexaciclo con tres C=O, 2-yodotrifenileno, porfirina, dibenzotiofeno, dendrímero) con 4, 6, 6, 10 y 3 imágenes experimentales (Fig. 5, p. 7). **5** | Cualitativo (PDF local) |
| González-Lastre 2024, J. Cheminform. 16, 130, 10.1186/s13321-024-00921-1 | BCB, 2-yodotrifenileno, PTCDA, 2,7-dibromopireno (Fig. 9, p. 14 del preprint local). **4** | 95,4 % de recuperación en teoría, 97,6 % con fórmula (p. 1); en experimento acierta yodotrifenileno y falla PTCDA; muy sensible al tamaño de barrido y píxel (p. 15). Da una puntuación de confianza (Tanimoto) |
| Oinonen 2022 grafo, MRS Bull. 47, 895, 10.1557/s43577-022-00324-3 | Ninguna validación experimental satisfactoria: el resumen dice que hay problemas de robustez antes de generalizar a imágenes reales | — |
| Kurki 2024 ASD-STM, 10.1021/acsnano.3c12654 | STM (no AFM): 4 hidrocarburos de Song et al., TOAT y 2H-Pc (pp. 10-12). **6** | El N central de TOAT queda "inconclusive" (p. 12) |
| Priante 2024 hielo y Tang 2022 hidratos | Agua/hielo, sin sustituyentes orgánicos | — |
| Huang 2026 traducción de estilo | Sin datos experimentales etiquetados; evalúa por distribuciones de propiedades estructurales (resumen) | — |

---

## Qué no encontré
- **Ningún conjunto experimental público con pilas Δf(z) de moléculas aromáticas con –OH, –NH2, –CH3, –COOH, –CHO, –CN, –SH u –OCH3** como sustituyentes. Lo más cercano: BCB (halógenos, A1), alcanfor (C=O y CH3 en sp3, A3), β-ciclodextrina (–OH en glicano, A2) y PTCDA (C=O).
- **Ningún artículo que reporte una tasa de acierto experimental** para distinguir –OH/–NH2/–CH3 ni N frente a C sobre un conjunto de moléculas conocidas; todo lo experimental son estudios de caso o 2-6 moléculas en trabajos de ML.
- No encontré datos de Zahl & Zhang 2019, Fatayer 2018, Kaiser 2022 ni Schuler 2015 en Zenodo, figshare ni Materials Cloud (búsqueda por palabras clave; no consulté material suplementario de las editoriales).
- Materials Cloud tiene registros de síntesis en superficie (p. ej. Empa) con imágenes crudas, pero son nanografenos y polímeros, no sustituyentes; no los inspeccioné.
- No pude completar búsquedas web generales sobre –NH2 (límite de la herramienta); la búsqueda sobre –NH2 se hizo solo en OpenAlex y no dio un artículo experimental HR-AFM concreto.
