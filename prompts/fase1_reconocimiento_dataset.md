Lee CLAUDE.md, NOTAS_FASE_0.md y la sección "Fase 1" de docs/03_plan_fases.md. Esta fase es de SOLO LECTURA sobre los datos.

1. Dataset: comprueba si ya hay archivos en data/raw/. Si no, intenta descargar el enlace compartido de Nextcloud https://bnlbox.sdcc.bnl.gov/index.php/s/KYHRaHm9jJLqWpr (prueba añadiendo /download; guarda en data/raw/ y descomprime ahí). Si pide contraseña o falla, no insistas: dime exactamente qué hacer para descargarlo a mano y detente.
2. Crea data/raw/MANIFEST.csv con ruta, tamaño, SHA-256, fecha y origen de cada archivo.
3. Haz un reconocimiento del contenido sin cargar binarios enteros en el contexto: tipos de archivo, lectores necesarios (verifica que el lector elegido lee bien los metadatos), canales, tamaños de píxel, alturas z, sesgo, amplitud, f0, y cualquier README o documento incluido.
4. Construye results/tables/inventario.csv (una fila por imagen) y una galería en results/figures/galeria/ (una figura por molécula con todos sus canales y alturas).
5. Relaciona las imágenes con las moléculas del artículo PSJ (doi 10.3847/PSJ/ae9a8d): cuáles tienen estructura asignada y cuáles grupos R pendientes. Si no puedes acceder al artículo, dilo y trabaja con lo que haya en el dataset.
6. Responde por escrito: ¿hay pilas en z? ¿mapas I alineados con Δf? ¿metadatos físicos suficientes para comparar con simulación en Hz? ¿cuántas moléculas tienen R pendientes?
7. Propón 2 a 4 moléculas objetivo con justificación y, si los datos obligan, cambios a docs/02_metodologia_pipeline.md (proponlos, no los apliques).
8. Verifica con las sumas que data/raw/ no cambió. Escribe NOTAS_FASE_1.md, commit y detente.
