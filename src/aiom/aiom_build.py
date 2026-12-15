#!/usr/bin/env python3
"""Builds aiom.html, the AI Operating Model tab: the customer's own agent estate in the centre, IBM's
AI Operating Model capabilities around it, each tied to the enterprise gap it fills, with request walks
per industry, the agent lifecycle, who owns what, maturity, a first 180 days plan and sources.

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
for e in C.EST:
    for nid, _ in e["ibm"]: assert nid in C.N, (e["id"], nid)
for gid, _, _, ns in C.GAPS:
    for nid in ns: assert nid in C.N, (gid, nid)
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
for row in C.RACI:
    assert len(row[1]) == len(C.ROLES), row[0]
    assert row[1].count("A") == 1, ("exactly one Accountable", row[0])
for s in C.STANDARDS: assert s[2] in SRC, s
# every IBM block must fill at least one gap or appear in a walk
used = {n for g in C.GAPS for n in g[3]} | {s[0] for ws in C.WALKS.values() for w in ws for s in w["steps"]}
for k in C.N: assert k in used or C.N[k]["a"] == "models", f"block {k} fills no gap and is in no walk"

# ------------------------------------------------------------------ data for the page
used_src = set(C.CP["src"]) | {s for n in C.N.values() for s in n["src"]} | {s[2] for s in C.STANDARDS}
data = dict(
    areas=[list(a) for a in C.AREAS], pillars=[list(p) for p in C.PILLARS], cp=C.CP, n=C.N, cust=C.CUST,
    est=C.EST, gaps=[list(g) for g in C.GAPS], walks=C.WALKS, inds=[list(i) for i in C.INDUSTRIES],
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

gap_cards = "".join(
    f'<article class="gapc" data-gap="{g}"><p class="gnum">{i + 1:02d}</p><h3>{esc(t)}</h3><p>{esc(d)}</p>'
    f'<p class="gfill">IBM fills it with</p><div class="ochips">{chips(ns)}</div>'
    f'<button type="button" class="bx ghost sm gshow" data-gap="{g}">Show on the map</button></article>' for i, (g, t, d, ns) in enumerate(C.GAPS))

plat_rows = "".join(
    f'<tr><th scope="row"><b>{esc(e["t"])}</b><small>{esc(e["s"])}</small></th><td>{esc(e["n"])}</td><td>{esc(e["lim"])}</td>'
    f'<td><ul>{"".join(f"<li><button type=button class=ochip data-n={nid}>{esc(NAME[nid])}</button> {esc(how)}</li>" for nid, how in e["ibm"])}</ul></td></tr>' for e in C.EST)

life_steps = "".join(
    f'<li class="lstep"><span class="lnum">{i + 1}</span><h3>{esc(t)}</h3><p>{esc(d)}</p><div class="ochips">{chips(ns)}</div>'
    f'<dl><dt>Evidence</dt><dd>{esc(ev)}</dd><dt>Owner</dt><dd>{esc(ow)}</dd></dl></li>' for i, (t, d, ns, ev, ow) in enumerate(C.LIFE))

raci_head = "".join(f'<th scope="col"><span>{esc(r)}</span></th>' for r in C.ROLES)
raci_rows = "".join(
    f'<tr><th scope="row">{esc(a)}</th>{"".join(f"<td class=r{v or 0}>{v}</td>" for v in vals)}</tr>' for a, vals in C.RACI)

mat = "".join(f'<li><span class="mlv">Level {l}</span><h3>{esc(t)}</h3><p>{esc(d)}</p><p class="mfoc"><b>IBM focus:</b> {esc(f)}</p></li>' for l, t, d, f in C.MATURITY)
kpis = "".join(f'<div><dt>{esc(t)}</dt><dd>{esc(d)}</dd></div>' for t, d in C.KPIS)
plan = "".join(f'<li><p class="eyebrow">{esc(w)}</p><h3>{esc(t)}</h3><ul>{"".join(f"<li>{esc(x)}</li>" for x in xs)}</ul></li>' for w, t, xs in C.PLAN)
stds = "".join(f'<li><h3>{esc(t)}</h3><p>{esc(d)}</p><p class="ssrc">{src_link(k)}</p></li>' for t, d, k in C.STANDARDS)
srcs = "".join(f'<li>{src_link(k)}</li>' for k in sorted(used_src, key=lambda k: SRC[k][0].lower()))
ind_tabs = "".join(f'<button type="button" role="tab" class="tab" data-ind="{k}" aria-selected="{"true" if i == 0 else "false"}">{esc(t)}</button>' for i, (k, t) in enumerate(C.INDUSTRIES))
pill_chips = '<button type="button" class="chip" data-pf="" aria-pressed="true">All capabilities</button>' + "".join(
    f'<button type="button" class="chip" data-pf="{k}" aria-pressed="false"><i style="background:{c}"></i>{esc(t)}</button>' for k, t, c, _ in C.PILLARS)

n_ibm = len(C.N)
n_walk_steps = sum(len(w["steps"]) for ws in C.WALKS.values() for w in ws)

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI Operating Model</title>
<meta name="description" content="IBM's AI Operating Model around the agents a company already runs: Copilot, Bedrock, Gemini, Agentforce, ServiceNow, SAP, open frameworks and its own agents in the centre, with watsonx Orchestrate, watsonx.governance, Guardium AI Security, Agent Identity, Vault, watsonx.data, Confluent, DataPower Interact Gateway, Instana, Concert, Apptio and Sovereign Core around them, each tied to the gap it fills.">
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

<section class="band" id="gaps" aria-labelledby="gapsh"><div class="grid">
<p class="eyebrow">Why an operating model</p><h2 id="gapsh">{len(C.GAPS)} gaps between a pilot and production</h2>
<p class="intro">Each agent platform solves these inside its own walls. An enterprise with several platforms needs them solved once, across all of them. Every gap below names the IBM capabilities that fill it; select one to see it on the map.</p>
<div class="gapg">{gap_cards}</div>
</div></section>

<section class="band layer" id="platforms" aria-labelledby="plath"><div class="grid">
<p class="eyebrow">The centre of the map</p><h2 id="plath">What each agent platform brings, and what IBM adds</h2>
<p class="intro">Keep each platform for what it does well. IBM adds what spans them. Connections stated in an IBM source are listed with that source on the map; the rest use open protocols (A2A, MCP, OpenTelemetry, OAuth) and need confirming in discovery.</p>
<div class="tblw"><table class="otbl"><thead><tr><th scope="col">Platform</th><th scope="col">What it does well</th><th scope="col">Where it stops in a mixed estate</th><th scope="col">What IBM adds</th></tr></thead><tbody>{plat_rows}</tbody></table></div>
</div></section>

<section class="band" id="lifecycle" aria-labelledby="lifeh"><div class="grid">
<p class="eyebrow">From idea to retirement</p><h2 id="lifeh">The life of one agent, with the evidence each step leaves</h2>
<p class="intro">An agent is a service with an owner, a version and a retirement date, wherever it was built. Each stage leaves evidence that watsonx.governance keeps.</p>
<ol class="life">{life_steps}</ol>
</div></section>

<section class="band layer" id="owners" aria-labelledby="ownh"><div class="grid">
<p class="eyebrow">People and decisions</p><h2 id="ownh">Who owns what</h2>
<p class="intro">Technology does not make an operating model on its own. Each activity has exactly one accountable role (A); R is responsible, C consulted, I informed. Adapt the roles to the customer's organisation.</p>
<div class="tblw"><table class="raci"><thead><tr><th scope="col">Activity</th>{raci_head}</tr></thead><tbody>{raci_rows}</tbody></table></div>
</div></section>

<section class="band" id="maturity" aria-labelledby="math"><div class="grid">
<p class="eyebrow">Where the customer is, and what to measure</p><h2 id="math">Four levels of maturity</h2>
<ol class="mat">{mat}</ol>
<h3 class="kh">Measures to agree with the business</h3>
<dl class="kpis">{kpis}</dl>
<p class="disc">Baselines and targets are agreed with the customer; no figures are implied.</p>
</div></section>

<section class="band layer" id="plan" aria-labelledby="planh"><div class="grid">
<p class="eyebrow">Getting started</p><h2 id="planh">The first 180 days</h2>
<p class="intro">Start with one service that has a business owner and a measure. Prove it, then make the controls the way every agent is run.</p>
<ol class="plan">{plan}</ol>
</div></section>

<section class="band" id="standards" aria-labelledby="stdh"><div class="grid">
<p class="eyebrow">Open by design</p><h2 id="stdh">Standards the model relies on</h2>
<p class="intro">Open protocols are what let IBM sit around platforms it does not own. Regulation entries are summaries, not legal advice.</p>
<ul class="stds">{stds}</ul>
</div></section>

<section class="band layer" id="sources" aria-labelledby="srch"><div class="grid">
<p class="eyebrow">Checked on 15 December 2026</p><h2 id="srch">Sources</h2>
<p class="intro">Built from IBM announcements, product pages and IBM Developer articles, with the open standards' own pages. Starting point: an executive architecture deck on IBM's AI Operating Model, generalised here with no customer named.</p>
<ul class="srcl">{srcs}</ul>
</div></section>

<aside class="odrawer" id="odrawer" aria-label="Details" hidden><button type="button" class="mclose" id="oclose" aria-label="Close"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M12 4.7 11.3 4 8 7.3 4.7 4 4 4.7 7.3 8 4 11.3l.7.7L8 8.7l3.3 3.3.7-.7L8.7 8z"/></svg></button><div id="odb"></div></aside>

<script type="application/json" id="odata">{DATA_JSON}</script>
<script>{JS}</script>
</body></html>
"""
OUT.write_text(page, encoding="utf-8")
print("wrote", OUT, len(page), "bytes,", n_ibm, "IBM capabilities,", len(C.EST), "platforms,", len(C.GAPS), "gaps,", n_walk_steps, "walk steps")
