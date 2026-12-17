#!/usr/bin/env python3
"""Hook PreToolUse(Bash) del proyecto. Lee el JSON del hook por stdin.

- Deniega `pkill -f` (casa contra su propio envoltorio y puede matar procesos ajenos en un servidor compartido).
- Pide confirmación si la orden parece ESCRIBIR en data/raw (los datos crudos son de solo lectura).
Sin coincidencias no imprime nada (deja pasar).
"""
import json
import re
import sys

cmd = json.load(sys.stdin).get("tool_input", {}).get("command", "")


def out(decision, reason):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": decision,
                                             "permissionDecisionReason": reason}}))
    sys.exit(0)


if re.search(r"\bpkill\b[^|;&]*\s-[a-zA-Z]*f", cmd):
    out("deny", "pkill -f está prohibido en este proyecto: mata por PID los procesos que tú lanzaste.")

RAW = r"[^\s;|&]*data/raw[^\s;|&]*"
WRITE = [rf">>?\s*{RAW}", rf"\b(rm|rmdir|truncate|touch|chmod|chown|shred)\b[^;|&]*{RAW}",
         rf"\b(mv|cp|rsync|ln|install)\b[^;|&]*\s{RAW}\s*($|[;|&])",  # data/raw como destino (último argumento)
         rf"\bmv\b[^;|&]*{RAW}", rf"\bsed\b[^;|&]*\s-i[^;|&]*{RAW}", rf"\btee\b[^;|&]*{RAW}"]
if any(re.search(p, cmd) for p in WRITE):
    out("ask", "La orden parece escribir en data/raw, que es de solo lectura (regla 3 de CLAUDE.md).")
