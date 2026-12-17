# Bitácora del reto 1.4

Una entrada por paso, de la más antigua a la más reciente. Cada entrada responde: qué se hizo, qué salió y qué sigue.

## 2026-12-15

**Fase 0: entorno listo.** Están instalados ppafm, RDKit, ASE y xtb. El simulador reproduce su ejemplo oficial en unos 20 s. Las referencias están verificadas. → [fase0_entorno.md](fase0_entorno.md)

**Bibliografía en Zotero.** Se subieron 20 referencias a la colección *Hackathon* (etiqueta `reto-1.4-AFM`), 13 con PDF de acceso abierto. Ojo: varios PDF son la versión preprint (arXiv o Research Square), no la publicada.

**Datos: la vía oficial está cerrada y se encontró otra.** El enlace de Nextcloud del BNL pide contraseña. El artículo PSJ remite a un depósito público en Zenodo (doi:10.5281/zenodo.18891055, CC-BY). Ahí están los **mapas HR-AFM de las moléculas del extracto de acetona de Murchison**, que son justo las de la Figura 10, la de los grupos R pendientes. Se descargaron los 72 archivos, todos con el checksum correcto.

**Qué hay en los datos (primer vistazo).** Hay 13 carpetas de moléculas (M0 a M11 y M2b) con 2042 imágenes `.nc` del programa GXSM. Cada barrido trae varios canales: Δf (`Freq`), corriente túnel (`ITunnel`), z (`Topo`), amplitud, fase y excitación. Se escribió y probó un lector (`src/afmstruct/io.py`). Δf sale en Hz, con píxeles de 0,137 Å y un sesgo de 20 mV.

**Servidor servidor-calculo evaluado.** Está libre (carga 0,5 de 64 hilos y 219 GB de RAM disponibles). Se usa con prioridad baja y sin pasar de 32 hilos para no molestar a otro usuario ni a otro usuario. El entorno `afm` también está instalado allí. → [computo_servidor-calculo.md](computo_servidor-calculo.md)

**Decisión: seguir trabajando desde el servidor.** El proyecto, con su historial git y los datos, se trasladó a `servidor-calculo:~/Hackathon/reto-1-4-afm`.

**Siguiente:** completar la fase 1 (inventario, galería, relación con la Figura 10 y moléculas objetivo).

**Traspaso al servidor completado.** Los datos están descargados y verificados en servidor-calculo (3272 archivos idénticos al manifiesto). Se arregló el `.bashrc` del servidor: el mensaje de GROMACS solo sale en sesiones interactivas, así que `rsync` y `scp` ya funcionan. Se instaló la definición de terminal de kitty para que copiar y pegar vaya bien por SSH. Desde aquí, el trabajo sigue en el servidor.

**Fase 1 terminada (servidor-calculo, tarde).** Se inventariaron las 2042 imágenes. Cada imagen resultó ser un mosaico: una ventana recién medida rodeada de restos de barridos anteriores; se separa de forma objetiva y quedan 219 barridos limpios. Nueve carpetas tienen pilas de 12 a 26 alturas. Seis carpetas quedaron identificadas con moléculas de la Figura 10 por las alturas impresas en el artículo (M1 = 13, M4 = 4, M7 = 2, M3 = 1, M0 = 5, M5 = 6). Faltan la amplitud de oscilación en Å y una molécula de estructura conocida. Se proponen M4, M1 y M5 como objetivo. → [fase1_datos.md](fase1_datos.md)

**PDF.** Se añadió Schulz 2018 a `reference/papers/` (14 de 20). Kaiser 2022 y Oinonen 2022 *MRS Bull.* hay que bajarlos a mano; los 4 de pago no se descargan.

**Siguiente:** Peter decide sobre la validación, la consulta a Percy Zahl y las moléculas objetivo; después, fase 2.

**Harness del proyecto (noche).** Se montó la infraestructura de trabajo: guardas automáticas que impiden escribir en los datos crudos, tres subagentes (auditor de rigor, revisor de código, bibliógrafo), cuatro habilidades (cerrar fase, lanzar lotes, ORCA, añadir referencias) y un registro de decisiones en `docs/DECISIONES.md`. ORCA 6.1.1 está en el servidor y funciona en serie; en paralelo todavía falla. Multiwfn también está.

**Ruta de tres vías, propuesta.** Peter pidió explorar tres vías que se validen por separado y se refuercen, con DFT (ORCA) y QTAIM. Dos subagentes revisaron la literatura: 16 referencias nuevas verificadas y 13 PDF más (26 en total). De ahí salen tres hechos que marcan el diseño: existe un descriptor físico de alturas que no depende del simulador; predecir electrostática por red no funciona con una sola punta; y hay datos públicos de una molécula conocida (alcanfor) para validar. La propuesta está en `docs/04_ruta_tres_vias.md`.

**Siguiente:** Peter revisa la ruta y responde a las siete decisiones de su §8.

**Ruta aprobada; primeros pasos (noche).** Peter aprobó ejecutar la ruta. ORCA ya funciona en paralelo: el fallo era una ruta de bibliotecas mal escrita en la configuración de OpenMPI, y se sortea desde `scripts/orca_run.sh`. Lo más eficiente son trabajos de 4 procesos. Se construyeron las pilas ordenadas de M4 (12 alturas), M1 (19) y M5 (20), con su ruido medido (unos 0,09 Hz), y el primer mapa de alturas. Hallazgo: la punta deriva lateralmente entre décimas de ångström y un ångström durante una pila, y ese efecto, no el ruido, es lo que limita el mapa de alturas. Todo se ve en el cuaderno `notebooks/01_pilas_y_mapa_de_alturas.ipynb`. → detalle en `NOTAS_FASE_2.md`

**Siguiente:** modelo de deriva, grafo del núcleo y el resto de la infraestructura (potencial de ORCA en ppafm, Multiwfn, PyTorch).

**Auditorías y correcciones (noche).** Dos subagentes revisaron las notas y el código, y encontraron errores reales que se comprobaron y corrigieron. Los principales: el ruido estaba subestimado (es de 0,20–0,25 Hz, no 0,09); la deriva de M5 es de varios ångström, no de décimas; un dato de deriva era un falso positivo; y lo que se había anotado como fallo del lector de ppafm era una conversión de unidades correcta. Hallazgo nuevo: además de moverse de lado, la punta deriva en altura durante la pila, así que el eje Z está deformado. Con esto, el mapa de alturas no tiene todavía una incertidumbre defendible.

**Otros avances.** La cadena de simulación corre (xTB 0,5 s y ppafm 33 s por candidata); QTAIM funciona con Multiwfn; los umbrales de validación quedaron fijados antes de ver resultados; los datos de alcanfor están abiertos, pero sin metadatos de escala. La extracción automática del grafo del núcleo funciona en una prueba sintética y no en los datos reales.

**Siguiente:** modelo de deriva en tres dimensiones; Peter verifica las estructuras del PSJ en SMILES; decidir cómo aproximar la adsorción.

## 2026-12-16

**Estructuras del artículo, verificadas.** Las estructuras que el PSJ propone para las moléculas 4, 6 y 13 se pasaron a SMILES. Peter vio diferencias en el dibujo; se comprobó extrayendo los enlaces directamente de los gráficos vectoriales del PDF, y el resultado coincide exactamente con la transcripción. Las diferencias eran del redibujado, no de la molécula. Peter las aprobó.

**Primera comparación entre simulación y experimento (molécula 4).** La cadena completa funciona: estructura → geometría → imagen simulada → comparación con la pila medida. El parecido de forma es de 0,83 sobre 1. Pero una molécula distinta, usada como control, obtiene 0,79: la medida de parecido, tal como está, mira sobre todo la silueta y casi no distingue una molécula de otra. Hay que afinarla antes de usarla para decidir nada. A alturas intermedias sí separa las dos, y la simulación reproduce un punto brillante aislado que también se ve en el experimento. → detalle en `NOTAS_FASE_2.md`

**Siguiente:** métrica restringida al interior de la molécula y varias moléculas de control; modelo de deriva; decidir cómo aproximar la adsorción.

**Noche de trabajo en bucle (01:25–06:10).** Se probó la cadena completa sobre la molécula 4 con auditorías en cada paso. Resultado: el método funciona y es reproducible, pero no permite decir qué grupo hay en el sitio estudiado; los tres grupos más pequeños (H, NH2, OH) empatan. En pruebas de simulación contra simulación acierta el grupo en el 82 % de los casos si cambia la punta y en el 49–64 % si cambia la forma de la molécula. Las auditorías destaparon seis errores que se corrigieron, entre ellos que la molécula tiene un carbono quiral que el dibujo del artículo no fija. También se hicieron los cálculos DFT y QTAIM de cuatro variantes con ORCA. → [fase3_molecula4.md](fase3_molecula4.md)

**Siguiente:** Peter envía el mensaje a Percy Zahl y decide qué presentar el jueves.

**Madrugada, segunda parte (06:20–07:35).** Al buscar cómo distinguir el tipo de átomo se leyeron 40 archivos que no se habían usado: son curvas de Δf y corriente frente a la altura, medidas en un punto. Dieron tres cosas: los mapas de corriente están en nA y no en pA; el «cero» de Δf está en +3,4 Hz; y la molécula 4 se desplazó 2,7 Å en tres horas y media. También se hizo la figura del grafo QTAIM sobre la imagen, y se comprobó que la tabla de masas no ayuda a elegir grupo. Se fijó un plan nuevo, que parte de esas curvas, y se dejó calculando su primer paso. → [PLAN_VIGENTE.md](PLAN_VIGENTE.md)

**Siguiente:** evaluar la calibración con las curvas cuando termine el cálculo.


**Mañana (07:45–08:30): las curvas puntuales frente al simulador.** La calibración con las curvas no salió: el simulador se queda corto en la atracción entre la punta y la molécula (la medida es entre 3,5 y 3,9 veces mayor a distancias de 2 a 4 Å), así que no reproduce las curvas y la amplitud sigue sin conocerse. Por eso no se repiten las comparaciones con imágenes. Sí se hizo la comparación de alturas: en siete puntos, la altura a la que la punta nota la molécula sigue la que predicen la densidad electrónica del cálculo DFT y el simulador, en una de las dos orientaciones posibles; pero casi todo el acuerdo lo aporta un único punto alto, así que es un indicio y no una prueba. También está la figura del laplaciano de la densidad en el sitio para cuatro grupos. Las revisiones independientes encontraron un error de programación en la calibración (corregido; no cambia la conclusión) y dos frases que afirmaban demasiado. Peter envió el mensaje a Percy Zahl. → detalle en `NOTAS_FASE_2.md`, secciones P1b a P2c

**Siguiente:** esperar la amplitud; mientras, terminar las auditorías pendientes y el entregable.

**Mañana, segunda parte (09:30–10:05).** Percy Zahl dio la amplitud de oscilación (0,5–0,7 Å) y confirmó que la corriente está en nA. Con esa amplitud no cambia nada de lo que se podía decir del sitio. La prueba nueva sí aporta: con las curvas puntuales, la estructura propuesta por el artículo encaja mejor que las 18 moléculas señuelo, de forma estable cuando se remuestrean las curvas, aunque no se distingue de la misma molécula sin el grupo carboxilo. Se escribieron el resumen de 2 páginas en español y en inglés, el README para GitHub, y se completó el cuaderno. En el canal del reto apareció que hay datos de moléculas conocidas (PTCDA y otras) que nos permitirían validar el simulador; se pidió acceso. → `NOTAS_FASE_2.md`, «P2d» y «Amplitud del instrumento»

**Siguiente:** revisión de P2d y de los resúmenes; diapositivas del video.

**Mañana, tercera parte (10:00–10:20).** Dos revisiones encontraron que ppafm mide la amplitud de pico a pico: la amplitud que dio Percy corresponde a la simulación de 1,25 Å y no a la de 0,5 Å. Con esa corrección, la amplitud que prefieren las curvas medidas coincide con la del instrumento, y la prueba de señuelos con curvas se vuelve más firme: la estructura del artículo queda primera en casi todos los remuestreos. Se corrigieron además frases de los resúmenes que afirmaban demasiado. Los organizadores compartieron datos de moléculas conocidas; con PTCDA se está validando el método. Peter se traslada; queda un bucle de trabajo con una cola escrita en `PLAN_VIGENTE.md`.

**Mediodía (10:40–12:55).** Cola autónoma terminada. Con máscara interior, PTCDA pasa a 1.ª (la ventaja del perileno venía del contorno; prueba posterior, no demostración). A9, pedida por Peter: en H2Pc y TOAT la imagen de Δf no distingue heteroátomos de carbonos, pero sigue a la densidad electrónica DFT a 3 Å (ρ_s = 0,86 por clases de simetría): ve densidad, no elemento. Diapositivas completas; arreglada la fuente, que se comía subíndices y letras griegas. La auditoría de las tareas de la madrugada no encontró cifras mal copiadas, pero sí que NH2 es piramidal (sus H a ~0,3 Å del plano), que la escala en nA se apoya en Percy y no en el cálculo de N13, y que la frase «ninguna curva cae sobre el sitio» no se sostenía; corregida en los resúmenes.

**Siguiente:** datos de Peter (equipo, licencia, GitHub), revisión de diapositivas y video.

**Tarde y noche (16-12, 15:00 – 17-12, 02:30).** B1–B5: la cota de detectabilidad (tras dos revisiones que la corrigieron) dice que NH2–OH no se separa con punta neutra; en TOAT y H2Pc medidas el método pone la verdad 1.ª en 12/12 poses pero no separa O/NH ni N/CH; B2 se retiró por fuga. Diapositivas con apoyo teórico y referencias; resúmenes al día; repositorio público con licencia MIT. Tesis de Lieske revisada: acota nuestra frase sobre el elemento y sugiere la punta 0,25 N/m y la electrostática. C1 (0,25 N/m): mismo empate. C2 (potencial DFT + punta dz², tres versiones por errores de discretización y de borde detectados a tiempo): NH2–OH pasa de 1,0 a 1,45, sin separar; en M4 OH encabeza en las dos caras, dentro de la dispersión frente a H.

**Siguiente:** Peter: equipo y autores, video, Zotero (Lieske). Opcional: actualizar el repositorio público.

**17-12, mañana y mediodía.** Revisión de la tesis de Lieske (2025). C1 (punta 0,25 N/m) y C2 (potencial DFT con punta dz², tres versiones por errores detectados en revisión): sin asignación. D1 (mapa z\*): no distingue. Modelo de densidad completa: la v1 parecía empeorar el encaje, pero la revisión halló fuerzas mal derivadas por ppafm y A sin aplicar; con −∇E y A = 12 mejora TOAT (0,84 frente a 0,74) y separa todas las parejas del sitio en simulación; en la pila real de M4, H y OH siguen empatados. Ampliación a las moléculas 13, 1 y 2: las dos primeras no encajan (ZNCC < 0,3); la 2 sí (0,43) y su OH tentativo empata con H. Mazo nuevo de diapositivas con figuras rehechas, guion y guía para no especialistas; autores y licencia MIT; repositorio público.

**Siguiente:** cerrar la revisión de código, publicar, y que Peter grabe el video.
