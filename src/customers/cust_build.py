#!/usr/bin/env python3
"""Builds index.html (the site landing page, also written as customers.html for old links): the shared IBM automation, data and AI architecture read
through the strategies of four generic customer profiles, drawn as a whiteboard session and
explorable afterwards, styled with the IBM Carbon Design System.

Usage: python3 src/customers/cust_build.py
"""
import html, json, pathlib
from cust_model import LAYERS, IBM_LAYERS, NODES, PSRC, SESSION, HEROES
from cust_content import CUSTOMERS, CHECKED
from cust_links import LINKS
from cust_deep import DEEP
from cust_story import STORY, LABELS, PLABELS
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "products"))
from prod_catalog import node_products  # each block links to its product architecture
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from gate import gate  # noqa: E402  password prompt on every page

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent.parent / "index.html"
OLD = HERE.parent.parent / "customers.html"  # same page, so earlier links keep working
esc = lambda s: html.escape(s, quote=True)

# ------------------------------------------------------------------ layout
W = 1400
LX = 196            # left edge of node area
RX = W - 16         # right edge
BAND_H, GAP, TOP = 86, 10, 12
NODE_H, PADY = 64, 11
ROWS = {
    "st": ["st1", "st2", "st3", "st4", "st5"],
    "ch": ["ch1", "ch2", "ch3", "ch4"],
    "ai": ["ai_orch", "ai_rhai", "ai_gov"],
    "au": ["au_flow", "au_odm", "au_opt"],
    "mx": ["mx_manage", "mx_monitor", "mx_predict", "mx_mvi", "mx_ai"],
    "in": ["in_cf", "in_ctx", "in_cp4i", "in_b2b"],
    "da": ["da_int", "da_wxd", "da_intel", "da_mdm", "da_cc", "da_esg"],
    "op": ["op_bob", "op_concert", "au_it", "op_apptio", "op_cloud", "op_kube"],
    "pl": ["pl_ocp", "pl_fusion", "pl_scale", "pl_vault", "pl_sec", "pl_sov", "pl_id"],
    "sy": ["sy1", "sy2", "sy3", "sy4", "sy5"],
}
def row_geo(lid, ids, y):
    k, gap = len(ids), 14
    w = (RX - LX - (k - 1) * gap) / k
    return {i: dict(x=round(LX + j * (w + gap), 1), y=y + PADY, w=round(w, 1), h=NODE_H, l=lid) for j, i in enumerate(ids)}

GEO, band_y = {}, {}
for r, (lid, *_rest) in enumerate(LAYERS):
    y = TOP + r * (BAND_H + GAP)
    band_y[lid] = y
    GEO.update(row_geo(lid, ROWS[lid], y))
# sticky note positions for customers with four pillars
GEO_ST4 = row_geo("st", ROWS["st"][:4], band_y["st"])
H = TOP + len(LAYERS) * (BAND_H + GAP) + 4

# ------------------------------------------------------------------ checks
for i in NODES: assert i in GEO, ("node without position", i)
for i in NODES: assert i in DEEP and all(k in DEEP[i] for k in ("ins", "parts", "outs", "run", "api", "sec", "ops")), ("deep dive missing", i)
assert set(DEEP) <= set(NODES), set(DEEP) - set(NODES)
for i, d in DEEP.items():
    for _, _, sk in d.get("news", []): assert sk in PSRC, (i, sk)
    for _, sk in d.get("dev", []): assert sk in PSRC, (i, sk)
assert set(LABELS) == set(STORY), "LABELS and STORY differ"
assert all(len(l) <= 28 for v in LABELS.values() for l in v), "board label longer than 28 characters"
assert set(STORY) == {u["id"] for c in CUSTOMERS for u in c["ucs"]}, "STORY and use cases differ"
assert set(LINKS) == {u["id"] for c in CUSTOMERS for u in c["ucs"]}, "LINKS and use cases differ"
for s in SESSION: assert s["l"] in band_y or s["l"] in ("trace", "walk"), s["l"]
assert [s["l"] for s in SESSION if s["l"] in band_y] and all(l in [s["l"] for s in SESSION] for l in band_y), "every layer must be drawn in the session"
for c in CUSTOMERS:
    cid = c["id"]
    assert 4 <= len(c["pillars"]) <= 5, (cid, "needs four or five pillars for the sticky notes")
    for k in ("ch1", "ch2", "ch3", "ch4"): assert k in c["ch"], (cid, k)
    for k in ("sy1", "sy2", "sy3", "sy4", "sy5"):
        t, s, st, src = c["sy"][k]
        assert st in ("stated", "typical"), (cid, k)
        assert (st == "stated") == (src is not None), (cid, k, "stated systems need a source")
        if src: assert src in c["src"], (cid, k, src)
    for _, _, sk in c["stats"]: assert sk is None or sk in c["src"], (cid, sk)
    pids = {p["id"] for p in c["pillars"]}
    for p in c["pillars"]:
        assert set(PLABELS[cid][p["id"]]) == set(p["n"]), (cid, p["id"], "needs one board label per block of the pillar")
        assert all(len(l) <= 26 for l in PLABELS[cid][p["id"]].values()), (cid, p["id"], "pillar label longer than 26 characters")
        for s in p["src"]: assert s in c["src"], (cid, p["id"], s)
        for n in p["n"]: assert n in NODES, (cid, p["id"], n)
    for n in c["roles"]: assert n in NODES, (cid, "role", n)
    for u in c["ucs"]:
        for p in u["pillars"]: assert p in pids, (u["id"], p)
        for st in u["steps"]: assert st[0] in GEO and not st[0].startswith("st"), (u["id"], st[0])
        assert u["id"] in LINKS and len(LINKS[u["id"]]) == len(u["steps"]), (u["id"], "needs one link detail per step")
        assert len(STORY[u["id"]]["steps"]) == len(u["steps"]) and STORY[u["id"]]["intro"], (u["id"], "needs an intro and one story line per step")
        assert len(LABELS[u["id"]]) == len(u["steps"]), (u["id"], "needs one board label per step")
        for k, fr in u.get("fr", {}).items():
            assert 0 < k < len(u["steps"]) and all(0 <= f < k for f in fr), (u["id"], "fr", k, fr)
        for k, cl in u.get("ctl", {}).items():
            assert 0 <= k < len(u["steps"]), (u["id"], "ctl step", k)
            for a, b, lab, st in cl:
                assert a in GEO and b in GEO and a != b and lab and st and len(lab) <= 28, (u["id"], "ctl", a, b, lab)
                assert a not in [x[0] for x in u.get("svc", [])], (u["id"], "ctl node also in svc", a)
        for n, t in u.get("svc", []):
            assert n in NODES and t and n not in [st[0] for st in u["steps"]], (u["id"], "svc", n)
    for h in HEROES:
        assert any(h in p["n"] for p in c["pillars"]), (cid, "hero product missing from every pillar", h)
    if c.get("lead"): assert c["lead"] in IBM_LAYERS, (cid, c["lead"])
    for n, note in c.get("inuse", {}).items(): assert n in NODES and isinstance(note, str), (cid, n)
    for _, _, srcs, _ in c["coexist"]:
        for s in srcs: assert s in c["src"], (cid, "coexist", s)

# ------------------------------------------------------------------ svg
LAYER_LABEL = {l[0]: l[1] for l in LAYERS}

def wrap2(s, n):
    if len(s) <= n: return [s]
    words, a = s.split(), ""
    for k, wd in enumerate(words):
        if len((a + " " + wd).strip()) > n:
            return [a.strip(), " ".join(words[k:])]
        a += " " + wd
    return [s]

def svg():
    o = [f'<svg id="arch" class="arch" viewBox="0 0 {W} {H}" role="group" aria-labelledby="archcap">',
         '<defs><filter id="lift" x="-10%" y="-10%" width="120%" height="140%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".18"/></filter>'
         '<marker id="mh" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#d02670"/></marker></defs>']
    for lid, label, short, key in LAYERS:
        y = band_y[lid]
        kind = "IBM" if lid in IBM_LAYERS else {"sy": "THEIRS", "st": "THEIRS", "ch": "PEOPLE"}[lid]
        o.append(f'<g class="band b-{key}" data-l="{lid}"><rect class="bandbg" x="6" y="{y}" width="{W-12}" height="{BAND_H}"/>'
                 f'<rect class="bandbar" x="6" y="{y}" width="4" height="{BAND_H}"/>')
        lines = wrap2(label, 18)
        ty = y + BAND_H / 2 - (len(lines) - 1) * 9 + 8
        for k, ln in enumerate(lines):
            o.append(f'<text class="bl" x="24" y="{ty + k*18:.0f}">{esc(ln)}</text>')
        o.append(f'<text class="bk" x="24" y="{y+20}">{kind}</text></g>')
    o.append('<g id="flows"></g>')
    for i, g in GEO.items():
        x, y, w, h, l = g["x"], g["y"], g["w"], g["h"], g["l"]
        if l == "st":
            o.append(f'<g class="nd sticky" data-id="{i}" data-l="st" tabindex="0" role="button">'
                     f'<rect class="nb" x="{x}" y="{y}" width="{w}" height="{h}" filter="url(#lift)"/>'
                     f'<text class="snum" x="{x+12}" y="{y+19}"></text>'
                     f'<text class="nt" x="{x+12}" y="{y+38}" data-w="{w-24}"></text>'
                     f'<text class="nsub" x="{x+12}" y="{y+55}" data-w="{w-24}"></text></g>')
            continue
        t, s = (NODES[i][1], NODES[i][2]) if i in NODES else ("", "")
        hb = (f'<g class="hb"><rect x="{x+w-48}" y="{y-7}" width="40" height="14" rx="7"/>'
              f'<text x="{x+w-28}" y="{y+3.5}" text-anchor="middle">HERO</text></g>') if i in HEROES else ''
        o.append(f'<g class="nd l-{l}" data-id="{i}" data-l="{l}" tabindex="0" role="button" aria-label="{esc(t or i)}">'
                 f'<rect class="nb" x="{x}" y="{y}" width="{w}" height="{h}" pathLength="1"/>'
                 f'<rect class="ns" x="{x}" y="{y}" width="4" height="{h}"/>'
                 f'<text class="nt" x="{x+16}" y="{y+22}" data-w="{w-30}">{esc(t)}</text>'
                 f'<text class="nsub" x="{x+16}" y="{y+39}" data-w="{w-30}">{esc(s)}</text>'
                 f'<text class="ntag" x="{x+16}" y="{y+55}" data-w="{w-30}"></text>'
                 f'{hb}'
                 f'<g class="bdg" transform="translate({x+40},{y})"><rect x="-30" y="-11" width="30" height="22" rx="11"/><text x="-15" y="4" text-anchor="middle"></text></g>'
                 '</g>')
    o.append('<g id="lbls" aria-hidden="true"></g></svg>')
    return "".join(o)

# ------------------------------------------------------------------ data for the script
def node_info(i):
    l, t, s, d, sk = NODES[i]
    return {"t": t, "s": s, "d": d, "l": l, "src": PSRC[sk]}

data = {
    "geo": GEO, "geoSt4": GEO_ST4,
    "nodes": {i: node_info(i) for i in NODES},
    "deep": DEEP,
    "prod": node_products(),
    "psrc": {k: {"t": a, "u": u} for k, (a, u) in PSRC.items()},
    "layers": [{"id": l[0], "name": l[1], "short": l[2]} for l in LAYERS],
    "ibm": IBM_LAYERS, "heroes": HEROES,
    "session": SESSION,
    "customers": [{
        "id": c["id"], "name": c["name"], "industry": c["industry"], "accent": c["accent"], "theme": c["theme"],
        "summary": c["summary"], "reading": c["reading"], "readingName": c["reading_name"],
        "stats": [{"v": v, "l": l, "s": s} for v, l, s in c["stats"]],
        "src": {k: {"t": t, "u": u, "d": d} for k, (t, u, d) in c["src"].items()},
        "pillars": [dict(p, b=PLABELS[c["id"]][p["id"]]) for p in c["pillars"]],
        "ch": {k: {"t": t, "s": s} for k, (t, s) in c["ch"].items()},
        "sy": {k: {"t": t, "s": s, "st": st, "src": src} for k, (t, s, st, src) in c["sy"].items()},
        "roles": c["roles"], "lead": c.get("lead"), "inuse": c.get("inuse", {}),
        "ucs": [dict(u, intro=STORY[u["id"]]["intro"], steps=[{"n": n, "t": t, "x": x, "f": f, "d": d, "v": v, "s": st, "b": b, "p": u.get("fr", {}).get(i, [i - 1] if i else []), "c": [list(x) for x in u.get("ctl", {}).get(i, [])]} for i, ((n, t, x), (f, d, v), st, b) in enumerate(zip(u["steps"], LINKS[u["id"]], STORY[u["id"]]["steps"], LABELS[u["id"]]))]) for u in c["ucs"]],
        "roadmap": [{"h": h, "items": it} for h, it in c["roadmap"]],
        "coexist": [{"who": a, "what": b, "src": s, "fit": f} for a, b, s, f in c["coexist"]],
    } for c in CUSTOMERS],
}
DATA_JSON = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")

# ------------------------------------------------------------------ static sections
CHECK = '<svg class="chk" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 1a7 7 0 1 0 0 14A7 7 0 0 0 8 1zm-1 10.2L4.3 8.5l.9-.9L7 9.4l3.8-3.8.9.9L7 11.2z"/></svg>'
cust_tiles = "".join(
    f'<button type="button" class="stile" data-c="{k}" aria-pressed="{str(k==0).lower()}">{CHECK}'
    f'<span class="ci">{esc(c["industry"])}</span><span class="cn">{esc(c["name"])}</span>'
    f'<span class="ct">{esc(c["theme"])}</span>'
    f'<span class="cm">{len(c["pillars"])} pillars · {len(c["ucs"])} use cases</span></button>'
    for k, c in enumerate(CUSTOMERS))

usage = {i: [sum(1 for u in c["ucs"] for st in u["steps"] if st[0] == i) + sum(1 for p in c["pillars"] if i in p["n"]) for c in CUSTOMERS] for i in NODES}
all4 = [i for i in NODES if all(v > 0 for v in usage[i])]
mx = max(max(v) for v in usage.values()) or 1
port_rows = []
for lid in IBM_LAYERS:
    port_rows.append(f'<tr class="pl-h"><th colspan="{len(CUSTOMERS)+1}" scope="colgroup"><span class="lk l-{lid}"></span>{esc(LAYER_LABEL[lid])}</th></tr>')
    for i in ROWS[lid]:
        cells = "".join(
            f'<td><span class="dot" style="--ac:{c["accent"]};--s:{(0.35 + 0.65 * v / mx) if v else 0:.2f}" '
            f'title="{esc(c["name"])}: {v} references"></span><span class="sr">{v}</span></td>'
            for c, v in zip(CUSTOMERS, usage[i]))
        port_rows.append(f'<tr><th scope="row">{esc(NODES[i][1])}</th>{cells}</tr>')
port_head = "".join(f'<th scope="col"><span class="sw" style="--ac:{c["accent"]}"></span>{esc(c["name"])}</th>' for c in CUSTOMERS)

src_blocks = []
for c in [c for c in CUSTOMERS if c["src"]]:
    items = "".join(f'<li><a href="{esc(u)}">{esc(t)}</a> <span class="dt">{esc(d)}</span></li>' for t, u, d in c["src"].values())
    src_blocks.append(f'<div class="sblk"><h3><span class="sw" style="--ac:{c["accent"]}"></span>{esc(c["name"])}</h3><ul>{items}</ul></div>')
seen, ibm_items = set(), []
for t, u in PSRC.values():
    if u in seen: continue
    seen.add(u); ibm_items.append(f'<li><a href="{esc(u)}">{esc(t)}</a></li>')
src_blocks.append(f'<div class="sblk"><h3>IBM, Red Hat, HashiCorp and Confluent</h3><ul>{"".join(ibm_items)}</ul></div>')

CSS = (HERE / "cust.css").read_text(encoding="utf-8")
JS = (HERE / "cust.js").read_text(encoding="utf-8")

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Architecture Whiteboard</title>
<meta name="description" content="IBM automation, data and AI architecture aligned to the strategies of four generic customer profiles (a port operator, two hub airlines and a hub airport operator), drawn as a whiteboard session, with use cases traced through it.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400&family=IBM+Plex+Sans:wght@300;400;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head><body>
<header class="masthead"><div class="mh"><a class="brand" href="index.html"><b>IBM</b><span>Automation, data and AI</span></a>
<nav aria-label="Pages"><a href="index.html" aria-current="page">Architecture Whiteboard</a><a href="products.html">Product Architectures</a><a href="designer.html">Design your own</a><a href="aiom.html">AI Operating Model</a></nav></div></header>

<section class="hero" id="top"><div class="grid">
<h1>Draw each customer's strategy as the IBM architecture that delivers it</h1>
<p class="lead">Pick a customer and run the whiteboard session. The board starts empty. First you write down their strategy, then you draw their systems and each IBM layer in turn. Next you trace every strategy note to the blocks it depends on, and finally you walk a use case end to end.</p>
<div class="tiles" id="cust" role="group" aria-label="Customer">{cust_tiles}</div>
<p class="disc">The four customers are generic profiles, not named companies: each strategy is written the way this kind of operator usually states it. The architectures, use cases and roadmaps are proposals for discussion, not descriptions of any company's current systems. Systems marked <em>typical</em> are usual for this kind of operator and need confirming. Sample data is illustrative.</p>
</div></section>

<section class="board-sec" id="architecture" aria-labelledby="archh"><div class="grid">
<div class="sthead"><div><p class="eyebrow" id="sind"></p><h2 id="archh"></h2><p class="ssum" id="ssum"></p></div>
<dl class="stats" id="stats"></dl></div>
<div class="tabbar"><div class="tabs" role="tablist" aria-label="Mode">
<button type="button" role="tab" class="tab" id="tab-s" aria-selected="true" aria-controls="architecture-board">Whiteboard session</button>
<button type="button" role="tab" class="tab" id="tab-e" aria-selected="false" aria-controls="architecture-board">Explore the architecture</button></div>
<div class="tbtns"><a class="bx ghost sm" id="dzlink" href="designer.html">Open in the designer</a><button type="button" class="bx primary sm" id="presb">Present to a customer<svg class="ic" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 2.5v11l9-5.5z"/></svg></button><button type="button" class="bx ghost sm fsb" id="fsb" aria-pressed="false"><svg class="ic" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 2h4v1H3v3H2zm8 0h4v4h-1V3h-3zM2 10h1v3h3v1H2zm11 0h1v4h-4v-1h3z"/></svg><span>Full screen</span></button></div></div>
<div id="architecture-board" role="tabpanel">
<ol class="progress" id="progress" aria-label="Session stages"></ol>
<div class="chiprow" id="exrow" hidden>
<div class="chipset"><span class="lbl" id="pl-l">Strategy pillars</span><div class="chips" id="pills" role="group" aria-labelledby="pl-l"></div></div>
<div class="chipset"><span class="lbl" id="uc-l">Use cases</span><div class="chips" id="ucchips" role="group" aria-labelledby="uc-l"></div></div></div>
<div class="now" id="now" aria-live="polite"></div>
<figure class="fig"><div class="svgwrap" id="svgwrap">{svg()}</div>
<figcaption id="archcap">The whiteboard has ten rows. The customer's strategy is at the top and the people the work is for are under it. In the middle are seven layers of IBM building blocks, the same for all four customers. At the bottom are the customer's own systems of record. Select a sticky note to trace a pillar, or any block for its technical deep dive. During a use case, hover or select a line to see the data it carries.</figcaption>
<ul class="legend"><li><i class="lg l-st"></i>Strategy note</li><li><i class="lg l-ai"></i>AI and agents</li><li><i class="lg l-au"></i>Automation and decisions</li><li><i class="lg l-in"></i>Integration and events</li><li><i class="lg l-da"></i>Data and governance</li><li><i class="lg l-mx"></i>Asset operations (Maximo)</li><li><i class="lg l-op"></i>Build, operate and FinOps</li><li><i class="lg l-pl"></i>Platform, storage and security</li><li><i class="lg hero"></i>IBM hero product</li><li><i class="lg l-sy"></i>Customer system (not IBM)</li><li><i class="lg route"></i>Use case route</li></ul>
</figure>
<div class="side" id="side" aria-live="polite"></div>
<div class="modal" id="dd" role="dialog" aria-modal="true" aria-labelledby="ddh" hidden><div class="mbox"><button type="button" class="mclose" aria-label="Close the deep dive"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M12 4.7 11.3 4 8 7.3 4.7 4 4 4.7 7.3 8 4 11.3l.7.7L8 8.7l3.3 3.3.7-.7L8.7 8z"/></svg></button><div class="mbody"></div></div></div>
<div class="tip" id="tip" hidden></div>
<div class="pres" id="pres" role="dialog" aria-modal="true" aria-label="Presenter" tabindex="-1" hidden>
<div class="ptop"><div class="phead" id="phead"></div><div class="pdots" id="pdots" role="group" aria-label="Steps"></div>
<div class="pctl"><button type="button" class="pbtn ghost" id="ptech" aria-pressed="false" title="Technical detail (T)">Technical</button><button type="button" class="pbtn ghost" id="pplay" aria-pressed="false" title="Auto-play (P)"></button><button type="button" class="pbtn ghost" id="pclose" title="Close (Esc)">Close</button></div></div>
<div class="pstage" id="pstage"></div>
<div class="pbot"><button type="button" class="pnav" id="pprev" aria-label="Previous step">&#8592;</button><div class="pcap" id="pcap" aria-live="polite"></div><button type="button" class="pnav" id="pnext" aria-label="Next step">&#8594;</button></div>
</div>
</div>
</div></section>

<section class="band" id="strategy"><div class="grid">
<h2>Their strategy, and what it asks of the architecture</h2>
<p class="intro">Each strategy theme as this kind of operator usually states it, next to what it requires of the platform: our architecture judgement.</p>
<div class="pgrid" id="pgrid"></div>
</div></section>

<section class="band layer" id="usecases"><div class="grid">
<h2>Use cases</h2>
<p class="intro">Each use case starts from a real operational moment. It ends with a decision that a person approves and a record of how that decision was made. Select <b>Present</b> to tell it full screen, or <b>Play on the board</b> to trace it on the whiteboard.</p>
<div class="ucgrid" id="ucgrid"></div>
</div></section>

<section class="band" id="alignment"><div class="grid">
<h2>Strategy to capability alignment</h2>
<p class="intro">The IBM building blocks each strategy pillar relies on, by layer. Darker cells carry more of the pillar; bold names are the blocks the pillar depends on directly.</p>
<div class="mxwrap"><table class="mx" id="mx"></table></div>
</div></section>

<section class="band layer" id="roadmap"><div class="grid">
<h2>Roadmap</h2>
<p class="intro">A proposed sequence, to be shaped with the customer. Each horizon delivers value and leaves every later step possible.</p>
<div class="rm" id="rm"></div>
</div></section>

<section class="band" id="coexist"><div class="grid">
<h2>Working with what they already run</h2>
<p class="intro">Each customer works with other technology partners. IBM's role is to connect, govern and automate around them, not to replace them.</p>
<div class="cx" id="cx"></div>
</div></section>

<section class="band inverse" id="portfolio"><div class="grid">
<h2>One platform, four customers</h2>
<p class="intro">How often each IBM building block appears in each customer's pillars and use case routes. {len(all4)} of {len(NODES)} building blocks serve all four customers, which is the case for building each capability once and reusing patterns across accounts.</p>
<div class="ptwrap"><table class="pt"><thead><tr><th scope="col"><span class="sr">Building block</span></th>{port_head}</tr></thead><tbody>{"".join(port_rows)}</tbody></table></div>
</div></section>

<section class="band layer" id="sources"><div class="grid">
<h2>Sources</h2>
<div class="sgrid">{"".join(src_blocks)}</div>
<p class="note">IBM product sources were checked on {CHECKED}. Product capabilities, names and packaging change often; confirm them on IBM documentation before quoting them to a client.</p>
</div></section>

<script type="application/json" id="cdata">{DATA_JSON}</script>
<script>{JS}</script>
</body></html>
"""
for f in (OUT, OLD):
    f.write_text(gate(page), encoding="utf-8")
    print("wrote", f, len(page), "bytes")
