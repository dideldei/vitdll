"""Erzeugt eine statische Webseite (site/) aus den Markdown-Dokumenten des Leitlinienprojekts.

python build_site.py <projektordner> [--public]
--public: nur die zur Veröffentlichung bestimmten Seiten nach site_public/, ohne interne Quellpfade

Aufbau: Startseite (index.html) mit den vier Kerndokumenten, Übersicht „Methodik und Evidenz“
(methodik.html) und je eine Seite pro Dokument. Die PDFs aus 09-veroeffentlichung/pdf/ werden nach
<site>/pdf/ kopiert; sie werden aus site_public/ gedruckt (README), danach den Build erneut ausführen.
Gestaltung: Regelwerk-Satz (Surface-Brief .impeccable/surfaces/tools-build-site-py.md, DESIGN.md).
"""
import html as htmlmod
import re
import shutil
import sys
from datetime import date
from pathlib import Path

import markdown

root = Path(sys.argv[1])
PUBLIC = "--public" in sys.argv
site = root / ("site_public" if PUBLIC else "site")
site.mkdir(exist_ok=True)
STAND = "Fassung 1.0 · formell keine S2e-Leitlinie · nicht verabschiedet · nicht im AWMF-Register · eingefroren am 03.12.2026"

# (Datei, Quelle, Titel, Bereich, Beschreibung)
PAGES = [
    ("leitlinie.html", "04-leitlinie/leitlinie_entwurf.md", "Leitlinie", "kern", ""),
    ("kitteltasche.html", "09-veroeffentlichung/kitteltasche.md", "Kitteltasche", "kern", ""),
    ("patienteninfo.html", "09-veroeffentlichung/patienteninformation.md", "Patienteninformation", "kern", ""),
    ("literatur.html", "04-leitlinie/literaturverzeichnis.md", "Literatur", "kern", ""),
    ("report.html", "04-leitlinie/leitlinienreport.md", "Leitlinienreport", "methodik",
     "Methodik, Suche und PRISMA-Fluss, Umgang mit Interessenkonflikten, offene Freigabepunkte"),
    ("etd.html", "04-leitlinie/etd_tabellen.md", "EtD-Tabellen", "methodik",
     "Abwägung je Empfehlung, Evidenzprofile, AMSTAR-2- und RoB-2-Bewertung (Entwurf)"),
    ("versionen.html", "04-leitlinie/versionsgeschichte.md", "Versionsgeschichte", "methodik",
     "Änderungen von v0.2 bis zur eingefrorenen Fassung 1.0"),
    ("gutachten-antwort.html", "04-leitlinie/stellungnahme_gutachten_2026-12-03.md", "Stellungnahme zum Gutachten", "methodik",
     "Entscheidung zu jedem Punkt des Gutachtens vom 03.12.2026"),
    ("zweitscreening.html", "02-recherche/zweitscreening_bericht.md", "KI-Zweitsichtung", "methodik",
     "Zweitsichtung des Screenings mit Kappa und Klärung jeder Abweichung"),
    ("evidenz.html", "03-evidenz/evidenzsynthese.md", "Evidenzsynthese Prävention", "evidenz",
     "Teil A: Prävention, Dosis, Testung, Sicherheit"),
    ("indikationen.html", "03-evidenz/indikationen/evidenzsynthese_indikationen.md", "Evidenzsynthese Indikationsgruppen", "evidenz",
     "Teil B: Indikationsgruppen I1 bis I8"),
    ("risikogruppen.html", "06-risikogruppen/risikogruppen_analyse.md", "Risikogruppen", "evidenz",
     "Prüfung der üblichen Risikogruppen; Grundlage der Definition „Risikoprofil“"),
    ("testindikation.html", "07-testindikation/testindikation_analyse.md", "Testindikation", "evidenz",
     "Prüfung der Testanlässe; Grundlage der Positiv- und Negativliste"),
    ("referenzwerte.html", "08-referenzwerte/referenzwerte_analyse.md", "Referenzwerte", "evidenz",
     "Herkunft der Schwellen und Referenzwerte"),
    ("coi.html", "03-evidenz/coi_register.md", "COI-Register Prävention", "coi",
     "Interessenkonflikte der Primärstudien zu Teil A, mit Würdigung"),
    ("coi-indikationen.html", "03-evidenz/indikationen/coi_register.md", "COI-Register Indikationsgruppen", "coi",
     "Interessenkonflikte der Primärstudien zu Teil B, mit Würdigung"),
    ("coi-ergaenzend.html", "03-evidenz/ergaenzend/coi_register.md", "COI-Register ergänzende Analysen", "coi",
     "Interessenkonflikte der gezielt ergänzten Studien"),
    ("aenderungen-qk.html", "04-leitlinie/aenderungsprotokoll_qk_1.0.md", "Protokoll Qualitätskontrolle 1.0", "qs",
     "Alle Prüfungen und Entscheidungen der Qualitätskontrolle"),
    ("qk-mechanisch.html", "09-veroeffentlichung/qk/qk_mechanisch.md", "Automatische Prüfung", "qs",
     "Ergebnis der Prüfskripte: Empfehlungs-IDs, Verweise, PMIDs, Grenzwerte, RoB"),
    ("qk-praxistest.html", "09-veroeffentlichung/qk/praxistest_2026-12-03.md", "Praxistest", "qs",
     "Prüfung an 14 Fallvignetten"),
]
BEREICHE = [("methodik", "Methodik"), ("evidenz", "Evidenz"), ("coi", "Interessenkonflikte"), ("qs", "Qualitätssicherung")]
PUBLIC_PAGES = {"index.html", "methodik.html", "leitlinie.html", "kitteltasche.html", "patienteninfo.html", "literatur.html",
                "report.html", "evidenz.html", "indikationen.html", "coi.html", "coi-indikationen.html", "coi-ergaenzend.html",
                "risikogruppen.html", "testindikation.html", "referenzwerte.html"}
if PUBLIC:
    PAGES = [p for p in PAGES if p[0] in PUBLIC_PAGES]
LINKS = {"leitlinienreport.md": "report.html", "../03-evidenz/coi_register.md": "coi.html",
         "../03-evidenz/evidenzsynthese.md": "evidenz.html", "leitlinie_entwurf.md": "leitlinie.html",
         "../03-evidenz/indikationen/evidenzsynthese_indikationen.md": "indikationen.html",
         "../03-evidenz/indikationen/coi_register.md": "coi-indikationen.html",
         "versionsgeschichte.md": "versionen.html", "stellungnahme_gutachten_2026-12-03.md": "gutachten-antwort.html",
         "../08-referenzwerte/referenzwerte_analyse.md": "referenzwerte.html",
         "../06-risikogruppen/risikogruppen_analyse.md": "risikogruppen.html",
         "../07-testindikation/testindikation_analyse.md": "testindikation.html",
         "literaturverzeichnis.md": "literatur.html", "../09-veroeffentlichung/kitteltasche.md": "kitteltasche.html",
         "../09-veroeffentlichung/patienteninformation.md": "patienteninfo.html",
         "../03-evidenz/ergaenzend/coi_register.md": "coi-ergaenzend.html",
         "aenderungsprotokoll_qk_1.0.md": "aenderungen-qk.html", "etd_tabellen.md": "etd.html",
         "../02-recherche/zweitscreening_bericht.md": "zweitscreening.html",
         "../09-veroeffentlichung/qk/qk_mechanisch.md": "qk-mechanisch.html"}
LINKS_BY_PAGE = {"indikationen.html": {"coi_register.md": "coi-indikationen.html"}}
PDFS = {"leitlinie.html": "vitamin-d-leitlinie.pdf", "kitteltasche.html": "vitamin-d-kitteltasche.pdf",
        "patienteninfo.html": "vitamin-d-patienteninfo.pdf"}

CSS = """
:root{--paper:#fff;--ink:#151515;--ink2:#4b4b48;--rule:#cdcdc8;--rule2:#e6e6e1;--link:#1b3d63;--link-h:#0c2340;
--serif:Charter,"Bitstream Charter","Sitka Text",Cambria,"Iowan Old Style","Noto Serif",Georgia,serif;
--sans:system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;--measure:40rem;--rn:4.25rem}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-padding-top:5.5rem}
body{margin:0;background:var(--paper);color:var(--ink);font:1.0625rem/1.58 var(--serif);font-kerning:normal;text-rendering:optimizeLegibility}
::selection{background:#d6e0ea;color:var(--ink)}
a{color:var(--link);text-decoration-thickness:.06em;text-underline-offset:.18em}a:hover{color:var(--link-h);text-decoration-thickness:.1em}
:focus-visible{outline:2px solid var(--link);outline-offset:3px}
.skip{position:absolute;left:1rem;top:-4rem;background:var(--ink);color:#fff;padding:.5rem .9rem;font:600 .9rem var(--sans);z-index:9}.skip:focus{top:.6rem}.skip:hover{color:#fff}
/* Kopf */
.kopf{position:sticky;top:0;z-index:5;background:var(--paper);border-bottom:1px solid var(--ink)}
.kopf-in{max-width:76rem;margin:auto;padding:.7rem 1.25rem .65rem;display:flex;flex-wrap:wrap;align-items:baseline;gap:.35rem 2rem}
.marke{font:700 1.05rem/1.2 var(--serif);color:var(--ink);text-decoration:none;letter-spacing:.005em;margin-right:auto}
.marke span{font:400 .8rem var(--sans);color:var(--ink2);margin-left:.6rem;letter-spacing:0}
.hauptnav{display:flex;flex-wrap:wrap;gap:.2rem 1.35rem;font:500 .875rem/1.4 var(--sans)}
.hauptnav a{color:var(--ink2);text-decoration:none;padding:.15rem 0;border-bottom:2px solid transparent}
.hauptnav a:hover{color:var(--ink);border-bottom-color:var(--rule)}
.hauptnav a[aria-current]{color:var(--ink);border-bottom-color:var(--ink)}
/* Seite */
.seite{max-width:76rem;margin:auto;padding:2.25rem 1.25rem 4rem}
.mit-toc{display:grid;grid-template-columns:14.5rem minmax(0,1fr);gap:0 2.5rem}
.toc{position:sticky;top:4.6rem;align-self:start;max-height:calc(100vh - 5.5rem);overflow:auto;font:.8125rem/1.4 var(--sans);padding:.2rem .5rem 1rem 0;scrollbar-width:thin;scrollbar-color:var(--rule) transparent}
.toc h2{font:700 .875rem var(--serif);color:var(--ink);margin:0 0 .6rem;border:0;padding:0}
.toc ol{list-style:none;margin:0;padding:0}.toc li{margin:0}.toc ol ol{padding-left:.8rem;margin:.1rem 0 .3rem}
.toc a{display:block;color:var(--ink2);text-decoration:none;padding:.18rem 0 .18rem .6rem;border-left:1px solid var(--rule2)}
.toc a:hover{color:var(--ink);border-left-color:var(--ink2)}.toc a[aria-current]{color:var(--ink);font-weight:600;border-left:2px solid var(--ink);padding-left:calc(.6rem - 1px)}
.toc-mobil{display:none}
/* Satzspalte mit Randspalte */
.text{display:grid;grid-template-columns:var(--rn) minmax(0,var(--measure)) minmax(0,1fr);min-width:0}
.text>*{grid-column:2}.text>.breit,.text>pre{grid-column:2/4}
.text h1{font:700 2rem/1.15 var(--serif);font-size:clamp(1.75rem,1.2rem + 1.6vw,2.35rem);letter-spacing:-.012em;margin:0 0 1.2rem;text-wrap:balance}
.text h1:not(:first-of-type){margin-top:3.2rem;padding-top:1rem;border-top:3px double var(--ink);font-size:1.6rem}
.text>.pdf-hinweis{margin:-.4rem 0 1.6rem;font:500 .875rem/1.4 var(--sans)}
.text h2{font:700 1.4rem/1.25 var(--serif);margin:2.8rem 0 .8rem;padding-top:.55rem;border-top:1px solid var(--ink);text-wrap:balance}
.text h3{font:700 1.1rem/1.3 var(--serif);margin:2rem 0 .5rem}
.text h4{font:600 .95rem var(--sans);margin:1.4rem 0 .4rem}
.text p,.text ul,.text ol{margin:0 0 .8rem}.text li{margin:.15rem 0}.text li>p{margin:.2rem 0}
.text strong{font-weight:700}
blockquote{margin:1.3rem 0;padding:.75rem 0 .7rem;border-top:2px solid var(--ink);border-bottom:1px solid var(--rule)}
blockquote p{margin:.3rem 0}blockquote>:first-child{margin-top:0}blockquote>:last-child{margin-bottom:0}
blockquote.empf{position:relative;background:none;padding:.85rem 0 .8rem;border-top:1px solid var(--ink);border-bottom:1px solid var(--rule)}
blockquote.empf+blockquote.empf{border-top:0;margin-top:-1.2rem}
.empf-kopf{position:relative}.empf .empf-kopf:not(:first-child){margin-top:1.1rem;padding-top:.8rem;border-top:1px solid var(--rule)}
.rn{position:absolute;left:calc(-1 * var(--rn));top:.12rem;width:calc(var(--rn) - .9rem);text-align:right;font:700 .875rem/1.2 var(--sans);color:var(--ink);text-decoration:none;font-variant-numeric:tabular-nums}
.rn:hover{text-decoration:underline}.empf .empf-kopf:not(:first-child) .rn{top:.92rem}
.breit{overflow-x:auto;margin:1.1rem 0 1.3rem;scrollbar-width:thin;scrollbar-color:var(--rule) transparent}
table{border-collapse:collapse;width:100%;font:.84rem/1.42 var(--sans);font-variant-numeric:tabular-nums}
th,td{padding:.42rem .6rem;text-align:left;vertical-align:top;border-bottom:1px solid var(--rule2)}
thead th{border-bottom:1.5px solid var(--ink);border-top:1.5px solid var(--ink);font-weight:600;background:none}
tbody tr:last-child td{border-bottom:1px solid var(--ink)}
code{font:.86em/1.4 ui-monospace,"Cascadia Mono",Consolas,monospace}
pre{border-top:1px solid var(--ink);border-bottom:1px solid var(--rule);padding:.8rem 0;overflow-x:auto;font-size:.82rem;line-height:1.4}pre code{background:none;padding:0}
hr{border:0;border-top:1px solid var(--rule);margin:2rem 0}
/* Fuß */
.fuss{border-top:1px solid var(--ink);font:.8125rem/1.55 var(--sans);color:var(--ink2)}
.fuss-in{max-width:76rem;margin:auto;padding:1.2rem 1.25rem 2.5rem;display:flex;flex-wrap:wrap;gap:.4rem 2rem;justify-content:space-between}
.fuss a{color:var(--ink2)}.fuss p{margin:0}
/* Startseite und Übersicht */
.titelblatt{padding:1rem 0 2rem;border-bottom:3px double var(--ink);margin-bottom:2.4rem}
.titelblatt h1{font:700 4rem/1 var(--serif);font-size:clamp(2.6rem,1.6rem + 4vw,4.4rem);letter-spacing:-.025em;margin:0 0 .9rem}
.titelblatt .untertitel{font:400 clamp(1.2rem,1rem + .8vw,1.55rem)/1.3 var(--serif);margin:0 0 1.1rem;max-width:34ch;text-wrap:balance}
.titelblatt .status{font:500 .875rem/1.5 var(--sans);color:var(--ink2);margin:0}
.register{list-style:none;margin:0 0 2.6rem;padding:0;border-top:1px solid var(--ink);max-width:52rem}
.register li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:.3rem 2rem;align-items:baseline;padding:1rem 0 1.05rem;border-bottom:1px solid var(--rule)}
.register h3{font:700 1.2rem/1.2 var(--serif);margin:0}.register h3 a{color:var(--ink);text-decoration:none}.register h3 a:hover{text-decoration:underline}
.register .beschr{grid-column:1;margin:.2rem 0 0;color:var(--ink2)}
.register .wege{grid-column:2;grid-row:1/3;display:flex;gap:1.1rem;font:600 .875rem/1.3 var(--sans);white-space:nowrap;align-self:center}
.register .wege a{padding:.45rem 0}
.register .wege small{font-weight:400;color:var(--ink2)}
.zweispaltig{display:grid;grid-template-columns:minmax(0,var(--measure)) minmax(0,1fr);gap:0 3.5rem}
.kernsaetze ol{padding-left:1.3rem;margin:0}.kernsaetze li{margin:0 0 .7rem}
.verzeichnis h3{font:italic 400 1.05rem var(--serif);color:var(--ink2);margin:1.6rem 0 .35rem}
.verzeichnis ul{list-style:none;margin:0;padding:0;border-top:1px solid var(--rule)}
.verzeichnis li{padding:.5rem 0;border-bottom:1px solid var(--rule2)}
.verzeichnis li a{font-weight:700}.verzeichnis li span{display:block;font-size:.875rem;color:var(--ink2)}
.abschnitt-titel{font:700 1.6rem/1.2 var(--serif);margin:0 0 1rem;padding-top:.55rem;border-top:1px solid var(--ink)}.titelblatt+.abschnitt-titel{border-top:0;padding-top:0}
.hinweis{font:.9375rem/1.5 var(--serif);color:var(--ink2)}
@media (max-width:68rem){.mit-toc{display:block}.toc{display:none}
.toc-mobil{display:block;margin:0 0 1.6rem;border-top:1px solid var(--ink);border-bottom:1px solid var(--rule);font:.875rem/1.4 var(--sans)}
.toc-mobil summary{cursor:pointer;padding:.7rem 0;font-weight:600;list-style:none;display:flex;align-items:center;gap:.6rem}.toc-mobil summary::-webkit-details-marker{display:none}.toc-mobil summary::before{content:"";width:.45rem;height:.45rem;border-right:1.5px solid var(--ink);border-bottom:1.5px solid var(--ink);transform:rotate(-45deg);transition:transform .15s ease-out}.toc-mobil[open] summary::before{transform:rotate(45deg)}
.toc-mobil ol{list-style:none;margin:0 0 .8rem;padding:0}.toc-mobil ol ol{padding-left:1rem}.toc-mobil a{display:block;padding:.3rem 0;color:var(--ink2)}
.zweispaltig{display:block}}
@media (max-width:44rem){.kopf{position:static}.text{display:block}.rn{position:static;display:inline-block;width:auto;margin:0 .5rem .2rem 0;padding:.05rem .4rem;border:1px solid var(--ink);font-size:.8rem}
.register li{grid-template-columns:1fr}.register .wege{grid-column:1;grid-row:auto;margin-top:.5rem;flex-wrap:wrap}
.seite{padding-top:1.4rem}.marke span{display:block;margin:.15rem 0 0}}
/* Kurzfassungen: serifenlos, für den Druck auf je zwei Seiten abgestimmt */
body.kitteltasche,body.patienteninfo{font-family:var(--sans)}
body.kitteltasche .text h1,body.kitteltasche .text h2,body.kitteltasche .text h3,body.patienteninfo .text h1,body.patienteninfo .text h2,body.patienteninfo .text h3{font-family:var(--sans)}
@media print{.kopf,.fuss,.toc,.toc-mobil,.skip,.pdf-hinweis{display:none!important}
body{background:var(--paper);color:var(--ink);font-size:10.5pt}.seite{max-width:none;padding:0}.mit-toc{display:block}
.text{display:block}.rn{position:static;display:inline;margin-right:.4em;font-size:inherit;color:var(--ink)}
.breit{overflow:visible}table{font-size:9pt}blockquote{background:none}a{color:var(--ink);text-decoration:none}
h2{break-after:avoid}tr,blockquote{break-inside:avoid}pre{font-size:7.5pt;white-space:pre}
body.kitteltasche{font-size:7.1pt;line-height:1.22}body.kitteltasche table{font-size:6.8pt;margin:.25rem 0}body.kitteltasche td,body.kitteltasche th{padding:1px 3px}body.kitteltasche .text h1{font-size:12pt;margin:0}body.kitteltasche .text h2{font-size:9.5pt;margin:.5rem 0 .2rem;padding-top:.15rem}body.kitteltasche p,body.kitteltasche ol,body.kitteltasche ul{margin:.2rem 0}body.kitteltasche .breit{margin:.25rem 0}
body.patienteninfo{font-size:9.4pt;line-height:1.35}body.patienteninfo .text h1{font-size:15pt;margin:0 0 .3rem}body.patienteninfo .text h2{font-size:11.5pt;margin:.7rem 0 .2rem;padding-top:.15rem}body.patienteninfo table{font-size:8.8pt}body.patienteninfo td{padding:3px 5px}body.patienteninfo p,body.patienteninfo ul{margin:.25rem 0}body.patienteninfo .breit{margin:.3rem 0}}
@media print{body.kitteltasche .text h2,body.patienteninfo .text h2{border-top:0;padding-top:0}body.kitteltasche th,body.patienteninfo th{padding:2px 4px}body.patienteninfo th{padding:3px 5px}body.kitteltasche thead th,body.patienteninfo thead th{border-width:1px}body.kitteltasche blockquote,body.patienteninfo blockquote{padding:.3rem .55rem;margin:.35rem 0}body.patienteninfo .text h1{margin-bottom:.2rem}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
@page{margin:11mm}
"""

JS = """(()=>{const l=[...document.querySelectorAll('.toc a')];if(!l.length||!('IntersectionObserver'in window))return;
const m=new Map(l.map(a=>[decodeURIComponent(a.hash.slice(1)),a]));let cur=null;
const io=new IntersectionObserver(es=>{for(const e of es){if(e.isIntersecting&&m.has(e.target.id)){if(cur)cur.removeAttribute('aria-current');cur=m.get(e.target.id);cur.setAttribute('aria-current','location');}}},{rootMargin:'-15% 0px -75% 0px'});
m.forEach((a,id)=>{const h=document.getElementById(id);if(h)io.observe(h);});})();"""


def render(md_text, fn):
    md_text = re.sub(r"\A---\n.*?\n---\n", "", md_text, flags=re.S)
    # Python-Markdown braucht 4 Leerzeichen für verschachtelte Listen
    md_text = re.sub(r"(?m)^ {2,3}(?=[-*] |\d+\. )", "    ", md_text)
    md_text = re.sub(r"(?m)^> {2,3}(?=[-*] |\d+\. )", ">     ", md_text)
    # Zitatblöcke: jede Zeile als eigener Absatz, Leerzeile vor Listen
    md_text = re.sub(r"(?m)^(> (?!- ).+)\n(?=> \S)", r"\1\n>\n", md_text)
    # Leerzeile vor Listen, die direkt auf einen Absatz folgen (sonst als Fließtext gesetzt)
    md_text = re.sub(r"(?m)^((?![-*] |\d+\. |\s|>|\||#).+)\n(?=(?:[-*] |\d+\. ))", r"\1\n\n", md_text)
    links = {**LINKS, "coi_register.md": "coi.html", **LINKS_BY_PAGE.get(fn, {})}
    for a, b in links.items():
        md_text = md_text.replace(f"]({a})", f"]({b})")
    if PUBLIC:
        for a, b in {"`leitlinie_entwurf.md`": "Leitlinie", "`coi_register.md`": "COI-Register"}.items():
            md_text = md_text.replace(a, b)
        md_text = re.sub(r"(?ms)^---\s*\n## Abgleich mit Leitlinie.*", "", md_text)
        md_text = re.sub(r"\[([^\]]+)\]\([^)]+\.md\)", r"\1", md_text)
        md_text = re.sub(r"\[([^\]]+)\]\(([^)#]+\.html)(#[^)]*)?\)",
                         lambda m: m.group(0) if m.group(2) in PUBLIC_PAGES else m.group(1), md_text)
        md_text = re.sub(r" ?\(Originalprotokolle und Gutachten in `_archiv/[^`]*`\)", "", md_text)
        md_text = re.sub(r"`[^`]*/[^`]*\.(?:md|json|jsonl|py|zip|gz)`", "", md_text)
    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "toc"],
                           extension_configs={"toc": {"toc_depth": "2-3"}})
    body = md.convert(md_text)
    # Tabellen: horizontal scrollbar und per Tastatur erreichbar
    body = re.sub(r"<table>", '<div class="breit" tabindex="0" role="region" aria-label="Tabelle">\n<table>', body)
    body = body.replace("</table>", "</table>\n</div>")
    # Empfehlungen: Randnummer und Sprungmarke
    kopf_re = r"<p><strong>(E\d+[ab]?) (?=[⇑⇓⇔])"

    def block(m):
        b = m.group(0)
        if not re.search(kopf_re, b):
            return b
        b = b.replace("<blockquote>", '<blockquote class="empf">', 1)
        return re.sub(kopf_re, lambda k: (f'<p class="empf-kopf" id="{k.group(1)}"><a class="rn" href="#{k.group(1)}" '
                                          f'aria-hidden="true" tabindex="-1">{k.group(1)}</a><strong>{k.group(1)} '), b)
    body = re.sub(r"(?s)<blockquote>.*?</blockquote>", block, body)
    return body, md.toc_tokens


def toc_html(tokens):
    def lst(ts):
        return "<ol>" + "".join(f'<li><a href="#{t["id"]}">{t["name"]}</a>{lst(t["children"]) if t["children"] else ""}</li>'
                                for t in ts) + "</ol>"
    return lst(tokens)


def kopf(fn):
    aktiv = "methodik.html" if fn not in {"index.html", "leitlinie.html", "kitteltasche.html", "patienteninfo.html", "literatur.html"} else fn
    nav = [("leitlinie.html", "Leitlinie"), ("kitteltasche.html", "Kitteltasche"), ("patienteninfo.html", "Patienteninformation"),
           ("literatur.html", "Literatur"), ("methodik.html", "Methodik und Evidenz")]
    links = "".join(f'<a href="{f}"{" aria-current=page" if f == aktiv else ""}>{t}</a>' for f, t in nav)
    return (f'<a class="skip" href="#inhalt">Zum Inhalt springen</a><header class="kopf"><div class="kopf-in">'
            f'<a class="marke" href="index.html">Vitamin D<span>Leitlinie · Fassung 1.0</span></a>'
            f'<nav class="hauptnav" aria-label="Hauptnavigation">{links}</nav></div></header>')


def fuss(src=None):
    quelle = "" if PUBLIC or not src else f'<p>Erzeugt am {date.today().isoformat()} aus <code>{src}</code></p>'
    return (f'<footer class="fuss"><div class="fuss-in"><p>{STAND} · Lizenz CC BY-NC-ND 4.0</p>'
            f'<p><a href="index.html">Startseite</a> · <a href="methodik.html">Methodik und Evidenz</a></p>{quelle}</div></footer>')


def seite(fn, title, body_class, inhalt, src=None, script=False):
    html = (f'<!doctype html><html lang="de"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} – Vitamin-D-Leitlinie</title>'
            f'<meta name="description" content="Vitamin D: Prävention, Testung und hausärztliche Versorgung bei Indikationsgruppen. {STAND}.">'
            f'<style>{CSS}</style></head><body class="{body_class}">{kopf(fn)}{inhalt}{fuss(src)}'
            + (f"<script>{JS}</script>" if script else "") + "</body></html>")
    (site / fn).write_text(html, encoding="utf-8")


# PDFs bereitstellen
pdfdir = site / "pdf"
pdfdir.mkdir(exist_ok=True)
pdf_info = {}
for fn, name in PDFS.items():
    q = root / "09-veroeffentlichung/pdf" / name
    if q.exists():
        shutil.copy2(q, pdfdir / name)
        pdf_info[fn] = (f"pdf/{name}", f"{q.stat().st_size / 1024:,.0f} kB".replace(",", "."))

# Dokumentseiten
for fn, src, title, bereich, _ in PAGES:
    if not (root / src).exists():
        continue
    body, tokens = render((root / src).read_text(encoding="utf-8"), fn)
    mit_toc = len(tokens) >= 4 and fn not in {"kitteltasche.html", "patienteninfo.html"}
    pdf = ""
    if fn in pdf_info:
        pfad, groesse = pdf_info[fn]
        pdf = f'<p class="pdf-hinweis"><a href="{pfad}" type="application/pdf">Als PDF herunterladen</a> ({groesse})</p>'
        body = body.replace("</h1>", "</h1>" + pdf, 1) if "</h1>" in body else pdf + body
    if mit_toc:
        t = toc_html(tokens)
        inhalt = (f'<div class="seite mit-toc"><nav class="toc" aria-label="Inhalt dieser Seite"><h2>Inhalt</h2>{t}</nav>'
                  f'<main id="inhalt" class="text"><details class="toc-mobil"><summary>Inhalt dieser Seite</summary>{t}</details>'
                  f'{body}</main></div>')
    else:
        inhalt = f'<div class="seite"><main id="inhalt" class="text">{body}</main></div>'
    seite(fn, title, fn[:-5], inhalt, src, script=mit_toc)

# Startseite
ll = (root / "04-leitlinie/leitlinie_entwurf.md").read_text(encoding="utf-8")
kern = re.search(r"(?ms)^## Die Leitlinie in fünf Sätzen\n(.*?)(?=^## )", ll).group(1)
kern_html = markdown.markdown(kern, extensions=["sane_lists"])
n_empf = len(re.findall(r"(?m)^> \*\*E\d+[ab]? [⇑⇓⇔]", ll))
lit = (root / "04-leitlinie/literaturverzeichnis.md").read_text(encoding="utf-8")
n_lit = len(re.findall(r"(?m)^\| \d+ \| \[\d{8}\]", lit))
untertitel = "Prävention, Testung und hausärztliche Versorgung bei Indikationsgruppen"
dok = [("leitlinie.html", "Leitlinie", f"Langfassung mit {n_empf} Empfehlungen: Teil A Prävention, Testung und Absetzen; Teil B Indikationsgruppen", True),
       ("kitteltasche.html", "Kitteltasche", "Zwei Seiten zum Ausdrucken für die Praxis: Dosen, Testanlässe, Warnzeichen", False),
       ("patienteninfo.html", "Patienteninformation", "Zwei Seiten in einfacher Sprache zur Weitergabe an Patientinnen und Patienten", False),
       ("literatur.html", "Literatur", f"{n_lit} zitierte Publikationen mit Quelle und Einstufung der Interessenkonflikte", True)]
reg = []
for fn, titel, beschr, lesen_zuerst in dok:
    wege = []
    lesen = f'<a href="{fn}">Im Browser lesen</a>'
    if fn in pdf_info:
        pfad, groesse = pdf_info[fn]
        p = f'<a href="{pfad}" type="application/pdf">PDF <small>{groesse}</small></a>'
        wege = [lesen, p]
    else:
        wege = [lesen]
    reg.append(f'<li><h3><a href="{fn}">{titel}</a></h3><p class="beschr">{beschr}</p><p class="wege">{"".join(wege)}</p></li>')
seiten_da = {p[0] for p in PAGES}


def verzeichnis(gruppen_titel_ebene="h3"):
    out = []
    for key, name in BEREICHE:
        eintraege = [p for p in PAGES if p[3] == key and p[0] in seiten_da]
        if not eintraege:
            continue
        out.append(f"<{gruppen_titel_ebene}>{name}</{gruppen_titel_ebene}><ul>"
                   + "".join(f'<li><a href="{f}">{t}</a><span>{d}</span></li>' for f, _, t, _, d in eintraege) + "</ul>")
    return "".join(out)


start = (f'<div class="seite"><main id="inhalt">'
         f'<div class="titelblatt"><h1>Vitamin D</h1><p class="untertitel">{untertitel}</p>'
         f'<p class="status">{STAND}</p></div>'
         f'<h2 class="abschnitt-titel">Dokumente</h2><ul class="register">{"".join(reg)}</ul>'
         f'<div class="zweispaltig"><section class="kernsaetze" aria-labelledby="kern"><h2 class="abschnitt-titel" id="kern">Die Leitlinie in fünf Sätzen</h2>{kern_html}'
         f'<p class="hinweis">Die Leitlinie ersetzt nicht die ärztliche Entscheidung im Einzelfall. Sie ist nicht verabschiedet und dient der Konsultation.</p></section>'
         f'<section class="verzeichnis" aria-labelledby="meth"><h2 class="abschnitt-titel" id="meth">Methodik und Evidenz</h2>'
         f'<p class="hinweis">Wie die Empfehlungen entstanden sind: Recherche, Bewertung, Interessenkonflikte und Qualitätssicherung. '
         f'<a href="methodik.html">Alle Unterlagen im Überblick</a></p>{verzeichnis()}</section></div>'
         f'</main></div>')
seite("index.html", "Startseite", "start", start)

meth = (f'<div class="seite"><main id="inhalt" class="text"><h1>Methodik und Evidenz</h1>'
        f'<p>Alle Unterlagen, auf denen die Empfehlungen beruhen. Die Leitlinie selbst und ihre Kurzfassungen stehen auf der <a href="index.html">Startseite</a>.</p>'
        f'<div class="verzeichnis">{verzeichnis("h2")}</div></main></div>')
seite("methodik.html", "Methodik und Evidenz", "methodik", meth)

# veraltete Seiten aus früheren Builds entfernen
gueltig = {"index.html", "methodik.html"} | seiten_da
for f in site.glob("*.html"):
    if f.name not in gueltig:
        f.unlink()
print("ok", sorted(gueltig))
