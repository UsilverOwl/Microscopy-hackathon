---
name: anadir-referencia
description: Flujo para añadir una referencia nueva al proyecto - verificación, PDF, docs/01_bibliografia.md y Zotero (colección Hackathon). Úsala cada vez que se vaya a citar algo que no esté ya en la bibliografía.
---
# Añadir una referencia

1. **Verifica** el DOI en Crossref (`https://api.crossref.org/works/<doi>`) o el identificador en arXiv: título, autores, año, revista, volumen y páginas. Si no se puede, la referencia entra marcada `[SIN VERIFICAR]` y no se usa para apoyar una conclusión.
2. **PDF**, solo si hay versión de acceso abierto legítima: a `reference/papers/apellidoAÑO_revista.pdf`. Comprueba `%PDF` y el título de la primera página. Anota si es preprint y no la versión publicada.
3. **`docs/01_bibliografia.md`:** añade la fila en su sección, con prioridad, marca [V] y una frase de por qué importa.
4. **Zotero:** añade la entrada a `REFS` en `scripts/zotero_push.py` y ejecútalo con una sola clave para no duplicar: `python3 -I scripts/zotero_push.py reference/papers C128 <clave>`. Nunca escribas en `zotero.sqlite`.
5. Añade el DOI a `ESPERADOS` en `scripts/zotero_check.py` y ejecuta `python3 -I scripts/zotero_check.py`.
6. Commit.
