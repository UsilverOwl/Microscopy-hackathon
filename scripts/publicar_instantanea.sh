#!/usr/bin/env bash
# Publica en GitHub una instantánea limpia del estado actual (D22): sin historial privado, sin borradores de mensajes,
# sin nombres de colegas ni del servidor, sin rutas de usuario ni correo. NO se ejecuta sin que Peter lo pida.
# Uso: scripts/publicar_instantanea.sh "mensaje del commit"
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PUB="${PUB_DIR:-$HOME/Hackathon/publico_microscopy}"
URL="git@github.com:UsilverOwl/Microscopy-hackathon.git"
[ -d "$PUB/.git" ] || git clone -q "$URL" "$PUB"
git -C "$PUB" pull -q --ff-only
find "$PUB" -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
git -C "$ROOT" archive HEAD | tar -x -C "$PUB"
rm -f "$PUB"/informes/borrador_*.md
python3 - "$PUB" <<'PY'
import pathlib, re, sys
subs = [(r"amdtr32", "servidor-calculo"), (r"Hern[aá]n|hernan|Markus|markus", "otro usuario"), (r"/home/pedro", "~"),
        (r"\b(?!pedroguzmanchem@)[\w.+-]+@gmail\.com", "")]   # D23: el correo de contacto de Peter sí se publica
for p in pathlib.Path(sys.argv[1]).rglob("*"):
    if p.name == "publicar_instantanea.sh" or ".git" in p.parts or not p.is_file() or p.suffix.lower() not in {".md", ".py", ".sh", ".yaml", ".yml", ".txt", ".json", ".csv", ".ipynb", ".toml", ".cfg", ".tex"}:
        continue
    t = p.read_text(errors="ignore"); u = t
    for a, b in subs:
        u = re.sub(a, b, u)
    if u != t:
        p.write_text(u)
PY
PRIV=$(grep -r -a -l -i -E "amdtr32|hern[aá]n|markus|/home/pedro" "$PUB" --exclude-dir=.git --exclude=publicar_instantanea.sh || true)
CORREOS=$(grep -r -a -o -h -E "[A-Za-z0-9._%+-]+@gmail\.com" "$PUB" --exclude-dir=.git --exclude=publicar_instantanea.sh | sort -u | grep -v -x "pedroguzmanchem@gmail.com" || true)
if [ -n "$PRIV$CORREOS" ]; then echo "quedan datos privados; no publico: $PRIV $CORREOS"; exit 1; fi
git -C "$PUB" add -A
git -C "$PUB" -c user.name="Pedro Guzmán" -c user.email="UsilverOwl@users.noreply.github.com" commit -q -m "${1:-Actualización}" || { echo "sin cambios"; exit 0; }
git -C "$PUB" push -q origin main && echo publicado
