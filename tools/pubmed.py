"""PubMed-Recherche über NCBI E-Utilities mit Erfassung von Studientyp, Abstract, COI und Förderung.

  python pubmed.py count  <suchanfragen.json>
  python pubmed.py fetch  <suchanfragen.json> <out.jsonl>

suchanfragen.json: {"date_from": "2023/12/01", "date_to": "2026/10/26", "queries": {"Q1": "...", ...}}
"""
import json
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"


def get(endpoint, **params):
    params.setdefault("tool", "vitamind-ll")
    url = BASE + endpoint + "?" + urllib.parse.urlencode(params)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return r.read()
        except Exception:
            time.sleep(2 + attempt * 3)
    raise RuntimeError(url)


def esearch(term, d0, d1, retmax=0):
    r = json.loads(get("esearch.fcgi", db="pubmed", term=term, mindate=d0, maxdate=d1, datetype="pdat",
                       retmode="json", retmax=retmax))["esearchresult"]
    return int(r["count"]), r.get("idlist", [])


def text(el):
    return "".join(el.itertext()).strip() if el is not None else ""


def parse(article):
    mc = article.find("MedlineCitation")
    art = mc.find("Article")
    ids = {i.get("IdType"): i.text for i in article.findall("PubmedData/ArticleIdList/ArticleId")}
    abstract = "\n".join(
        (f"{a.get('Label')}: " if a.get("Label") else "") + text(a) for a in art.findall("Abstract/AbstractText"))
    year = text(art.find("Journal/JournalIssue/PubDate/Year")) or text(art.find("Journal/JournalIssue/PubDate/MedlineDate"))[:4]
    authors = []
    for a in art.findall("AuthorList/Author"):
        n = (text(a.find("LastName")) + " " + text(a.find("Initials"))).strip() or text(a.find("CollectiveName"))
        if n:
            authors.append(n)
    return {
        "pmid": text(mc.find("PMID")),
        "doi": ids.get("doi", ""),
        "pmcid": ids.get("pmc", ""),
        "year": year,
        "journal": text(art.find("Journal/ISOAbbreviation")) or text(art.find("Journal/Title")),
        "title": text(art.find("ArticleTitle")),
        "authors": authors[:6] + (["et al."] if len(authors) > 6 else []),
        "pubtypes": [text(p) for p in art.findall("PublicationTypeList/PublicationType")],
        "mesh": [text(m.find("DescriptorName")) for m in mc.findall("MeshHeadingList/MeshHeading")],
        "abstract": abstract,
        "coi": text(mc.find("CoiStatement")),
        "grants": sorted({text(g.find("Agency")) for g in art.findall("GrantList/Grant") if g.find("Agency") is not None}),
    }


def efetch(pmids):
    out = []
    for i in range(0, len(pmids), 200):
        xml = get("efetch.fcgi", db="pubmed", id=",".join(pmids[i:i + 200]), retmode="xml")
        out += [parse(a) for a in ET.fromstring(xml).findall("PubmedArticle")]
        time.sleep(0.4)
    return out


if __name__ == "__main__":
    mode, cfg = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
    d0, d1 = cfg["date_from"], cfg["date_to"]
    if mode == "count":
        for k, q in cfg["queries"].items():
            print(k, esearch(q, d0, d1)[0])
            time.sleep(0.4)
    else:
        hits = {}
        for k, q in cfg["queries"].items():
            n, ids = esearch(q, d0, d1, retmax=5000)
            for p in ids:
                hits.setdefault(p, []).append(k)
            print(k, n, file=sys.stderr)
            time.sleep(0.4)
        recs = efetch(list(hits))
        with open(sys.argv[3], "w", encoding="utf-8") as f:
            for r in recs:
                r["queries"] = hits[r["pmid"]]
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(f"unique={len(recs)}", file=sys.stderr)
