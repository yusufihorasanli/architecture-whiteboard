#!/usr/bin/env python3
"""Builds products.html, the Product Architectures page: each IBM product on the Architecture
Whiteboard drawn as a layered stack from the user down to the hardware, with drill-down into
every component, the deployment options and who runs each layer, and request paths.

Usage: python3 src/products/prod_build.py
"""
import html, json, pathlib
from prod_common import LAYERS, LAYER_IDS, OWNERS, STATUS, CHECKED, REF_LANES, LINK_KINDS, SEC_DOMAINS, FIG_TONES, ZONE_TONES
import sys
from prod_catalog import PRODUCTS, FAMILIES, node_products

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
OUT = ROOT / "products.html"
esc = lambda s: html.escape(s, quote=True)

sys.path.insert(0, str(ROOT / "src" / "customers"))
from cust_model import NODES
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from gate import gate  # noqa: E402  password prompt on every page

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
    # reference architecture
    lanes = {l[0] for l in REF_LANES}
    nodes = {n["id"]: n for n in p["ref"]["nodes"]}
    assert len(nodes) == len(p["ref"]["nodes"]), (pid, "duplicate diagram box id")
    assert len(nodes) >= 8, (pid, "reference diagram needs at least 8 boxes", len(nodes))
    for n in nodes.values():
        assert n["lane"] in lanes, (pid, n["id"], "unknown lane", n["lane"])
        assert 0 <= n["col"] <= 5, (pid, n["id"], "column out of range", n["col"])
        assert n["ref"] is None or n["ref"] in ids, (pid, n["id"], "diagram box opens an unknown component", n["ref"])
        assert len(n["n"]) <= 26, (pid, n["id"], "box name longer than 26 characters", n["n"])
        assert len(n["s"]) <= 30, (pid, n["id"], "box subtitle longer than 30 characters", n["s"])
    for a in nodes.values():
        for b in nodes.values():
            assert a is b or a["lane"] != b["lane"] or abs(a["col"] - b["col"]) >= 1, (pid, "boxes overlap", a["id"], b["id"])
    seen = {}
    for n in nodes.values():
        k = (n["lane"], n["col"]); assert k not in seen, (pid, "two boxes in one place", n["id"], seen.get(k)); seen[k] = n["id"]
    assert len(p["ref"]["links"]) >= 8, (pid, "reference diagram needs at least 8 connections")
    for l in p["ref"]["links"]:
        assert l["a"] in nodes and l["b"] in nodes, (pid, "connection names an unknown box", l)
        assert l["k"] in LINK_KINDS, (pid, l)
        assert len(l["t"]) <= 24, (pid, "connection label longer than 24 characters", l["t"])
    assert {n for l in p["ref"]["links"] for n in (l["a"], l["b"])} == set(nodes), (pid, "unconnected diagram boxes", set(nodes) - {n for l in p["ref"]["links"] for n in (l["a"], l["b"])})
    assert len(p["planes"]) == 3 and all(a and b for a, b in p["planes"]), (pid, "three planes")
    assert len(p["dec"]) >= 3 and all(len(x) == 3 for x in p["dec"]), (pid, "three design decisions")
    assert len(p["topo"]) >= 2, (pid, "two topologies")
    for t in p["topo"]:
        assert t["sites"] and t["rto"] and t["rpo"] and t["link"], (pid, t["n"])
        for s in t["src"]: assert s in src, (pid, t["n"], s)
    assert len(p["ha"]) >= 4 and all(len(x) == 4 for x in p["ha"]), (pid, "HA and DR rows")
    for dom, text, s in p["sec"]:
        assert dom in SEC_DOMAINS, (pid, "unknown security domain", dom)
        assert s is None or s in src, (pid, "security source", s)
    assert len({x[0] for x in p["sec"]}) >= 5, (pid, "security covers at least five domains")
    assert len(p["ints"]) >= 5 and all(x[0] in ("in", "out", "both") and len(x) == 5 for x in p["ints"]), (pid, "interfaces")
    assert len(p["ops"]) >= 4, (pid, "operations")
    assert p["traces"], (pid, "at least one request path")
    # overview illustration (optional)
    if p.get("fig"):
        f = p["fig"]
        assert f["title"] and f["caption"] and f["zones"], (pid, "illustration needs a title, caption and zones")
        for s in f["src"]: assert s in src, (pid, "illustration source", s)
        fids = set()
        def fcheck(x):
            assert x["id"] not in fids, (pid, "duplicate illustration id", x["id"]); fids.add(x["id"])
            assert x["ref"] is None or x["ref"] in ids, (pid, x["id"], "illustration box opens an unknown component", x["ref"])
            if x["t"] != "actor": assert x["tone"] in FIG_TONES, (pid, x["id"], "unknown tone", x["tone"])
            if x["t"] == "box" and x["tone"] != "more": assert x["d"], (pid, x["id"], "illustration box needs a description")
            for s in x["src"]: assert s in src, (pid, x["id"], "unknown source", s)
            assert all(len(c) <= 26 for c in x["chips"]), (pid, x["id"], "illustration chip longer than 26 characters")
            for r in x.get("rows", []):
                assert r, (pid, x["id"], "empty row")
                for y in r: fcheck(y)
        for z in f["zones"]:
            assert z["tone"] in ZONE_TONES, (pid, z["n"], z["tone"])
            for x in [z["actor"], z["aside"]] + z["base"] + [y for r in z["rows"] for y in r]:
                if x: fcheck(x)
assert any(p.get("flagship") for p in PRODUCTS), "a flagship product is required"

# ------------------------------------------------------------------ sources each product uses
def used_src(p):
    u = []
    def add(k):
        if k and k not in u: u.append(k)
    def walk(c):
        for k in c["src"]: add(k)
        for k in c["k"]: walk(k)
    for cs in p["layers"].values():
        for c in cs: walk(c)
    for d in p["deploy"]:
        for k in d["src"]: add(k)
    for _, _, k in p["facts"]: add(k)
    for t in p["topo"]:
        for k in t["src"]: add(k)
    for _, _, k in p["sec"]: add(k)
    for k in p.get("xsrc", []): add(k)
    for k in (p.get("fig") or {}).get("src", []): add(k)
    return u
for p in PRODUCTS:
    keep = used_src(p)
    for k in keep: assert k in p["src"], (p["id"], k)
    p["src"] = {k: p["src"][k] for k in keep}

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
    "lanes": [{"id": a, "n": b} for a, b in REF_LANES],
    "kinds": LINK_KINDS,
    "secd": SEC_DOMAINS,
    "wb": {k: v[1] for k, v in NODES.items()},
}
DATA_JSON = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")

# ------------------------------------------------------------------ static parts
# Reuse the Carbon tokens, masthead, tabs, chips and buttons of the Architecture Whiteboard.
BASE = (ROOT / "src" / "customers" / "cust.css").read_text(encoding="utf-8").split("/* the whiteboard */")[0] + (ROOT / "src" / "wayfinding.css").read_text(encoding="utf-8")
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
FAMC = {"Asset operations": "#2f7d3a", "AI and agents": "#6a3d9a", "Automation and decisions": "#8a6a12", "Build, operate and FinOps": "#c45a12",
        "Integration and events": "#0b7a75", "Data": "#2a66b0", "Platform": "#a32424", "Storage": "#a32424", "Security and sovereignty": "#3f5466", "Systems": "#6b7785"}
for f, _ in runs: assert f in FAMC, f
tiles = "".join(f'<div class="pfam" style="--fc:{FAMC[f]}"><p class="pfh">{esc(f)}</p><div class="ptiles">{"".join(tile(p) for p in ps)}</div></div>' for f, ps in runs)
kind_legend = "".join(f'<li class="k-{k}"><i></i>{esc(v)}</li>' for k, v in LINK_KINDS.items())
owner_legend = "".join(f'<li><i style="--oc:{c}"></i>{esc(n)}</li>' for k, (n, c) in OWNERS.items())
n_comp = sum(count(v) for p in PRODUCTS for v in p["layers"].values())

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Product Architectures</title>
<meta name="description" content="Technical architecture of the IBM products on the Architecture Whiteboard, from the user down to the hardware, with drill-down into every component, deployment options and request paths. Maximo Application Suite 9.2 first.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=IBM+Plex+Mono:wght@400&family=IBM+Plex+Sans:wght@300;400;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head><body>
<header class="masthead"><div class="mh"><a class="brand" href="index.html"><b>IBM</b><span>Automation, data and AI</span></a>
<nav aria-label="Pages"><a href="index.html">Architecture Whiteboard</a><a href="products.html" aria-current="page">Product Architectures</a><a href="designer.html">Design your own</a><a href="aiom.html">AI Operating Model</a><a href="ecosystem.html">IBM &amp; Ecosystem</a></nav></div></header>

<section class="hero ph" id="top"><div class="grid">
<p class="eyebrow">{len(PRODUCTS)} products, {n_comp} components</p>
<h1>See how each IBM product is built, from the user down to the hardware</h1>
<p class="lead">Pick a product. Start with its reference architecture: control and data planes, every connection and the key design decisions. Then drill through eight layers, from the people and systems that use it to the processors it runs on, down to the pods, data stores and nodes. Each product also has its deployment topologies with high availability and disaster recovery, its security controls, every interface and how it is operated.</p>
<div class="pfams" id="ptiles" role="group" aria-label="Products">{tiles}</div>
<p class="disc">Versions and component names are taken from IBM, Red Hat and Confluent documentation, release catalogs and announcements, checked on {CHECKED}. Each component links to its sources. Sizing figures are starting points only; final sizing comes from IBM technical specialists.</p>
</div></section>

<section class="psec" id="product" aria-labelledby="pname"><div class="grid">
<div class="phead"><div><p class="eyebrow" id="pfam"></p><h2 id="pname"></h2><p class="pver" id="pver"></p><p class="ssum" id="psum"></p><p class="pwb" id="pwb"></p></div>
<dl class="facts" id="pfacts"></dl></div>
<div class="tabs ptabs" role="tablist" aria-label="View" id="tabbar">
<button type="button" role="tab" class="tab" id="tab-fig" aria-selected="false" aria-controls="v-fig" hidden>Overview</button>
<button type="button" role="tab" class="tab" id="tab-ref" aria-selected="true" aria-controls="v-ref">Reference architecture</button>
<button type="button" role="tab" class="tab" id="tab-stack" aria-selected="false" aria-controls="v-stack">Architecture stack</button>
<button type="button" role="tab" class="tab" id="tab-res" aria-selected="false" aria-controls="v-res">Topology and resilience</button>
<button type="button" role="tab" class="tab" id="tab-sec" aria-selected="false" aria-controls="v-sec">Security</button>
<button type="button" role="tab" class="tab" id="tab-int" aria-selected="false" aria-controls="v-int">Interfaces</button>
<button type="button" role="tab" class="tab" id="tab-deploy" aria-selected="false" aria-controls="v-deploy">Deployment options</button>
<button type="button" role="tab" class="tab" id="tab-ops" aria-selected="false" aria-controls="v-ops">Operations</button>
<button type="button" role="tab" class="tab" id="tab-src" aria-selected="false" aria-controls="v-src">Sources</button></div>

<div id="v-fig" role="tabpanel" aria-labelledby="tab-fig" hidden>
<div class="fighead"><p class="intro">The product drawn in the style of IBM's own overview figures (Sovereign Core is redrawn from its Figure 1): which zone each part sits in, who works where, what the product boundary holds and what it runs on. Select any box to see what it does and the parts it holds, then open it in the architecture stack.</p></div>
<figure class="figw"><div class="fig" id="fig"></div><figcaption class="figcap" id="figcap"></figcaption></figure>
<h3 class="h3s">Every part of the illustration</h3>
<ol class="figparts" id="figparts"></ol>
</div>

<div id="v-ref" role="tabpanel" aria-labelledby="tab-ref">
<div class="refhead"><p class="intro">The product as an architect draws it: who uses it, how requests enter, what controls it, what does the work and where state is kept. Numbered connections match the flow table below. Hover a box to trace its connections; select a box to open it in the architecture stack.</p>
<ul class="klegend">{kind_legend}</ul></div>
<div class="refsvg" id="refsvg"></div>
<div class="planes" id="planes"></div>
<div class="refcols"><div><h3 class="h3s">Connections</h3><div class="twrap"><table class="flows" id="flows"></table></div></div>
<div><h3 class="h3s">Key design decisions</h3><div class="decs" id="decs"></div><p class="note">Design decisions are professional judgement for a typical enterprise estate, not product requirements. Confirm them against the client's constraints.</p></div></div>
</div>

<div id="v-stack" role="tabpanel" aria-labelledby="tab-stack" hidden>
<div class="tools"><div class="srch"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M15 14.3 10.7 10A5.5 5.5 0 1 0 10 10.7l4.3 4.3zM2 6.5A4.5 4.5 0 1 1 6.5 11 4.5 4.5 0 0 1 2 6.5z"/></svg><input id="q" type="search" placeholder="Find a component, pod or data store" aria-label="Find a component"></div>
<div class="chipset"><span class="lbl" id="tr-l">Follow a request</span><div class="chips" id="trchips" role="group" aria-labelledby="tr-l"></div></div></div>
<div class="trbar" id="trbar" hidden></div>
<div class="stackwrap"><div class="stack" id="stack"></div>
<aside class="drill" id="drill" aria-live="polite"></aside></div>
<ul class="notes" id="pnotes"></ul>
</div>

<div id="v-res" role="tabpanel" aria-labelledby="tab-res" hidden>
<p class="intro">Recommended deployment topologies, from a single site to multi-region, with how each layer stays available and how it is recovered. Recovery time (RTO) and recovery point (RPO) objectives are typical design targets for the topology, not product guarantees.</p>
<div class="topos" id="topo"></div>
<h3 class="h3s">High availability, backup and disaster recovery by component</h3>
<div class="twrap"><table class="grid4" id="ha"></table></div>
</div>

<div id="v-sec" role="tabpanel" aria-labelledby="tab-sec" hidden>
<p class="intro">Security architecture by control domain: how people, services and agents are identified, how traffic is protected, how data and keys are handled, and what is recorded for audit.</p>
<div class="secg" id="sec"></div>
</div>

<div id="v-int" role="tabpanel" aria-labelledby="tab-int" hidden>
<p class="intro">Every interface into and out of the product: who it talks to, over which protocol, how the caller is authenticated and why.</p>
<div class="twrap"><table class="grid4 ints" id="ints"></table></div>
</div>

<div id="v-ops" role="tabpanel" aria-labelledby="tab-ops" hidden>
<p class="intro">Day-two operations: install and upgrade, scaling, observability, backup and sizing inputs.</p>
<div class="opg" id="ops"></div>
</div>

<div id="v-deploy" role="tabpanel" aria-labelledby="tab-deploy" hidden>
<p class="intro">Each row is a way to install the product. The coloured cells show who runs each layer, from the users at the top to the hardware at the bottom. Select a row for details.</p>
<ul class="olegend">{owner_legend}</ul>
<div class="dwrap"><table class="dm" id="dm"></table></div>
<div class="ddet" id="ddet" aria-live="polite"></div>
</div>

<div id="v-src" role="tabpanel" aria-labelledby="tab-src" hidden>
<ol class="srcl" id="srcl"></ol>
<p class="note">Sources were checked on {CHECKED}. Product capabilities, versions and packaging change often; confirm them on IBM documentation before quoting them to a client.</p>
</div>
</div></section>

<script type="application/json" id="pdata">{DATA_JSON}</script>
<script>{JS}</script>
</body></html>
"""
OUT.write_text(gate(page), encoding="utf-8")
print("wrote", OUT, len(page), "bytes,", len(PRODUCTS), "products,", n_comp, "components")
