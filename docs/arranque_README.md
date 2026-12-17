# Reto 1.4: determinación de estructura molecular por HR-NC-AFM

Paquete de arranque para ejecutar la investigación con **Claude Code** en tu computadora, usando tus créditos de API (Claude Console) y el modelo **Fable 5.2**.

> Este paquete NO contiene código del pipeline. Contiene el contexto, la metodología, el plan por fases y los prompts para que Claude Code lo construya contigo, una fase a la vez, con revisión tuya entre fases.

## Contenido

| Archivo | Para qué sirve |
|---|---|
| `CLAUDE.md` | Contexto y reglas que Claude Code lee automáticamente al abrir esta carpeta (rigor científico, estilo de trabajo, qué no hacer). |
| `docs/00_reto.md` | Enunciado del reto transcrito (imagen original en `reference/`). |
| `docs/01_bibliografia.md` | Revisión bibliográfica priorizada, con DOI y por qué leer cada artículo. |
| `docs/02_metodologia_pipeline.md` | Metodología, pipeline propuesto, enfoques alternativos, riesgos, cuantificación de incertidumbre, foco en grupos fuera del plano. |
| `docs/03_plan_fases.md` | Plan de tareas por fases con entregables y criterios de aceptación. |
| `prompts/` | Un prompt por fase, listo para copiar y pegar en Claude Code. |
| `data/` | Aquí va el dataset (vacío al principio). |
| `reference/` | Imagen del enunciado. |

## Paso a paso

### 1. Requisitos
- Python 3.10 o superior (recomendado: `conda` o `uv` para el entorno).
- Node.js 18+ solo si instalas Claude Code con npm (el instalador nativo no lo necesita).
- Unos 10 GB libres (dataset + simulaciones). GPU opcional (solo para la fase de ML).

### 2. Instalar o actualizar Claude Code
```bash
# Instalador nativo (macOS / Linux / WSL)
curl -fsSL https://claude.ai/install.sh | bash
# o con npm
npm install -g @anthropic-ai/claude-code

claude --version     # Fable necesita una versión reciente; si es vieja: claude update
```

### 3. Iniciar sesión con tu cuenta de Console (para usar los créditos)
```bash
cd reto-1-4-afm        # esta carpeta descomprimida
claude
```
Dentro de Claude Code:
1. `/login` y elige **cuenta de Anthropic Console** (no la suscripción de claude.ai). Así se cobra a tus créditos de API.
   - Alternativa: crea una API key en platform.claude.com y antes de abrir `claude` haz `export ANTHROPIC_API_KEY=...` (en Windows PowerShell: `$env:ANTHROPIC_API_KEY="..."`). **Nunca pongas la clave dentro de esta carpeta ni en un archivo que vayas a compartir.**
2. `/model fable` para usar Fable 5.2 (o `/model` para ver la lista).
3. `/status` para confirmar cuenta y modelo.

### 4. Controlar el gasto
- Fable 5.2 cuesta unos $8 por millón de tokens de entrada y $40 por millón de salida. Una fase larga puede costar varios dólares.
- Pon un **límite de gasto del workspace** en platform.claude.com (Settings → Limits) como red de seguridad.
- Revisa el gasto con `/cost` o `/usage` dentro de Claude Code y en platform.claude.com/cost.
- En modo no interactivo puedes limitar cada corrida: `claude -p "..." --max-budget-usd 5` (comprueba el nombre del flag con `claude --help`, cambia entre versiones).
- Para tareas mecánicas (instalar paquetes, renombrar archivos) puedes cambiar a un modelo más barato con `/model sonnet` y volver a `/model fable` para el razonamiento científico.
- Usa `/clear` entre fases: el plan vive en los archivos `docs/` y `NOTAS_FASE_*.md`, no en el historial del chat.

### 5. Conseguir el dataset
El dataset está en un enlace compartido de Nextcloud del BNL:
`https://bnlbox.sdcc.bnl.gov/index.php/s/KYHRaHm9jJLqWpr`

La fase 1 le pide a Claude Code que intente descargarlo (en Nextcloud suele funcionar añadir `/download` al enlace). Si falla (contraseña, límite, captcha), descárgalo tú desde el navegador y descomprímelo en `data/raw/`. **No modifiques nunca `data/raw/`.**

### 6. Ejecutar por fases
Abre `prompts/` y pega **un prompt a la vez**, en orden:

1. `fase0_setup.md`: entorno, verificación de referencias.
2. `fase1_reconocimiento_dataset.md`: descarga e inventario del dataset (solo lectura).
3. `fase2_preprocesado.md`
4. `fase3_validacion_simulador.md`
5. `fase4_hipotesis.md`
6. `fase5_puntuacion_confianza.md`
7. `fase6_ml_opcional.md` (opcional)
8. `fase7_informe.md`

Al final de cada fase Claude Code se detiene y deja un resumen en `NOTAS_FASE_N.md`. Léelo, corrige lo que haga falta y solo entonces pega el siguiente prompt. Antes de empezar una fase que cueste mucho, puedes pedirle primero el plan con el modo de planificación (Shift+Tab hasta "plan mode").

### 7. Consejos
- Si algo de la metodología no te convence, edita `docs/02_metodologia_pipeline.md` antes de la fase correspondiente: Claude Code lo sigue.
- Pide siempre que te muestre figuras (las guarda en `results/figures/`).
- Usa git (`git init` en la fase 0) para poder volver atrás.
