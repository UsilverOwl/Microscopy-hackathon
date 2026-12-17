#!/usr/bin/env bash
# Construye los resúmenes de 2 páginas (ES y EN) a PDF. Uso: scripts/construir_resumenes.sh
# Formato: carta, 10 pt, DejaVu Serif, márgenes de 2 cm (el de la primera versión, reconstruido el 16-12).
set -euo pipefail
cd "$(dirname "$0")/../informes"
P="$HOME/miniconda3/envs/docs/bin/pandoc"
for f in resumen_2paginas summary_2pages_en; do
  lang=es; [ "$f" = summary_2pages_en ] && lang=en
  "$P" "$f.md" -o "$f.pdf" --pdf-engine=/usr/bin/xelatex -V geometry:margin=1.8cm -V fontsize=10pt -V papersize=letter \
       -V mainfont="DejaVu Serif" -V lang=$lang
  echo "$f.pdf: $(pdfinfo "$f.pdf" | awk '/Pages/{print $2}') páginas"
done
