# Enunciado del reto 1.4 (transcrito de `reference/enunciado_reto_1_4.jpg`)

**1.4. Molecular Structure Determination by High-resolution Scanning Probe Microscopy** (Eric Altman, Yale; Percy Zahl, BNL)

**Challenge:** Determine the chemical structure of unknown molecules using high-resolution non-contact atomic force microscopy (NC-AFM) and tunneling-current images. The goal is to identify which atoms are present and how they are connected, combining the measured data, background information about the molecules, and the rules of chemistry.

**Input:**
- HR-(NC-)AFM frequency-shift (Δf) images and tunneling-current (I) maps.
- Background information about the sample and possible chemical elements.
- For validation, see simulation tool "PPAFM" in references.

**Expected output:**
- A workflow for determining molecular structures from the provided data.
- Candidate molecular structures, including atomic identities and chemical connectivity.
- With particular focus on often slightly out of plane functional side groups besides the mostly easy to see aromatic carbon core configuration.
- Statistical confidence estimates for the proposed structures.

**Dataset:** https://bnlbox.sdcc.bnl.gov/index.php/s/KYHRaHm9jJLqWpr

**Specific data of interest** (see HR-AFM images/structures, with pending unclear -R groups): https://iopscience.iop.org/article/10.3847/PSJ/ae9a8d

**Selected references and background:** https://www.bnl.gov/newsroom/news.php?a=123172 (la imagen corta la lista; revisa la página del reto para el resto).

## Lo que ya sabemos del artículo de referencia (PSJ, 2026)
- Frye-Jones, Aguilera, Zahl, Marshall, Rodgers. Materia orgánica soluble (SOM) de los meteoritos Murchison y Aguas Zarcas. doi: 10.3847/PSJ/ae9a8d
- Técnicas: FT-ICR MS de 21 T (fórmulas elementales) + HR-AFM con punta CO (sensor qPlus, ~30 kHz, k ≈ 1800 N/m) sobre Cu(111) a ~5 K.
- Extractos: cloroformo (dominan cadenas saturadas) y acetona (estructuras tipo archipiélago con núcleos aromáticos).
- Muchos grupos R quedaron sin resolver. –CH3, –OH y –NH2 son difíciles de distinguir. Los grupos laterales no planares se ven brillantes.
- La asignación se hizo por química + fórmulas de MS. Los autores dicen que hacen falta compuestos modelo y que el ML aún no es fiable para estas muestras.
- Implicación: las fórmulas de MS son una **restricción a priori** muy valiosa (número de C, H, N, O, S, insaturaciones) para acotar los candidatos.
