#!/usr/bin/env python3
"""Builds designer.html, the Design your own tab: a canvas with the Architecture Whiteboard's
building blocks that explains each connection from the use cases, warns about the ones to avoid,
knows where each block runs, reviews the design and exports it.

Usage: python3 src/designer/dz_build.py
Reads the whiteboard model, the customer profiles and the product architectures; changes none of them.
"""
import html, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE.parent / "customers"))
sys.path.insert(0, str(HERE.parent / "products"))
from cust_model import LAYERS, IBM_LAYERS, NODES, PSRC, HEROES  # noqa: E402
from cust_content import CUSTOMERS  # noqa: E402
from cust_story import STORY, LABELS  # noqa: E402
from prod_catalog import PRODUCTS, FAMILIES, node_products  # noqa: E402
from prod_common import REF_LANES, LINK_KINDS  # noqa: E402
import dz_rules as R  # noqa: E402
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from gate import gate  # noqa: E402  password prompt on every page

OUT = ROOT / "designer.html"
esc = lambda s: html.escape(s, quote=True)
gen = lambda n: "sys" if n.startswith("sy") else "chan" if n.startswith("ch") else n
LNAME = {l[0]: l[1] for l in LAYERS}
LSHORT = {l[0]: l[2] for l in LAYERS}

# ------------------------------------------------------------------ catalogue
PROD = node_products()
PBY = {p["id"]: p for p in PRODUCTS}
CLOUD_KINDS, SELF_KINDS = {"saas", "managed"}, {"onprem", "cust-cloud", "z", "power"}


def runs_of(nid):
    if nid in R.RUNS:
        r = R.RUNS[nid]
        return dict(runs=r["runs"], text=r["text"], src=[list(r["src"])], alt=r.get("alt", ""))
    opts = [d for pid, _ in PROD.get(nid, []) for d in PBY[pid]["deploy"] if d["st"] in ("yes", "partial")]
    kinds = {d["kind"] for d in opts}
    cloud, own = bool(kinds & CLOUD_KINDS), bool(kinds & SELF_KINDS)
    runs = "both" if cloud and own else "cloud" if cloud else "self"
    names = []
    for d in opts:
        if d["n"] not in names: names.append(d["n"])
    return dict(runs=runs, text="; ".join(names) + ".", src=[], alt="")


cat = []
for nid, (l, t, s, d, sk) in NODES.items():
    cat.append(dict(id=nid, l=l, t=t, s=s, d=d, src=list(PSRC[sk]), prod=[list(p) for p in PROD.get(nid, [])],
                    run=runs_of(nid), hero=nid in HEROES))
cat.append(dict(id="sys", l="sy", t="Customer system", s="system of record, not IBM", d="A system the customer runs today, such as an ERP, an operations system, equipment or a partner platform. It stays the system of record.", src=[], prod=[], run=dict(runs="any", text="", src=[], alt=""), hero=False))
cat.append(dict(id="chan", l="ch", t="People and channels", s="customers, partners, staff", d="Who the work is for: customers, partners, authorities or staff, and the apps, portals and devices they use.", src=[], prod=[], run=dict(runs="any", text="", src=[], alt=""), hero=False))
CAT = {c["id"]: c for c in cat}

# ------------------------------------------------------------------ connections from the use cases
conn = {}


def add(a, b, kind, cust, u, label, story):
    key = f"{a}>{b}"
    e = conn.setdefault(key, dict(a=a, b=b, k=kind, uses=[]))
    if kind == "data": e["k"] = "data"
    if not any(x[0] == u["id"] for x in e["uses"]):
        e["uses"].append([u["id"], u["name"], cust["name"], label, story])


for c in CUSTOMERS:
    for u in c["ucs"]:
        st = u["steps"]
        for i in range(len(st)):
            for f in u.get("fr", {}).get(i, [i - 1] if i else []):
                a, b = gen(st[f][0]), gen(st[i][0])
                if a != b: add(a, b, "data", c, u, LABELS[u["id"]][i], STORY[u["id"]]["steps"][i])
        for i, cl in u.get("ctl", {}).items():
            for a, b, lab, story in cl: add(gen(a), gen(b), "ctl", c, u, lab, story)
for e in conn.values():
    assert e["a"] in CAT and e["b"] in CAT, (e["a"], e["b"])

# ------------------------------------------------------------------ checks on the rules
for k, L in R.DEPS.items():
    assert k in CAT, ("DEPS block", k)
    for o, lvl, why in L:
        assert lvl in ("need", "want") and why, (k, o)
        for x in o.split("|"): assert x in CAT, ("DEPS target", k, x)
avoid = []
for a, b, why, route, *inst in R.AVOID:
    assert a in CAT and b in CAT and why, (a, b)
    for x in route: assert x in CAT, ("AVOID route", a, b, x)
    used = f"{a}>{b}" in conn
    inst = list(inst[0]) if inst else None
    if inst: assert inst[0] in CAT and inst[1] in CAT and f"{inst[0]}>{inst[1]}" in conn, ("AVOID instead", a, b)
    # a pair some use case relies on is a caution, never a hard "avoid"
    avoid.append(dict(a=a, b=b, why=why, route=route, inst=inst, lvl="caution" if used else "avoid"))
for k in R.RUNS: assert k in NODES, ("RUNS block", k)
for c in cat: assert c["run"]["runs"] in ("both", "cloud", "self", "any"), c["id"]
assert set(HEROES) <= set(NODES)

# ------------------------------------------------------------------ starting points
GEN_T = {"sys": None, "chan": None}
starts = []
for c in CUSTOMERS:
    ucs = []
    for u in c["ucs"]:
        st = u["steps"]
        steps = [dict(n=n, t=t, g=gen(n)) for n, t, _ in st]
        ucs.append(dict(id=u["id"], name=u["name"], q=u["q"], outcome=u["outcome"], steps=steps,
                        p=[u.get("fr", {}).get(i, [i - 1] if i else []) for i in range(len(st))],
                        lab=LABELS[u["id"]], ctl={str(k): [list(x) for x in v] for k, v in u.get("ctl", {}).items()}))
    starts.append(dict(id=c["id"], name=c["name"], industry=c["industry"], accent=c["accent"], theme=c["theme"],
                       ch={k: list(v) for k, v in c["ch"].items()}, sy={k: [v[0], v[1]] for k, v in c["sy"].items()},
                       pillars=[dict(t=p["t"], n=p["n"]) for p in c["pillars"]], lead=c.get("lead"), inuse=list(c.get("inuse", {})), ucs=ucs))

# ------------------------------------------------------------------ detailed product architectures
# Reused from Product Architectures (prod_catalog, built from the deep_*.py reference architectures):
# the lane diagram, its numbered links, the planes and the design decisions, plus each box's
# component from the architecture stack with two levels of its parts, so the designer can lay a
# product out on the grid and break a box down further. Nothing is copied by hand.
def _find(cs, cid):
    for c in cs:
        if c["id"] == cid: return c
        f = _find(c["k"], cid)
        if f: return f


def _trim(c, depth):
    o = dict(id=c["id"], n=c["n"], s=c["s"], d=c["d"])
    if c.get("v"): o["v"] = c["v"]
    if c["k"] and depth: o["k"] = [_trim(k, depth - 1) for k in c["k"]]
    elif c["k"]: o["more"] = len(c["k"])
    return o


prods = []
for p in PRODUCTS:
    comp = {}
    for n in p["ref"]["nodes"]:
        if n["ref"]:
            c = next((f for cs in p["layers"].values() if (f := _find(cs, n["ref"]))), None)
            assert c, (p["id"], "reference box names an unknown component", n["ref"])
            comp[n["ref"]] = _trim(c, 2)
    ids = {n["id"] for n in p["ref"]["nodes"]}
    for l in p["ref"]["links"]:
        assert l["a"] in ids and l["b"] in ids and l["k"] in LINK_KINDS, (p["id"], "reference link", l)
    for b in p["wb"]: assert b in CAT, (p["id"], "whiteboard block", b)
    prods.append(dict(id=p["id"], n=p["name"], sh=p["short"], f=p["family"], v=p["version"], sum=p["summary"],
                      wb=p["wb"], nodes=[dict(id=n["id"], lane=n["lane"], col=n["col"], n=n["n"], s=n["s"], ref=n["ref"]) for n in p["ref"]["nodes"]],
                      links=[[l["a"], l["b"], l["t"], l["k"]] for l in p["ref"]["links"]],
                      planes=[list(x) for x in p["planes"]], dec=[list(x) for x in p["dec"]], comp=comp))
for c in cat:
    for pid, _ in c["prod"]: assert any(x["id"] == pid for x in prods), (c["id"], pid)

data = dict(layers=[[l[0], l[1], l[2]] for l in LAYERS if l[0] != "st"], ibm=IBM_LAYERS, cat=cat, conn=list(conn.values()),
            avoid=avoid, deps=R.DEPS, heroes=HEROES, starts=starts,
            prods=prods, fams=FAMILIES, lanes=[list(l) for l in REF_LANES], kinds=LINK_KINDS)
DATA_JSON = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")

# ------------------------------------------------------------------ page
BASE = (ROOT / "src" / "customers" / "cust.css").read_text(encoding="utf-8").split("/* the whiteboard */")[0] + (ROOT / "src" / "wayfinding.css").read_text(encoding="utf-8")
CSS = BASE + (HERE / "dz.css").read_text(encoding="utf-8")
JS = (HERE / "dz.js").read_text(encoding="utf-8")
n_conn = sum(1 for e in conn.values())
n_uc = sum(len(c["ucs"]) for c in CUSTOMERS)
ICON = {
    "undo": '<path d="M3.5 6H11a3.5 3.5 0 0 1 0 7H8v-1h3a2.5 2.5 0 0 0 0-5H3.5l2.2 2.1-.7.7L1.6 6.5 5 3.2l.7.7z"/>',
    "redo": '<path d="M12.5 6H5a3.5 3.5 0 0 0 0 7h3v-1H5a2.5 2.5 0 0 1 0-5h7.5l-2.2 2.1.7.7 3.4-3.3L11 3.2l-.7.7z"/>',
    "del": '<path d="M6 6h1v6H6zm3 0h1v6H9z"/><path d="M2 3v1h1v10a1 1 0 0 0 1 1h8a1 1 0 0 0 1-1V4h1V3zm2 11V4h8v10zM6 1h4v1H6z"/>',
    "link": '<path d="M9.5 3.5a2.5 2.5 0 0 1 3.5 3.5l-2.5 2.5-.7-.7L12.3 6.3a1.5 1.5 0 0 0-2.1-2.1L7.7 6.7 7 6zM6.5 12.5A2.5 2.5 0 0 1 3 9l2.5-2.5.7.7L3.7 9.7a1.5 1.5 0 0 0 2.1 2.1L8.3 9.3l.7.7zM5.6 9.7l4-4 .7.7-4 4z"/>',
    "full": '<path d="M2 2h4v1H3v3H2zm8 0h4v4h-1V3h-3zM2 10h1v3h3v1H2zm11 0h1v4h-4v-1h3z"/>',
    "dl": '<path d="M13 7l-.7-.7L8.5 10.1V1h-1v9.1L3.7 6.3 3 7l5 5zM13 12v2H3v-2H2v2a1 1 0 0 0 1 1h10a1 1 0 0 0 1-1v-2z"/>',
}
ic = lambda k: f'<svg class="ic" viewBox="0 0 16 16" aria-hidden="true">{ICON[k]}</svg>'
start_tiles = "".join(
    f'<button type="button" class="dzst-c" data-c="{esc(c["id"])}" style="--cc:{c["accent"]}"><span class="ci">{esc(c["industry"])}</span>'
    f'<span class="cn">{esc(c["name"])}</span><span class="cm">{len(c["pillars"])} pillars · {len(c["ucs"])} use cases</span></button>' for c in CUSTOMERS)

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Design your own</title>
<meta name="description" content="Design your own IBM automation, data and AI architecture with the Architecture Whiteboard's building blocks. Every connection is checked against the use cases, with where each block runs, a design review and exports to draw.io, SVG, PNG and a decision record.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=IBM+Plex+Mono:wght@400&family=IBM+Plex+Sans:wght@300;400;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head><body>
<header class="masthead"><div class="mh"><a class="brand" href="index.html"><b>IBM</b><span>Automation, data and AI</span></a>
<nav aria-label="Pages"><a href="index.html">Architecture Whiteboard</a><a href="products.html">Product Architectures</a><a href="designer.html" aria-current="page">Design your own</a><a href="aiom.html">AI Operating Model</a><a href="ecosystem.html">IBM &amp; Ecosystem</a></nav></div></header>

<section class="hero dzh" id="top"><div class="grid">
<p class="eyebrow">{len(NODES)} building blocks, {n_conn} connections from {n_uc} use cases, {len(prods)} detailed product architectures</p>
<h1>Design your own architecture, one block at a time</h1>
<p class="lead">Add the same building blocks the whiteboard uses and connect them. Draw the flow with decisions, loops and parallel paths, and see any product's detailed architecture laid out on the grid when you add it. Each connection is checked against the use cases: you see what it carries, which use cases rely on it, and which route works when a connection is one to avoid. Pick where it runs, read the review, then export it.</p>
</div></section>

<section class="dzsec" id="designer" aria-label="Designer"><div class="grid">
<div class="dzbar" role="toolbar" aria-label="Design">
<input id="dztitle" class="dzin" type="text" placeholder="Untitled design" aria-label="Design title" maxlength="80">
<button type="button" class="bx tertiary sm" id="dznew" title="Start again on a blank canvas">Blank canvas</button>
<button type="button" class="bx tertiary sm" id="dzfrom" title="Load a customer profile or one of its use cases">From a customer</button>
<label class="bx tertiary sm dzfile">Open file<input type="file" id="dzopen" accept=".json,application/json" hidden></label>
<span class="dzsep" aria-hidden="true"></span>
<button type="button" class="bx ghost sm dzic" id="dzundo" aria-label="Undo" title="Undo (Ctrl+Z)" disabled>{ic("undo")}</button>
<button type="button" class="bx ghost sm dzic" id="dzredo" aria-label="Redo" title="Redo (Ctrl+Y)" disabled>{ic("redo")}</button>
<button type="button" class="bx ghost sm dzic" id="dzdel" aria-label="Delete" title="Delete (Del)" disabled>{ic("del")}</button>
<button type="button" class="bx ghost sm" id="dzconn" aria-pressed="false">Connect</button>
<button type="button" class="bx ghost sm" id="dzarr" title="Arrange the blocks in their layers">Arrange</button>
<span class="dzsep" aria-hidden="true"></span>
<label class="dzrl" for="dzrun">Where it runs</label>
<select id="dzrun" class="dzsel"><option value="any">Not decided</option><option value="cloud">Managed cloud</option><option value="self">Self-managed</option><option value="country">In-country</option></select>
<span class="dzgrow"></span>
<button type="button" class="bx ghost sm" id="dzside" aria-pressed="true" title="Show or hide the guide and review panel">Guide panel</button>
<button type="button" class="bx ghost sm dzic" id="dzfs" aria-pressed="false" aria-label="Full screen" title="Full screen (F)">{ic("full")}<span class="lbl sr">Full screen</span></button>
<button type="button" class="bx tertiary sm" id="dzshare">Share link{ic("link")}</button>
<div class="dzexp"><button type="button" class="bx primary sm" id="dzx" aria-expanded="false" aria-controls="dzxm">Export{ic("dl")}</button>
<ul class="dzxm" id="dzxm" role="menu" hidden>
<li><button type="button" role="menuitem" data-x="md">Decision record (Markdown)</button></li>
<li><button type="button" role="menuitem" data-x="drawio">draw.io diagram</button></li>
<li><button type="button" role="menuitem" data-x="svg">SVG picture</button></li>
<li><button type="button" role="menuitem" data-x="png">PNG picture</button></li>
<li><button type="button" role="menuitem" data-x="json">Design file, to open again</button></li></ul></div>
</div>
<p class="dzmsg" id="dzmsg" aria-live="polite"></p>

<div class="dzwork">
<aside class="dzpal" aria-label="Building blocks">
<div class="srch"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M15 14.3 10.7 10A5.5 5.5 0 1 0 10 10.7l4.3 4.3zM2 6.5A4.5 4.5 0 1 1 6.5 11 4.5 4.5 0 0 1 2 6.5z"/></svg><input id="dzq" type="search" placeholder="Find a building block" aria-label="Find a building block"></div>
<div id="dzlist"></div>
</aside>

<div class="dzcv" id="dzcv">
<svg id="dzsvg" class="dzsvg" role="application" aria-label="Design canvas. Drag blocks to move them; drag from a block's handle to another block to connect them." tabindex="0">
<defs id="dzdefs"></defs><g id="dzcam"><g id="dzbands"></g><g id="dzedges"></g><g id="dznodes"></g><g id="dzover"></g></g></svg>
<div class="dzempty" id="dzempty"><h2>Start with a blank canvas, or from a customer</h2>
<p><button type="button" class="bx primary" id="dzblankgo">Start with a blank canvas</button></p>
<p>Or begin from one of the four customer profiles: their full architecture or one use case, already connected. Or add a block from the list and build it up yourself: a product block brings its detailed architecture with it, and the flow tools add decisions and loops. The guide on the right explains every block and connection.</p>
<div class="dzst-g">{start_tiles}</div></div>
<p class="dzblank" id="dzblank" hidden>Blank canvas. Drag a building block, a flow tool or a product here, or click one in the list.</p>
<div class="dzzoom" role="group" aria-label="Zoom"><button type="button" class="bx ghost sm" id="dzzo" aria-label="Zoom out" title="Zoom out (−)">&minus;</button><button type="button" class="bx ghost sm dzpct" id="dzzpct" title="Zoom to 100% (1)">80%</button><button type="button" class="bx ghost sm" id="dzzi" aria-label="Zoom in" title="Zoom in (+)">+</button><button type="button" class="bx ghost sm" id="dzfit" title="Fit the design (0)">Fit</button></div>
<ul class="dzleg" aria-label="Legend"><li><i class="ld"></i>Data flow</li><li><i class="lc"></i>Control: governance, security, cost</li><li><i class="lr"></i>Replication</li><li><i class="lt"></i>Telemetry</li><li><i class="lf"></i>Flow</li><li><i class="lo"></i>Loop back</li><li><i class="la"></i>Connection to avoid</li><li><i class="ll"></i>Planned for later</li></ul>
</div>

<aside class="dzside" aria-label="Guide and review">
<div class="tabs" role="tablist" aria-label="Panel"><button type="button" role="tab" class="tab" id="tab-guide" aria-selected="true" aria-controls="pan-guide">Guide</button>
<button type="button" role="tab" class="tab" id="tab-review" aria-selected="false" aria-controls="pan-review">Review <span class="dzbadge" id="dzbadge"></span></button></div>
<div id="pan-guide" role="tabpanel" aria-labelledby="tab-guide" aria-live="polite"></div>
<div id="pan-review" role="tabpanel" aria-labelledby="tab-review" hidden></div>
</aside>
</div>
<p class="disc">Designs stay in this browser and in the files and links you make; nothing is uploaded. Connections come from the whiteboard's use cases, and where each block runs comes from the deployment options on Product Architectures, each linked to its sources. The guidance is architecture judgement for discussion, not an IBM statement of support.</p>
</div></section>

<div class="modal" id="dzdlg" role="dialog" aria-modal="true" aria-labelledby="dzdlgh" hidden><div class="mbox"><button type="button" class="mclose" aria-label="Close"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M12 4.7 11.3 4 8 7.3 4.7 4 4 4.7 7.3 8 4 11.3l.7.7L8 8.7l3.3 3.3.7-.7L8.7 8z"/></svg></button><div class="mbody" id="dzdlgb"></div></div></div>

<script type="application/json" id="dzdata">{DATA_JSON}</script>
<script>{JS}</script>
</body></html>
"""
OUT.write_text(gate(page), encoding="utf-8")
print("wrote", OUT, len(page), "bytes,", len(cat), "blocks,", n_conn, "connections,", len(avoid), "to avoid")
