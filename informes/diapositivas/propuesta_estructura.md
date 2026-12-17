# Propuesta de estructura de las diapositivas (17-12, para decidir con Peter)

**Diagnóstico de la versión actual** (no es solo la de GitHub: la del repositorio local tiene el mismo problema):
figuras de varios paneles metidas en media columna, rótulos internos ilegibles al tamaño de la diapositiva, mucho
texto en viñetas y el tema por defecto de Beamer. Varias figuras de apoyo tienen además los rótulos en español.

**Principio:** una idea por diapositiva, con el título como frase-mensaje, **una figura grande** (≥ 70 % del área) rehecha
a tamaño de diapositiva (letra ≥ 14 pt a pantalla completa, en inglés) y como mucho tres líneas de texto. Las cifras van
en la figura o en una línea, no en viñetas. Cita corta abajo en cada diapositiva.

## Cuerpo principal (video de 2 min: 9 diapositivas, ~13 s cada una)

| # | Mensaje (título) | Figura | ¿Existe? |
|---|---|---|---|
| 1 | Título, autores, afiliaciones, Challenge 1.4 | logos institucionales si los hay | autores por confirmar |
| 2 | *The skeleton is visible; the side groups are the hard part* | pila medida de M4 a 4 alturas + estructura propuesta con el sitio R | rehacer (EN, grande) |
| 3 | *Every candidate goes through the same test* | diagrama del flujo: SMILES → xTB / DFT → ppafm → registro → ZNCC; capa QTAIM; validación | **nueva** |
| 4 | *The simulation reproduces what the CO tip sees* | medida frente a simulada a 3 alturas, misma pose | rehacer (EN) |
| 5 | *Electronic structure behind the contrast* | **grafos moleculares QTAIM** (BCP, RCP, caminos de enlace) de H, NH2, OH, SH en el sitio + ∇²ρ | **nueva** (grafos) + existente (∇²ρ) |
| 6 | *Atom by atom, the image follows the electron density* | Δf medido frente a ρ DFT a 3 Å (H2Pc, TOAT) y AUC del elemento | existe (A9) |
| 7 | *On known molecules the true structure ranks first* | TOAT/H2Pc medida + sitio + barras verdad − candidata | rehacer (imágenes + barras) |
| 8 | *How much can be told apart: NH2 vs OH is below the tip/conformation spread* | matriz de detectabilidad (B1 v3) + efecto de la electrostática DFT (C2) | existe + **nueva** (C2) |
| 9 | *Molecule 4: no assignment; OH most compatible, H not excluded* | diferencia frente a H con barras de error, con y sin electrostática | existe + C2 |
| 10 | *What would settle it* | 3–4 iconos/líneas: punta calibrada, KPFM, sustrato, curvas sobre el sitio; URL del repositorio | texto |

## Apoyo (no se muestran en el video)
Curvas puntuales Δf(z); PTCDA y señuelos; recuperación sintética; comparación con la tesis de Lieske; referencias.

## Figuras nuevas que hay que hacer
1. Diagrama del flujo (matplotlib, vectorial).
2. Grafos moleculares QTAIM del sitio para H, NH2, OH y SH: puntos críticos de enlace y de anillo de `CPprop.txt`
   (Multiwfn), caminos de enlace calculados por Multiwfn (no rectas), coloreados por ρ o ∇²ρ en el BCP.
3. Pila medida de M4 y comparación medida/simulada en inglés y a tamaño de diapositiva.
4. TOAT y H2Pc: imagen medida con la simulación de la verdad y el sitio marcado.
5. C2: separación NH2–OH y sitio de M4 con y sin electrostática DFT.

## Formato (a decidir)
- **A. Beamer (PDF)**, rehecho con tema propio y figuras a página completa. Reproducible desde el repositorio; editar
  exige tocar el Markdown/LaTeX.
- **B. PowerPoint (.pptx)** generado por script (python-pptx, habría que instalarlo) y exportado a PDF con LibreOffice.
  Peter puede retocarlo a mano para grabar el video.
