"""Sube referencias (metadatos de Crossref/arXiv) y PDF locales a Zotero por el conector local.
Uso: python zotero_push.py <papers_dir> <collection_id> [solo_clave]"""
import json, re, sys, time, urllib.request, uuid, pathlib
PAP = pathlib.Path(sys.argv[1]); COLL = sys.argv[2]; ONLY = sys.argv[3] if len(sys.argv) > 3 else None
Z = "http://127.0.0.1:23119/connector/"
REFS = [  # (clave, doi o arXiv, pdf local o None)
 ("psj2026", "10.3847/PSJ/ae9a8d", "psj2026_fryejones.pdf"),
 ("kaiser2022", "10.1111/maps.13784", None),
 ("zahl2019", "10.1021/acs.energyfuels.9b00165", "zahl2019_energyfuels.pdf"),
 ("schuler2015", "10.1021/jacs.5b04056", None),
 ("ppafm2024", "10.1016/j.cpc.2024.109341", "ppafm2024_cpc.pdf"),
 ("hapala2014", "10.1103/PhysRevB.90.085421", "hapala2014_prb_arxiv.pdf"),
 ("gross2009", "10.1126/science.1176210", None),
 ("gross2012", "10.1126/science.1225621", None),
 ("hapala2016", "10.1038/ncomms11560", "hapala2016_natcommun.pdf"),
 ("schulz2018", "10.1021/acsnano.7b08997", None),
 ("sader2004", "10.1063/1.1667267", None),
 ("alldritt2020", "10.1126/sciadv.aay6913", "alldritt2020_sciadv.pdf"),
 ("oinonen2022a", "10.1021/acsnano.1c06840", "oinonen2022_acsnano.pdf"),
 ("oinonen2022b", "10.1557/s43577-022-00324-3", None),
 ("kurki2024", "10.1021/acsnano.3c12654", "asdstm2024_acsnano.pdf"),
 ("quamafm2022", "10.1021/acs.jcim.1c01323", "quamafm2022_jcim.pdf"),
 ("cgan2023", "10.1038/s41524-023-01179-1", "cgan2023_npj.pdf"),
 ("arxiv2509", "arXiv:2509.02240", "styletransfer_arxiv2509.02240.pdf"),
 ("jarvi2021", "10.1002/adfm.202010853", "jarvi2021_adfm.pdf"),
 ("guo2017", "arXiv:1706.04599", "guo2017_calibration_arxiv.pdf"),
 ("lieske2025", "datacite:10.5283/epub.77605", "lieske2025_tesis_regensburg.pdf"),
]
TYPES = {"journal-article": "journalArticle", "proceedings-article": "conferencePaper", "posted-content": "preprint"}
def crossref(doi):
    m = json.load(urllib.request.urlopen(f"https://api.crossref.org/works/{doi}"))["message"]
    d = m.get("published-print", m.get("issued"))["date-parts"][0]
    return {"itemType": TYPES.get(m["type"], "journalArticle"), "title": re.sub(r"\s+", " ", m["title"][0]),
            "creators": [{"firstName": a.get("given", ""), "lastName": a.get("family", a.get("name", "")), "creatorType": "author"} for a in m.get("author", [])],
            "date": "-".join(str(x) for x in d), "publicationTitle": (m.get("container-title") or [""])[0],
            "volume": m.get("volume", ""), "issue": m.get("issue", ""), "pages": m.get("page", m.get("article-number", "")),
            "DOI": m["DOI"], "url": f"https://doi.org/{m['DOI']}", "ISSN": (m.get("ISSN") or [""])[0]}
def arxiv(aid):
    x = urllib.request.urlopen(f"https://export.arxiv.org/api/query?id_list={aid}").read().decode()
    e = x.split("<entry>")[1]
    title = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1)).strip()
    names = re.findall(r"<name>(.*?)</name>", e)
    return {"itemType": "preprint", "title": title, "repository": "arXiv", "archiveID": f"arXiv:{aid}",
            "creators": [{"firstName": " ".join(n.split()[:-1]), "lastName": n.split()[-1], "creatorType": "author"} for n in names],
            "date": re.search(r"<published>(\d{4}-\d\d-\d\d)", e).group(1), "url": f"https://arxiv.org/abs/{aid}",
            "DOI": f"10.48550/arXiv.{aid}"}
def datacite(doi):
    """DOI registrados en DataCite (tesis y repositorios institucionales), que Crossref no conoce."""
    a = json.load(urllib.request.urlopen(f"https://api.datacite.org/dois/{doi}"))["data"]["attributes"]
    names = [c["name"] for c in a["creators"]]
    return {"itemType": "thesis", "title": a["titles"][0]["title"], "thesisType": "Dissertation (Dr. rer. nat.)",
            "university": a.get("publisher", ""), "date": str(a["publicationYear"]),
            "creators": [{"lastName": n.split(",")[0].strip(), "firstName": n.split(",")[1].strip() if "," in n else "", "creatorType": "author"} for n in names],
            "DOI": doi, "url": f"https://doi.org/{doi}"}


def post(ep, body, headers=None, raw=False):
    h = {"Content-Type": "application/json", "X-Zotero-Connector-API-Version": "3"}; h.update(headers or {})
    r = urllib.request.urlopen(urllib.request.Request(Z + ep, data=body if raw else json.dumps(body).encode(), headers=h, method="POST"), timeout=120)
    return r.status, r.read()
for key, ident, pdf in REFS:
    if ONLY and key != ONLY: continue
    it = arxiv(ident.split(":")[1]) if ident.startswith("arXiv:") else datacite(ident.split(":", 1)[1]) if ident.startswith("datacite:") else crossref(ident)
    it["id"] = uuid.uuid4().hex[:8]; it["tags"] = [{"tag": "reto-1.4-AFM"}]
    it["extra"] = "Importado por el proyecto reto-1-4-afm (hackathon)."
    sid = uuid.uuid4().hex
    st, _ = post("saveItems", {"sessionID": sid, "uri": it["url"], "items": [it]})
    post("updateSession", {"sessionID": sid, "target": COLL, "tags": "reto-1.4-AFM"})
    att = "sin PDF"
    if pdf and (PAP / pdf).exists():
        meta = {"id": uuid.uuid4().hex[:8], "parentItemID": it["id"], "title": "PDF de acceso abierto", "url": it["url"], "contentType": "application/pdf", "sessionID": sid}
        s2, b = post("saveAttachment", (PAP / pdf).read_bytes(), {"Content-Type": "application/pdf", "X-Metadata": json.dumps(meta)}, raw=True)
        att = f"PDF {s2}"
    print(key, st, att, "|", it["title"][:70], flush=True); time.sleep(0.5)
