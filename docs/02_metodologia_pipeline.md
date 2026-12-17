# Metodología y pipeline

## 1. Planteamiento del problema
Para cada molécula del dataset queremos la distribución posterior sobre estructuras químicas

  P(S | D, C) ∝ P(D | S, θ) · P(S | C)

- **S**: estructura (grafo molecular con elementos + geometría de adsorción).
- **D**: datos: imágenes Δf (idealmente a varias alturas z) y mapas de corriente I.
- **C**: contexto: fórmula(s) candidata(s) de FT-ICR MS, elementos posibles, tipo de extracto, reglas de valencia.
- **θ**: parámetros molestos del experimento y la simulación (altura punta-muestra, rigidez lateral de la punta CO, carga/dipolo de la punta, rotación y desplazamiento de la imagen, escala de contraste).

Separamos el problema en dos niveles, porque así lo hace la física de la imagen:
1. **Núcleo** (aromático, plano, con buen contraste): se resuelve casi siempre bien por geometría.
2. **Grupos laterales R** (a menudo fuera del plano, contraste ambiguo): el reto se centra aquí. La respuesta es una **distribución por sitio** P(R_k | D), p. ej. {–H, –CH3, –OH, –NH2, –CHO, –COOH, –C2H5, …}.

## 2. Pipeline propuesto (enfoque principal: "análisis por síntesis" bayesiano)

```
 data/raw ──► [1] Lectura + metadatos ──► [2] Preprocesado ──► [3] Extracción del núcleo
                                                                   │  (grafo de anillos/enlaces)
 Fórmulas MS + elementos ──► [4] Generación de hipótesis ◄─────────┘
                              (núcleo × sustituyentes × sitios, filtrado por química)
                                     │
                                     ▼
                     [5] Geometría (RDKit → xTB; altura de adsorción)
                                     │
                                     ▼
                     [6] Simulación ppafm (Δf(z), opcional I/STM)
                                     │
                                     ▼
       [7] Comparación con el dato + optimización/marginalización de θ
                                     │
                                     ▼
       [8] Posterior por estructura y por sitio + calibración sintética
                                     │
                                     ▼
       [9] Informe: candidatos, probabilidades, alternativas, figuras
```

### [1] Lectura
- Identificar el formato real (Nanonis `.sxm`/`.3ds`, Createc `.dat`, GXSM `.nc`, Gwyddion `.gwy`, PNG/TIF exportados…). Extraer: canal (Δf, I, z, amplitud), tamaño de píxel, ventana de barrido, altura/offset z, sesgo V, amplitud de oscilación, f0, temperatura, dirección de barrido.
- Tabla de inventario `results/tables/inventario.csv`. **Si las imágenes vienen solo como figuras sin metadatos**, documentarlo: limita lo que se puede comparar cuantitativamente.

### [2] Preprocesado
- Corrección de fondo (plano o polinomio de bajo orden, con la molécula enmascarada), corrección de deriva/creep si hay imágenes ida y vuelta, alineamiento entre canales y entre alturas.
- Normalización solo para visualización; para la comparación usar Δf en Hz y dejar que la escala sea un parámetro θ.
- Estimación del **ruido** (desviación estándar sobre el sustrato y en imágenes repetidas): alimenta la verosimilitud.
- Si hay Δf(z) en punto o en malla: conversión a fuerza (Sader-Jarvis) como canal adicional.

### [3] Extracción del núcleo
- Filtros que realzan enlaces (Laplaciano de Gauss, máximos de curvatura), esqueletización → grafo de vértices y aristas; detección de anillos (hexágonos/pentágonos).
- Longitudes y ángulos aparentes (con la advertencia de que la flexión de la punta CO los distorsiona; Hapala 2014).
- Regiones "brillantes" o difusas en la periferia: **sitios candidatos para R**. Registrar su posición, intensidad máxima y su dependencia con z (los grupos que sobresalen del plano aparecen brillantes antes, a mayor altura, y se ven borrosos).
- Validar contra las estructuras ya publicadas en el artículo PSJ para las moléculas con asignación conocida.

### [4] Generación de hipótesis
- Núcleo(s) compatibles con [3] (puede haber más de uno si hay ambigüedad en anillos de 5/6 o heteroátomos en el anillo).
- Para cada sitio periférico, biblioteca de sustituyentes definida en `configs/sustituyentes.yaml`.
- **Filtros duros** (RDKit): valencia, carga neutra, fórmula total compatible con alguna fórmula de MS dentro de su error de masa, número de insaturaciones (DBE).
- **Prior P(S|C)**: uniforme dentro de lo permitido como base; variantes informadas (abundancias de la MS, química plausible del extracto). Reportar la sensibilidad del resultado al prior.
- Explosión combinatoria: si hay m sitios y k sustituyentes, kᵐ candidatos. Mitigación: (a) puntuar cada sitio de forma local primero (recorte de la imagen alrededor del sitio) y combinar después; (b) búsqueda en haz o Monte Carlo sobre las combinaciones más probables.

### [5] Geometría
- Conformero inicial con RDKit (ETKDG) → relajación GFN2-xTB en fase gas.
- Adsorción: aproximación inicial de molécula plana a ~3 Å sobre el plano de Cu y grupos laterales con su conformación relajada (rotámeros de –CH3/–OH/–NH2 como alternativas). Si hay tiempo y recursos, relajar sobre losa de Cu(111) con un método más caro para unas pocas finalistas. Documentar la aproximación como fuente de error.

### [6] Simulación (ppafm)
- Punta CO, barridos en z que cubran el rango experimental. Dos niveles: (i) solo Lennard-Jones (rápido, para cribar); (ii) LJ + electrostática (potencial de Hartree de un cálculo de estructura electrónica o cargas puntuales) para las finalistas: la electrostática es lo que más separa –OH/–NH2 de –CH3 (Hapala 2016; Oinonen 2022).
- Parámetros de punta (rigidez lateral, carga Q, radio) como parte de θ, con rangos de la literatura.
- Corriente túnel: si los mapas I tienen contraste útil, simulación STM aproximada (ppafm tiene utilidades, o aproximación de LDOS cerca del nivel de Fermi). Si no es fiable, usar I solo como evidencia cualitativa y decirlo.

### [7] Comparación
- Registro (traslación, rotación, escala) entre imagen experimental y simulada.
- Métricas: correlación cruzada normalizada (ZNCC), SSIM, y error cuadrático en Hz con escala/offset libre. Comparar **toda la pila en z**, no una sola imagen: la dependencia con la altura es la huella de los grupos fuera del plano.
- Verosimilitud gaussiana con σ estimado del ruido y un término de error de modelo (inflado) estimado en la fase 3 sobre moléculas conocidas: log L(S, θ) = −½ Σ (r/σ_eff)².
- θ: optimizar (perfil) o marginalizar con una rejilla/muestreo; **misma política para todos los candidatos**.

### [8] Posterior y confianza
- P(S|D) por normalización sobre los candidatos; P(R_k | D) por marginalización sobre los demás sitios.
- **Calibración**: pruebas sintéticas con respuesta conocida (simular moléculas conocidas con θ desconocidos, ruido y deriva realistas; aplicar el pipeline ciego). Reportar exactitud top-1/top-3, diagrama de fiabilidad, Brier/log-loss. Si está mal calibrado, ajustar σ_eff (temperatura) en el conjunto sintético de calibración y evaluar en otro distinto.
- Incertidumbre adicional: bootstrap sobre píxeles/bloques e imágenes repetidas; sensibilidad al prior y a la aproximación de adsorción.
- Salida por molécula: top-N estructuras con probabilidad, por sitio la distribución sobre R, y "qué medida extra las distinguiría" (p. ej. imagen a menor altura, punta con otra carga, KPFM).

## 3. Enfoques alternativos y complementarios

| Enfoque | Idea | Ventajas | Riesgos | Papel en el proyecto |
|---|---|---|---|---|
| **A. Análisis por síntesis bayesiano (principal)** | Generar candidatos, simular con ppafm, comparar | Físicamente interpretable; da probabilidades; usa la validación que pide el reto | Coste de simulación; brecha sim-exp; espacio de candidatos debe contener la verdad | Núcleo del entregable |
| **B. ML imagen→descriptor/grafo** (Alldritt 2020; Oinonen 2022) | Red entrenada con simulaciones ppafm | Rápido; propone hipótesis sin enumerar | Brecha de dominio; el artículo PSJ dice que aún no es fiable en estas muestras | Generador de hipótesis independiente y control cruzado (fase 6) |
| **C. Reglas expertas de contraste** | Heurísticas: brillo y difuminado vs z, forma de la protuberancia, contraste en I | Barato; explicable; útil con datos sin metadatos | Subjetivo; difícil de calibrar | Prior/filtro rápido y explicación de resultados |
| **D. Restricciones químicas/MS** | Enumerar solo fórmulas compatibles con FT-ICR MS | Reduce mucho el espacio | Asignación molécula-fórmula incierta | Prior P(S\|C) |

Decisión: A como columna vertebral, C y D como prior/filtros, B como contraste opcional. Si B y A coinciden, aumenta la confianza; si discrepan, es un hallazgo que se reporta.

## 4. Foco: grupos laterales fuera del plano
- Señal principal: **dependencia con z**. Un –CH3 sobresale (H fuera del plano), aparece brillante y difuso a alturas donde el núcleo aún tiene poco contraste. –OH y –NH2 son más planos pero alteran la electrostática; su contraste cambia con la carga de la punta.
- Comparación local por sitio: recorte alrededor del sitio en todas las alturas, simulación de cada sustituyente en ese sitio (resto de la molécula fijo).
- Rotámeros y conformaciones: marginalizar sobre ellos (son parte de S, no de θ, pero se suman).
- Canal I: puede separar heteroátomos (N, O) por estados electrónicos (Zahl & Zhang 2019).
- Resultado esperado realista: separar bien {–H} de {grupo voluminoso}; separación parcial entre {–CH3} y {–OH, –NH2}; probablemente baja entre –OH y –NH2 sin electrostática. Reportar la matriz de confusión sintética para que este límite quede cuantificado.

## 5. Riesgos y mitigación

| Riesgo | Mitigación |
|---|---|
| El dataset no tiene metadatos (solo figuras) | Comparación por forma con escala libre; reportar la pérdida de poder; pedir datos crudos a los organizadores |
| Solo una altura z por molécula | Usar I y reglas C; aumentar incertidumbre; decirlo |
| ppafm no reproduce bien moléculas conocidas | Fase 3 lo detecta; ajustar parámetros de punta en conocidas y fijarlos; inflar σ_eff |
| Explosión combinatoria | Puntuación local por sitio + búsqueda en haz |
| Adsorción no plana / interacción con Cu | Variantes de geometría como hipótesis; relajación más cara solo para finalistas |
| Inclinación/asimetría de la punta | Parámetro θ (offset lateral de la punta) |
| Sobreconfianza | Calibración sintética obligatoria antes de reportar probabilidades |
| Tiempo/coste (hackathon) | Priorizar 2 o 3 moléculas con grupos R pendientes; LJ-only para cribar |

## 6. Métricas de éxito
- Fase 3: en moléculas conocidas, la estructura correcta queda top-1 frente a variantes con R cambiados en ≥ X % de casos (fijar X tras ver datos).
- Fase 5 sintética: exactitud por sitio y calibración (ECE < 0,1 como objetivo orientativo).
- Moléculas problema: posterior por sitio con intervalos, alternativas y medidas propuestas.
