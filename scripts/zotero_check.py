"""Revisa que la colección de Zotero del reto esté completa (fichas + PDF) en esta máquina.

Lee una COPIA de ~/Zotero/zotero.sqlite (no toca la base original ni necesita la API local).
Uso: python3 scripts/zotero_check.py [nombre_coleccion]   (por defecto "Hackathon")
"""
import pathlib, shutil, sqlite3, sys, tempfile

COLL = sys.argv[1] if len(sys.argv) > 1 else "Hackathon"
ZDIR = pathlib.Path.home() / "Zotero"
ESPERADOS = {  # DOI (minúsculas) -> ¿se subió con PDF?
    "10.5283/epub.77605": 1,  # tesis de Lieske 2025 (DataCite)
    "10.3847/psj/ae9a8d": 1, "10.1111/maps.13784": 0, "10.1021/acs.energyfuels.9b00165": 1, "10.1021/jacs.5b04056": 0,
    "10.1016/j.cpc.2024.109341": 1, "10.1103/physrevb.90.085421": 1, "10.1126/science.1176210": 0, "10.1126/science.1225621": 0,
    "10.1038/ncomms11560": 1, "10.1021/acsnano.7b08997": 0, "10.1063/1.1667267": 0, "10.1126/sciadv.aay6913": 1,
    "10.1021/acsnano.1c06840": 1, "10.1557/s43577-022-00324-3": 0, "10.1021/acsnano.3c12654": 1, "10.1021/acs.jcim.1c01323": 1,
    "10.1038/s41524-023-01179-1": 1, "10.48550/arxiv.2509.02240": 1, "10.1002/adfm.202010853": 1, "10.48550/arxiv.1706.04599": 1,
}
tmp = pathlib.Path(tempfile.mkdtemp()) / "z.sqlite"
shutil.copy2(ZDIR / "zotero.sqlite", tmp)
db = sqlite3.connect(tmp)
def field(item, name):
    r = db.execute("""select v.value from itemData d join itemDataValues v using(valueID) join fields f using(fieldID)
                      where d.itemID=? and f.fieldName=?""", (item, name)).fetchone()
    return r[0] if r else ""
items = [r[0] for r in db.execute("""select ci.itemID from collectionItems ci join collections c using(collectionID)
                                     where c.collectionName=? and ci.itemID not in (select itemID from deletedItems)""", (COLL,))]
encontrados = {}
for it in items:
    doi = field(it, "DOI").lower()
    pdf = False
    for key, path in db.execute("""select i.key, a.path from itemAttachments a join items i on i.itemID=a.itemID
                                   where a.parentItemID=? and a.contentType='application/pdf'""", (it,)):
        if path and path.startswith("storage:") and (ZDIR / "storage" / key / path[8:]).exists():
            pdf = True
    encontrados[doi] = (pdf, field(it, "title")[:70])
print(f"Colección '{COLL}': {len(items)} fichas")
faltan = [d for d in ESPERADOS if d not in encontrados]
sin_pdf = [d for d, conpdf in ESPERADOS.items() if conpdf and d in encontrados and not encontrados[d][0]]
extra = [d for d in encontrados if d not in ESPERADOS]
print(f"  esperadas 20 | presentes {20 - len(faltan)} | faltan {len(faltan)} | PDF esperados {sum(ESPERADOS.values())} | PDF ausentes en disco {len(sin_pdf)} | nuevas {len(extra)}")
for d in faltan: print("  FALTA ficha:", d)
for d in sin_pdf: print("  SIN PDF local:", d, "|", encontrados[d][1])
for d in extra: print("  nueva:", d or "(sin DOI)", "|", encontrados[d][1])
