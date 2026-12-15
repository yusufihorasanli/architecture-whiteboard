#!/usr/bin/env python3
"""Builds aiom.html, the AI Operating Model tab: the customer's own agent estate in the centre, IBM's
AI Operating Model capabilities around it, each tied to the enterprise gap it fills, with request walks
per industry, the agent lifecycle and sources.

Usage: python3 src/aiom/aiom_build.py
Reads aiom_content.py, the shared sources in cust_model.PSRC and the product ids in prod_catalog.
"""
import html, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE.parent / "customers"))
sys.path.insert(0, str(HERE.parent / "products"))
from cust_model import PSRC  # noqa: E402
from prod_catalog import PRODUCTS  # noqa: E402
import aiom_content as C  # noqa: E402

OUT = ROOT / "aiom.html"
esc = lambda s: html.escape(s, quote=True)
SRC = dict(PSRC)
for k, v in C.SRC.items():
    assert k not in PSRC or PSRC[k] == v, f"source key {k} clashes with cust_model.PSRC"
    SRC[k] = v
PIDS = {p["id"]: p["name"] for p in PRODUCTS}
AREAS = {a[0] for a in C.AREAS} | {"cp"}
PILL = {p[0] for p in C.PILLARS}
EST = {e["id"]: e for e in C.EST}
ALL = set(C.N) | set(C.CUST) | set(EST)

# ------------------------------------------------------------------ checks
for k, n in C.N.items():
    assert n["a"] in AREAS, (k, n["a"])
    assert n["p"] in PILL, (k, n["p"])
    assert n["prod"] is None or n["prod"] in PIDS, (k, n["prod"])
    for s in n["src"]: assert s in SRC, (k, s)
    assert n["does"] and n["gap"] and n["st"], k
for s in C.CP["src"]: assert s in SRC, s
for sid, _, _ in C.SPOT: assert C.N[sid].get("feat"), sid
assert {k for k, n in C.N.items() if n.get("feat")} == {s[0] for s in C.SPOT}
for e in C.EST:
    for nid, _ in e["ibm"]: assert nid in C.N, (e["id"], nid)
TH = {t[0] for t in C.THEMES}
for g in C.GAPS:
    assert g["th"] in TH, (g["id"], g["th"])
    for k in ("t", "ask", "risk", "ex", "out", "kpi"): assert g[k], (g["id"], k)
    for nid, how in g["fix"]: assert nid in C.N and how, (g["id"], nid)
assert len({g["id"] for g in C.GAPS}) == len(C.GAPS)
for t in C.THEMES: assert any(g["th"] == t[0] for g in C.GAPS), t[0]
for ind, walks in C.WALKS.items():
    assert ind in dict(C.INDUSTRIES), ind
    for w in walks:
        assert w["plat"] in EST, (w["id"], w["plat"])
        assert any(s[0] == w["plat"] for s in w["steps"]), (w["id"], "walk must pass through its platform")
        for s in w["steps"]:
            assert s[0] in ALL, (w["id"], s[0])
            assert s[4] in ("data", "ctl", "tel"), (w["id"], s[4])
for st in C.LIFE:
    for nid in st[2]: assert nid in C.N, (st[0], nid)
# every IBM block must fill at least one gap or appear in a walk
used = {n for g in C.GAPS for n, _ in g["fix"]} | {s[0] for ws in C.WALKS.values() for w in ws for s in w["steps"]}
for k in C.N: assert k in used or C.N[k]["a"] == "models", f"block {k} fills no gap and is in no walk"

# ------------------------------------------------------------------ data for the page
used_src = set(C.CP["src"]) | {s for n in C.N.values() for s in n["src"]}
data = dict(
    areas=[list(a) for a in C.AREAS], pillars=[list(p) for p in C.PILLARS], cp=C.CP, n=C.N, cust=C.CUST,
    est=C.EST, gaps=C.GAPS, themes=[list(t) for t in C.THEMES], walks=C.WALKS, inds=[list(i) for i in C.INDUSTRIES],
    life=[list(x) for x in C.LIFE], src={k: list(SRC[k]) for k in sorted(used_src)}, prods=PIDS,
)
DATA_JSON = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")

BASE = (ROOT / "src" / "customers" / "cust.css").read_text(encoding="utf-8").split("/* the whiteboard */")[0]
CSS = BASE + (HERE / "aiom.css").read_text(encoding="utf-8")
JS = (HERE / "aiom.js").read_text(encoding="utf-8")
NAME = {**{k: v["t"] for k, v in C.N.items()}, **{k: v["t"] for k, v in C.CUST.items()}, **{k: v["t"] for k, v in EST.items()}}
PCOL = {p[0]: p[2] for p in C.PILLARS}


def src_link(k):
    t, u = SRC[k]
    return f'<a href="{esc(u)}" target="_blank" rel="noopener">{esc(t)}</a>'


def chips(ids):
    return "".join(f'<button type="button" class="ochip" data-n="{i}">{esc(NAME[i])}</button>' for i in ids)


# ------------------------------------------------------------------ static sections
pillar_tiles = "".join(
    f'<button type="button" class="stile otile" data-pill="{k}" aria-pressed="false" style="--cc:{c}"><span class="ci">IBM pillar</span><span class="cn">{esc(t)}</span>'
    f'<span class="ct">{esc(d)}</span><span class="cm">{sum(1 for n in C.N.values() if n["p"] == k)} capabilities on the map</span></button>' for k, t, c, d in C.PILLARS)

life_steps = "".join(
    f'<li class="lstep"><span class="lnum">{i + 1}</span><h3>{esc(t)}</h3><p>{esc(d)}</p><div class="ochips">{chips(ns)}</div>'
    f'<dl><dt>Evidence</dt><dd>{esc(ev)}</dd><dt>Owner</dt><dd>{esc(ow)}</dd></dl></li>' for i, (t, d, ns, ev, ow) in enumerate(C.LIFE))

srcs = "".join(f'<li>{src_link(k)}</li>' for k in sorted(used_src, key=lambda k: SRC[k][0].lower()))
ind_tabs = "".join(f'<button type="button" role="tab" class="tab" data-ind="{k}" aria-selected="{"true" if i == 0 else "false"}">{esc(t)}</button>' for i, (k, t) in enumerate(C.INDUSTRIES))
pill_chips = '<button type="button" class="chip" data-pf="" aria-pressed="true">All capabilities</button>' + "".join(
    f'<button type="button" class="chip" data-pf="{k}" aria-pressed="false"><i style="background:{c}"></i>{esc(t)}</button>' for k, t, c, _ in C.PILLARS)

def gapbtn(g):
    i = C.GAPS.index(g)
    return f'<button type="button" class="spg" data-gi="{i}"><b>{i + 1:02d}</b> {esc(g["t"])}</button>'


def spot(sid, role, why):
    n = C.N[sid]
    ngap = [g for g in C.GAPS if any(f[0] == sid for f in g["fix"])]
    nwalk = sum(1 for ws in C.WALKS.values() for w in ws for st in w["steps"] if st[0] == sid)
    life = [l[0] for l in C.LIFE if sid in l[2]]
    return (f'<article class="spc" data-n="{sid}"><p class="sprole">{esc(role)}</p><h3>{esc(n["t"])}</h3><p class="spsub">{esc(n["s"])}</p>'
            f'<p class="spwhy">{esc(why)}</p><ul>{"".join(f"<li>{esc(d)}</li>" for d in n["does"])}</ul>'
            f'<dl class="spst"><div><dt>{len(ngap)}</dt><dd>of the {len(C.GAPS)} gaps it helps close</dd></div><div><dt>{nwalk}</dt><dd>steps in the request walks</dd></div><div><dt>{len(life)}</dt><dd>lifecycle stages: {esc(", ".join(life))}</dd></div></dl>'
            f'<p class="spgap">{"".join(gapbtn(g) for g in ngap)}</p>'
            f'<p class="spstat">{esc(n["st"])}</p>'
            f'<p class="spbtn"><button type="button" class="bx primary sm spmap" data-n="{sid}">Show on the map</button><a class="bx tertiary sm" href="products.html#{n["prod"]}">Product architecture</a></p></article>')


spots = "".join(spot(*x) for x in C.SPOT)
n_ibm = len(C.N)
n_walk_steps = sum(len(w["steps"]) for ws in C.WALKS.values() for w in ws)

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI Operating Model</title>
<meta name="description" content="IBM's AI Operating Model around the agents a company already runs: Copilot, Bedrock, Gemini, Agentforce, ServiceNow, SAP, open frameworks and its own agents in the centre, with watsonx Orchestrate, HashiCorp Vault, IBM Concert, watsonx.governance, Agent Identity, watsonx.data, Confluent, DataPower Interact Gateway, Instana, Apptio and Sovereign Core around them, each tied to the gap it fills.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400&family=IBM+Plex+Sans:wght@300;400;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head><body>
<header class="masthead"><div class="mh"><a class="brand" href="index.html"><b>IBM</b><span>Automation, data and AI</span></a>
<nav aria-label="Pages"><a href="index.html">Architecture Whiteboard</a><a href="products.html">Product Architectures</a><a href="designer.html">Design your own</a><a href="aiom.html" aria-current="page">AI Operating Model</a></nav></div></header>

<section class="hero oh" id="top"><div class="grid">
<p class="eyebrow">IBM AI Operating Model · {len(C.EST)} kinds of agent platform in the centre · {n_ibm} IBM capabilities around them · {len(C.GAPS)} enterprise gaps</p>
<h1>Keep the agents you have. Run them as one governed estate.</h1>
<p class="lead">Most companies already run agents on several platforms: a productivity suite, a cloud provider, CRM, the service desk, ERP, open frameworks and their own code. Each platform governs itself. What is missing is what lets agents scale in production across all of them: one inventory, an identity per agent, one gateway for tools and models, current and governed context, approved actions, tracing, evaluation, cost per outcome and control over where it runs. IBM's AI Operating Model brings four pillars, agents, data, automation and hybrid, around the estate the customer already has.</p>
<div class="tiles otiles" role="group" aria-label="IBM pillars">{pillar_tiles}</div>
<p class="disc">An architecture for discussion, not a statement of IBM support for any third-party platform. Connections to other vendors' platforms are marked as IBM-stated where an IBM source names that platform; the rest are open-protocol patterns to confirm in discovery. Status lines quote IBM sources and their dates; capabilities are at different release stages. No customer is named.</p>
</div></section>

<section class="gsec" id="gaps" aria-labelledby="gapsh"><div class="grid">
<div class="ghead"><div><p class="eyebrow">Why an operating model</p><h2 id="gapsh">{len(C.GAPS)} gaps between a pilot and production</h2>
<p class="intro">Every agent platform closes these gaps inside its own walls. A company with several platforms needs them closed once, across all of them. Pick a gap to see the question to ask, what goes wrong, how IBM closes it and what to measure, or present them one by one.</p></div>
<button type="button" class="bx primary gpres" id="gpres">Present the gaps<svg class="ic" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 2.5v11l9-5.5z"/></svg></button></div>
<div class="gboard" id="gboard" role="group" aria-label="Gaps by theme"></div>
<article class="gview" id="gview" aria-live="polite"></article>
</div></section>

<section class="spsec" id="spotlight" aria-labelledby="sph"><div class="grid">
<p class="eyebrow">Where to put the weight</p><h2 id="sph">Control and operate: HashiCorp Vault and IBM Concert</h2>
<p class="intro">Two capabilities carry the most weight once agents leave the pilot. Vault decides what any agent, on any platform, is able to open. Concert keeps every agent service running and safe across the systems it depends on. Both work with the platforms and tools the customer already has.</p>
<div class="spg2">{spots}</div>
</div></section>

<section class="band layer osec" id="map" aria-labelledby="maph"><div class="grid">
<div class="sthead"><div><p class="eyebrow">The architecture</p><h2 id="maph">Your agents in the centre, IBM around them</h2>
<p class="ssum">The agent platforms stay where they are and keep their own strengths. watsonx Orchestrate wraps them as the agentic control plane. Around it, each area answers one question an enterprise must answer before agents can scale. Select any box for what it does, the gap it fills, its interfaces, status and sources. Select a platform to see how IBM connects to it.</p></div>
<dl class="stats"><div><dt>{len(C.EST)}</dt><dd>agent platforms in the centre</dd></div><div><dt>{n_ibm}</dt><dd>IBM capabilities around them</dd></div><div><dt>{sum(len(w) for w in C.WALKS.values())}</dt><dd>request walks, {n_walk_steps} steps</dd></div></dl></div>

<div class="obar">
<div class="chipset" role="group" aria-label="Filter by IBM pillar"><span class="lbl">IBM pillar</span><div class="chips" id="pfilter">{pill_chips}</div></div>
<div class="obtn"><button type="button" class="bx ghost sm" id="oclear">Clear highlights</button><button type="button" class="bx ghost sm fsb" id="ofs" aria-pressed="false"><svg class="ic" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 2h4v1H3v3H2zm8 0h4v4h-1V3h-3zM2 10h1v3h3v1H2zm11 0h1v4h-4v-1h3z"/></svg><span>Full screen</span></button></div>
</div>

<div class="owalk" id="owalk">
<div class="tabs" role="tablist" aria-label="Industry">{ind_tabs}</div>
<div class="wlist" id="wlist" role="group" aria-label="Walk a request"></div>
</div>
<div class="now owk" id="wnow" hidden><div><p class="k" id="wk"></p><h3 id="wt"></h3><p class="say" id="ws"></p><p class="draw" id="wd"></p></div>
<div class="btns"><button type="button" class="bx secondary sm" id="wprev">Previous</button><button type="button" class="bx primary sm" id="wnext">Next</button><button type="button" class="bx ghost sm" id="wplay" aria-pressed="false">Play</button><button type="button" class="bx ghost sm" id="wstop">Close walk</button></div></div>

<div class="omapw" id="omapw"><svg id="omap" class="omap" viewBox="0 0 1480 1180" role="img" aria-label="AI Operating Model map: the customer's agent platforms in the centre, inside the watsonx Orchestrate control plane, with IBM trust, build, models, data, action, operations and hybrid foundation areas around them"></svg>
<ul class="oleg" aria-label="Legend"><li><i class="ld"></i>Data or request</li><li><i class="lc"></i>Control: policy, identity, approval, evidence</li><li><i class="lt"></i>Telemetry and cost</li><li><i class="lp"></i>How IBM connects to a platform</li><li><i class="lx"></i>Yours, not IBM</li></ul>
</div>
</div></section>

<section class="band" id="lifecycle" aria-labelledby="lifeh"><div class="grid">
<p class="eyebrow">From idea to retirement</p><h2 id="lifeh">The life of one agent, with the evidence each step leaves</h2>
<p class="intro">An agent is a service with an owner, a version and a retirement date, wherever it was built. Each stage leaves evidence that watsonx.governance keeps.</p>
<ol class="life">{life_steps}</ol>
</div></section>

<section class="band layer" id="sources" aria-labelledby="srch"><div class="grid">
<p class="eyebrow">Checked on 15 December 2026</p><h2 id="srch">Sources</h2>
<p class="intro">Built from IBM announcements, product pages and IBM Developer articles. Starting point: an executive architecture deck on IBM's AI Operating Model, generalised here with no customer named.</p>
<ul class="srcl">{srcs}</ul>
</div></section>

<div class="gstage" id="gstage" role="dialog" aria-modal="true" aria-label="Present the gaps" hidden><div class="gsbar"><div class="gsdots" id="gsdots"></div><div class="gsbtn"><button type="button" class="bx ghost sm" id="gsprev">Previous</button><button type="button" class="bx primary sm" id="gsnext">Next</button><button type="button" class="bx ghost sm" id="gsclose">Close (Esc)</button></div></div><div class="gsbody" id="gsbody"></div></div>

<aside class="odrawer" id="odrawer" aria-label="Details" hidden><button type="button" class="mclose" id="oclose" aria-label="Close"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M12 4.7 11.3 4 8 7.3 4.7 4 4 4.7 7.3 8 4 11.3l.7.7L8 8.7l3.3 3.3.7-.7L8.7 8z"/></svg></button><div id="odb"></div></aside>

<script type="application/json" id="odata">{DATA_JSON}</script>
<script>{JS}</script>
</body></html>
"""
OUT.write_text(page, encoding="utf-8")
print("wrote", OUT, len(page), "bytes,", n_ibm, "IBM capabilities,", len(C.EST), "platforms,", len(C.GAPS), "gaps,", n_walk_steps, "walk steps")
