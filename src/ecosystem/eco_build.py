#!/usr/bin/env python3
"""Builds ecosystem.html, the IBM & Ecosystem tab: one enterprise architecture map per anonymised
customer profile, mixing the IBM products of the Product Architectures catalog with other vendors and
in-house systems, on a pannable canvas with drill-down from the enterprise to a domain to a system.

Usage: python3 src/ecosystem/eco_build.py
Reads maps/*.json (one file per profile) and the product ids in prod_catalog.

Each system carries a status: "confirmed" (a public source names the organisation using it) or
"inferred" (typical for an organisation of this kind, to confirm in discovery). The sources themselves
name the organisations, so they are kept with the account team and never committed: the repository is
public. If a private list of names is available (ECO_DENYLIST or the project files folder), the build
fails when any of them appears in the published data.
"""
import html, json, os, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE.parent / "customers"))
sys.path.insert(0, str(HERE.parent / "products"))
from prod_catalog import PRODUCTS  # noqa: E402
sys.path.insert(0, str(HERE.parent))
from gate import gate  # noqa: E402  password prompt on every page

OUT = ROOT / "ecosystem.html"
esc = lambda s: html.escape(s, quote=True)

# profiles in page order: file name and the industry colour of its tile
ORDER = [("airline_a", "#8a3ffc"), ("airline_b", "#6929c4"), ("airport", "#1192e8"), ("port", "#24a148"), ("retail", "#eb6200")]
DOMAINS = ["channels", "commercial", "operations", "assets", "customer", "corporate", "integration", "data_ai", "platform", "security"]
PIDS = {p["id"]: p for p in PRODUCTS}

maps = []
for slug, col in ORDER:
    d = json.loads((HERE / "maps" / f"{slug}.json").read_text(encoding="utf-8"))
    d["id"], d["col"] = slug, col
    maps.append(d)

# ------------------------------------------------------------------ checks
for m in maps:
    k = m["id"]
    assert [x["id"] for x in m["domains"]] == DOMAINS, (k, "domains must be the ten standard ids in order")
    ids = set()
    for dm in m["domains"]:
        assert dm["name"] and dm["systems"], (k, dm["id"])
        for s in dm["systems"]:
            assert s["id"] not in ids, (k, "duplicate system id", s["id"])
            ids.add(s["id"])
            assert s["kind"] in ("ibm", "vendor", "inhouse"), (k, s["id"], s["kind"])
            assert s["status"] in ("confirmed", "inferred"), (k, s["id"], s["status"])
            assert s["name"] and s["vendor"] and s["role"], (k, s["id"])
            assert "prod" not in s or s["prod"] in PIDS, (k, s["id"], s.get("prod"))
            assert "product" not in s or (s["product"] and s["product"] != s["name"]), (k, s["id"], "product must name the vendor product")
            assert s["kind"] != "ibm" or "prod" in s or s["id"] in ("ibm_cloud", "ibm_services", "ibm_pa"), (k, s["id"], "IBM system without a product link")
    for f in m["flows"]:
        assert f["from"] in ids and f["to"] in ids, (k, "flow", f)
        assert f["status"] in ("confirmed", "inferred") and f["label"], (k, f)
    for f in m["ibm_fit"]:
        assert f["product"] in PIDS, (k, "unknown product", f["product"])
        assert f["domain"] in DOMAINS and f["where"], (k, f["product"])
        for c in f["connects"]: assert c in ids, (k, f["product"], c)

# nothing on the public page may identify an organisation: no links, and no name from the private list
blob = json.dumps(maps, ensure_ascii=False)
assert not re.search(r"https?://|www\.", blob), "maps must not carry links: sources stay private"
deny = os.environ.get("ECO_DENYLIST") or "/mnt/project-files/ecosystem/denylist.txt"
if pathlib.Path(deny).is_file():
    low = blob.lower()
    for w in pathlib.Path(deny).read_text(encoding="utf-8").splitlines():
        w = w.strip().lower()
        if w and not w.startswith("#"):
            assert not re.search(r"\b" + re.escape(w) + r"\b", low), "a name from the private list appears in the maps"
    print("checked the maps against the private name list")
else:
    print("note: private name list not found; skipped the name check")

# ------------------------------------------------------------------ data for the page
for m in maps:
    for dm in m["domains"]:
        for s in dm["systems"]:
            s.pop("ev", None)  # evidence ids point into the private source list; not needed on the page
used = {f["product"] for m in maps for f in m["ibm_fit"]} | {s["prod"] for m in maps for dm in m["domains"] for s in dm["systems"] if "prod" in s}
prods = {p: {"name": PIDS[p]["name"], "short": PIDS[p].get("short", PIDS[p]["name"]), "family": PIDS[p].get("family", ""), "summary": PIDS[p].get("summary", "")} for p in sorted(used)}
DATA_JSON = json.dumps({"maps": maps, "prods": prods}, ensure_ascii=False).replace("</", "<\\/")

BASE = (ROOT / "src" / "customers" / "cust.css").read_text(encoding="utf-8").split("/* the whiteboard */")[0]
CSS = BASE + (HERE / "eco.css").read_text(encoding="utf-8")
JS = (HERE / "eco.js").read_text(encoding="utf-8")

n_sys = sum(len(dm["systems"]) for m in maps for dm in m["domains"])
n_conf = sum(1 for m in maps for dm in m["domains"] for s in dm["systems"] if s["status"] == "confirmed")


def tile(i, m):
    sy = [s for dm in m["domains"] for s in dm["systems"]]
    conf = sum(1 for s in sy if s["status"] == "confirmed")
    ibm = sum(1 for s in sy if s["kind"] == "ibm")
    ibmc = sum(1 for s in sy if s["kind"] == "ibm" and s["status"] == "confirmed")
    return (f'<button type="button" class="stile etile" data-m="{m["id"]}" aria-pressed="{"true" if i == 0 else "false"}" style="--cc:{m["col"]}">'
            f'<svg class="chk" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 1a7 7 0 1 0 0 14A7 7 0 0 0 8 1zm-1 10L4 8l1-1 2 2 4-4 1 1z"/></svg>'
            f'<span class="ci">{esc(m["industry"])}</span><span class="cn">{esc(m["label"])}</span>'
            f'<span class="tbar" aria-hidden="true"><i style="width:{100 * ibm / (len(sy) + len(m["ibm_fit"])):.1f}%"></i><i class="f" style="width:{100 * len(m["ibm_fit"]) / (len(sy) + len(m["ibm_fit"])):.1f}%"></i></span>'
            f'<span class="cm">{len(sy)} systems · {conf} confirmed · {ibm} IBM ({ibmc} confirmed) · {len(m["ibm_fit"])} IBM fits</span></button>')


tiles = "".join(tile(i, m) for i, m in enumerate(maps))
ZI = '<svg class="ic" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 2h4v1H3v3H2zm8 0h4v4h-1V3h-3zM2 10h1v3h3v1H2zm11 0h1v4h-4v-1h3z"/></svg>'

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>IBM &amp; Ecosystem</title>
<meta name="description" content="Enterprise architecture maps for five anonymised profiles (two network airlines, a hub airport operator, a port and logistics group and a retail group): IBM products next to other vendors and in-house systems, each marked confirmed from a public source or inferred, with drill-down from the enterprise to a domain to a system.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400&family=IBM+Plex+Sans:wght@300;400;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head><body>
<header class="masthead"><div class="mh"><a class="brand" href="index.html"><b>IBM</b><span>Automation, data and AI</span></a>
<nav aria-label="Pages"><a href="index.html">Architecture Whiteboard</a><a href="products.html">Product Architectures</a><a href="designer.html">Design your own</a><a href="aiom.html">AI Operating Model</a><a href="ecosystem.html" aria-current="page">IBM &amp; Ecosystem</a></nav></div></header>

<section class="hero eh" id="top"><div class="grid">
<p class="eyebrow">IBM &amp; Ecosystem · {len(maps)} enterprise maps · {n_sys} systems, {n_conf} confirmed from public sources</p>
<h1>What they run today, and where IBM fits in.</h1>
<p class="lead">Each map shows one organisation's whole enterprise: its IBM products, other vendors and in-house systems, by domain. Select a domain to drill into it, and a system for its details.</p>
<div class="tiles etiles" role="group" aria-label="Choose a profile">{tiles}</div>
<p class="disc">Profiles are anonymised. Confirmed means a public source (a case study, press release, annual report or vendor announcement) names the organisation using the system; the sources are kept by the account team and are not published here. Inferred means typical for an organisation of this kind, to confirm in discovery. IBM fits are proposals for discussion.</p>
</div></section>

<section class="band layer esec" id="map" aria-labelledby="maph"><div class="grid">
<div class="sthead"><div><p class="eyebrow" id="mind"></p><h2 id="maph"></h2><p class="ssum" id="msum"></p></div>
<dl class="stats" id="mstats"></dl></div>

<div class="ebar">
<nav class="crumb" id="crumb" aria-label="Map level"></nav>
<div class="etools">
<div class="elens" id="elens" role="group" aria-label="View"><button type="button" data-l="ibm" aria-pressed="true"><svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="7" cy="7" r="4.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="m10.5 10.5 3.5 3.5" stroke="currentColor" stroke-width="1.6"/></svg>IBM lens</button><button type="button" data-l="all" aria-pressed="false">Whole estate</button></div>
<label class="efind"><span class="sr">Find a system</span><input type="search" id="efind" placeholder="Find a system or vendor" autocomplete="off"></label>
<button type="button" class="bx ghost sm" id="eflows" aria-pressed="false">Show all data flows</button>
<div class="ezoom" role="group" aria-label="Zoom"><button type="button" class="bx ghost sm" id="zout" aria-label="Zoom out">−</button><button type="button" class="bx ghost sm zl" id="zlev" title="Fit the map (0)">100%</button><button type="button" class="bx ghost sm" id="zin" aria-label="Zoom in">+</button></div>
<button type="button" class="bx ghost sm fsb" id="efs" aria-pressed="false">{ZI}<span>Full screen</span></button>
</div></div>

<div class="ecanvas" id="ecanvas"><svg id="esvg" class="esvg" role="application" aria-label="Enterprise architecture map. Drag to pan, wheel or pinch to zoom, select a domain to drill in."><g id="eworld"></g></svg>
<div class="ehud" id="ehud"></div></div>
<ul class="eleg" id="eleg" aria-label="Legend: select to show or fade">
<li><button type="button" data-f="ibm" aria-pressed="true"><i class="k-ibm"></i>IBM in use</button></li>
<li><button type="button" data-f="vendor" aria-pressed="true"><i class="k-vendor"></i>Other vendor</button></li>
<li><button type="button" data-f="inhouse" aria-pressed="true"><i class="k-inhouse"></i>In-house</button></li>
<li><button type="button" data-f="inferred" aria-pressed="true"><i class="k-inf"></i>Inferred, to confirm</button></li>
<li><button type="button" data-f="fit" aria-pressed="true"><i class="k-fit"></i>Where IBM fits</button></li>
</ul>
<p class="ehint" id="ehint"></p>
</div></section>

<aside class="odrawer edrawer" id="edrawer" aria-label="Details" hidden><button type="button" class="mclose" id="eclose" aria-label="Close"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M12 4.7 11.3 4 8 7.3 4.7 4 4 4.7 7.3 8 4 11.3l.7.7L8 8.7l3.3 3.3.7-.7L8.7 8z"/></svg></button><div id="edb"></div></aside>

<script type="application/json" id="edata">{DATA_JSON}</script>
<script>{JS}</script>
</body></html>
"""
OUT.write_text(gate(page), encoding="utf-8")
print("wrote", OUT, len(page), "bytes,", len(maps), "maps,", n_sys, "systems,", n_conf, "confirmed")
