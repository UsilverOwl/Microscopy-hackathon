#!/usr/bin/env python3
"""Muestra imágenes PNG dentro del terminal kitty, también a través de SSH (protocolo gráfico de kitty).

Uso:  python3 scripts/ver.py imagen.png [otra.png ...]
      python3 scripts/ver.py -c 120 imagen.png      # ancho en columnas (por defecto, el del terminal)

Ejecútalo en una pestaña normal de kitty conectada por ssh, NO dentro de Claude Code ni de tmux/screen
(esos programas filtran las secuencias de control y no se vería nada).
Solo PNG. No necesita nada instalado: usa únicamente la biblioteca estándar.
"""
import base64
import shutil
import sys


def show(path: str, cols: int) -> None:
    data = base64.standard_b64encode(open(path, "rb").read())
    first = True
    while data:
        chunk, data = data[:4096], data[4096:]
        more = 1 if data else 0
        head = f"a=T,f=100,c={cols},m={more}" if first else f"m={more}"
        sys.stdout.buffer.write(b"\033_G" + head.encode() + b";" + chunk + b"\033\\")
        first = False
    sys.stdout.buffer.write(b"\n")
    sys.stdout.flush()


def main() -> None:
    args = sys.argv[1:]
    cols = max(20, shutil.get_terminal_size((100, 30)).columns - 2)
    if args[:1] == ["-c"]:
        cols, args = int(args[1]), args[2:]
    if not args:
        sys.exit(__doc__)
    for p in args:
        if not p.lower().endswith(".png"):
            print(f"{p}: solo PNG", file=sys.stderr)
            continue
        print(p, flush=True)
        show(p, cols)


if __name__ == "__main__":
    main()
