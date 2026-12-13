#!/usr/bin/env python3
"""Builds products.html, the Product Architectures page: each IBM product on the Architecture
Whiteboard drawn as a layered stack from the user down to the hardware, with drill-down into
every component, the deployment options and who runs each layer, and request paths.

Usage: python3 src/products/prod_build.py
"""
import html, json, pathlib
from prod_common import LAYERS, LAYER_IDS, OWNERS, STATUS, CHECKED
import sys
from prod_catalog import PRODUCTS, FAMILIES, node_products

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
OUT = ROOT / "products.html"
esc = lambda s: html.escape(s, quote=True)

sys.path.insert(0, str(ROOT / "src" / "customers"))
from cust_model import NODES

# every block on the Architecture Whiteboard maps to at least one product
_np = node_products()
missing = [n for n in NODES if n not in _np]
assert not missing, ("whiteboard blocks with no product architecture", missing)
unknown = [n for n in _np if n not in NODES]
assert not unknown, ("product wb names an unknown whiteboard block", unknown)

# ------------------------------------------------------------------ checks
TAGS = {None, "ext", "new", "deprecated"}
KINDS = {"saas", "managed", "cust-cloud", "onprem", "z", "power"}
assert len({p["id"] for p in PRODUCTS}) == len(PRODUCTS), "duplicate product id"
all_ids = set()
for p in PRODUCTS:
    pid, src = p["id"], p["src"]
    for k in ("id", "name", "short", "family", "version", "versionNote", "summary", "layers", "deploy", "traces", "facts", "notes", "src"):
        assert k in p, (pid, "missing", k)
    assert set(p["layers"]) == set(LAYER_IDS), (pid, "needs every layer", set(LAYER_IDS) ^ set(p["layers"]))
    ids = {}
    def walk(c, depth, layer):
        assert c["id"] not in all_ids, ("duplicate component id", c["id"])
        all_ids.add(c["id"]); ids[c["id"]] = layer
        assert c["tag"] in TAGS, (c["id"], c["tag"])
        assert c["n"] and c["d"], (c["id"], "needs a name and a description")
        for s in c["src"]: assert s in src, (pid, c["id"], "unknown source", s)
        for k in c["k"]: walk(k, depth + 1, layer)
    for lid, comps in p["layers"].items():
        assert comps, (pid, lid, "empty layer")
        for c in comps: walk(c, 0, lid)
    for d in p["deploy"]:
        assert d["kind"] in KINDS, (pid, d["id"], d["kind"])
        assert d["st"] in STATUS, (pid, d["id"], d["st"])
        assert set(d["own"]) == set(LAYER_IDS) and all(o in OWNERS for o in d["own"].values()), (pid, d["id"], "owner per layer")
        for s in d["src"]: assert s in src, (pid, d["id"], s)
    for t in p["traces"]:
        for cid, text in t["steps"]:
            assert cid in ids, (pid, t["id"], "trace step names an unknown component", cid)
            assert text, (pid, t["id"], cid)
    for _, _, s in p["facts"]: assert s in src, (pid, "fact source", s)
assert any(p.get("flagship") for p in PRODUCTS), "a flagship product is required"

# ------------------------------------------------------------------ data for the script
def count(cs):
    return sum(1 + count(c["k"]) for c in cs)

def depth(cs):
    return max((1 + depth(c["k"]) for c in cs), default=0)

data = {
    "layers": [{"id": a, "n": b, "d": c} for a, b, c in LAYERS],
    "owners": {k: {"n": n, "c": c} for k, (n, c) in OWNERS.items()},
    "status": STATUS,
    "products": [dict(p, src={k: {"t": t, "u": u} for k, (t, u) in p["src"].items()},
                      count=sum(count(v) for v in p["layers"].values()),
                      depth=max(depth(v) for v in p["layers"].values()))
                 for p in PRODUCTS],
    "checked": CHECKED,
    "wb": {k: v[1] for k, v in NODES.items()},
}
DATA_JSON = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")

# ------------------------------------------------------------------ static parts
# Reuse the Carbon tokens, masthead, tabs, chips and buttons of the Architecture Whiteboard.
BASE = (ROOT / "src" / "customers" / "cust.css").read_text(encoding="utf-8").split("/* the whiteboard */")[0]
CSS = BASE + (HERE / "prod.css").read_text(encoding="utf-8")
JS = (HERE / "prod.js").read_text(encoding="utf-8")

def tile(p):
    return (f'<button type="button" class="ptile{" flag" if p.get("flagship") else ""}" data-p="{p["id"]}" aria-pressed="false">'
            f'<span class="pn">{esc(p["short"])}</span><span class="pv">{esc(p["version"])}</span>'
            f'<span class="pc">{sum(count(v) for v in p["layers"].values())} components, {len(p["deploy"])} deployment option{"s" if len(p["deploy"]) != 1 else ""}</span></button>')
# One heading per product family (in page order) instead of the family name repeated on every tile.
runs = []
for p in PRODUCTS:
    if runs and runs[-1][0] == p["family"]: runs[-1][1].append(p)
    else: runs.append((p["family"], [p]))
FAMC = {"Asset operations": "#24a148", "AI and agents": "#8a3ffc", "Automation and decisions": "#08bdba", "Build, operate and FinOps": "#ff832b",
        "Integration and events": "#33b1ff", "Data": "#4589ff", "Platform": "#fa4d56", "Storage": "#fa4d56", "Security and sovereignty": "#ee5396", "Systems": "#a6c8ff"}
for f, _ in runs: assert f in FAMC, f
tiles = "".join(f'<div class="pfam" style="--fc:{FAMC[f]}"><p class="pfh">{esc(f)}</p><div class="ptiles">{"".join(tile(p) for p in ps)}</div></div>' for f, ps in runs)
owner_legend = "".join(f'<li><i style="--oc:{c}"></i>{esc(n)}</li>' for k, (n, c) in OWNERS.items())
n_comp = sum(count(v) for p in PRODUCTS for v in p["layers"].values())

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Product Architectures</title>
<meta name="description" content="Technical architecture of the IBM products on the Architecture Whiteboard, from the user down to the hardware, with drill-down into every component, deployment options and request paths. Maximo Application Suite 9.2 first.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400&family=IBM+Plex+Sans:wght@300;400;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head><body>
<header class="masthead"><div class="mh"><a class="brand" href="index.html"><b>IBM</b><span>Automation, data and AI</span></a>
<nav aria-label="Pages"><a href="index.html">Architecture Whiteboard</a><a href="products.html" aria-current="page">Product Architectures</a><a href="designer.html">Design your own</a></nav></div></header>

<section class="hero ph" id="top"><div class="grid">
<p class="eyebrow">{len(PRODUCTS)} products, {n_comp} components</p>
<h1>See how each IBM product is built, from the user down to the hardware</h1>
<p class="lead">Pick a product. Its architecture is drawn in eight layers, from the people and systems that use it to the processors it runs on. Select any component to drill into what it is made of, and keep going until you reach the pods, data stores and nodes. Then see where it can be installed and who runs each layer.</p>
<div class="pfams" id="ptiles" role="group" aria-label="Products">{tiles}</div>
<p class="disc">Versions and component names are taken from IBM, Red Hat and Confluent documentation, release catalogs and announcements, checked on {CHECKED}. Each component links to its sources. Sizing figures are starting points only; final sizing comes from IBM technical specialists.</p>
</div></section>

<section class="psec" id="product" aria-labelledby="pname"><div class="grid">
<div class="phead"><div><p class="eyebrow" id="pfam"></p><h2 id="pname"></h2><p class="pver" id="pver"></p><p class="ssum" id="psum"></p><p class="pwb" id="pwb"></p></div>
<dl class="facts" id="pfacts"></dl></div>
<div class="tabs" role="tablist" aria-label="View">
<button type="button" role="tab" class="tab" id="tab-stack" aria-selected="true" aria-controls="v-stack">Architecture stack</button>
<button type="button" role="tab" class="tab" id="tab-deploy" aria-selected="false" aria-controls="v-deploy">Deployment options</button>
<button type="button" role="tab" class="tab" id="tab-src" aria-selected="false" aria-controls="v-src">Sources</button></div>

<div id="v-stack" role="tabpanel" aria-labelledby="tab-stack">
<div class="tools"><div class="srch"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M15 14.3 10.7 10A5.5 5.5 0 1 0 10 10.7l4.3 4.3zM2 6.5A4.5 4.5 0 1 1 6.5 11 4.5 4.5 0 0 1 2 6.5z"/></svg><input id="q" type="search" placeholder="Find a component, pod or data store" aria-label="Find a component"></div>
<div class="chipset"><span class="lbl" id="tr-l">Follow a request</span><div class="chips" id="trchips" role="group" aria-labelledby="tr-l"></div></div></div>
<div class="trbar" id="trbar" hidden></div>
<div class="stackwrap"><div class="stack" id="stack"></div>
<aside class="drill" id="drill" aria-live="polite"></aside></div>
<ul class="notes" id="pnotes"></ul>
</div>

<div id="v-deploy" role="tabpanel" aria-labelledby="tab-deploy" hidden>
<p class="intro">Each row is a way to install the product. The coloured cells show who runs each layer, from the users at the top to the hardware at the bottom. Select a row for details.</p>
<ul class="olegend">{owner_legend}</ul>
<div class="dwrap"><table class="dm" id="dm"></table></div>
<div class="ddet" id="ddet" aria-live="polite"></div>
</div>

<div id="v-src" role="tabpanel" aria-labelledby="tab-src" hidden>
<ul class="srcl" id="srcl"></ul>
<p class="note">Sources were checked on {CHECKED}. Product capabilities, versions and packaging change often; confirm them on IBM documentation before quoting them to a client.</p>
</div>
</div></section>

<script type="application/json" id="pdata">{DATA_JSON}</script>
<script>{JS}</script>
</body></html>
"""
OUT.write_text(page, encoding="utf-8")
print("wrote", OUT, len(page), "bytes,", len(PRODUCTS), "products,", n_comp, "components")
