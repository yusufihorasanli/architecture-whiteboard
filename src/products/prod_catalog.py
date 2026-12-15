"""Every product on the Product Architectures page, in page order, and the whiteboard blocks
(cust_model.NODES ids) each one draws. Used by prod_build.py and by the Architecture Whiteboard
build to link each block's deep dive to its product architecture."""
import prod_maximo, prod_ai, prod_platform, prod_ops, prod_more, prod_int

# Whiteboard blocks of the products written before the "wb" key existed.
WB = {
    "maximo": ["mx_manage", "mx_monitor", "mx_predict", "mx_mvi", "mx_ai"],
    "orchestrate": ["ai_orch"], "governance": ["ai_gov"], "wxdata": ["da_wxd"],
    "confluent": ["in_cf", "in_ctx"], "webmethods": ["in_b2b"],
    "openshift": ["pl_ocp"], "fusion": ["pl_fusion"], "scale": ["pl_scale"],
    "z": [], "power": [],
}

FAMILIES = ["Asset operations", "AI and agents", "Automation and decisions", "Build, operate and FinOps",
            "Integration and events", "Data", "Platform", "Storage", "Security and sovereignty", "Systems"]

_all = [prod_maximo.MAXIMO] + prod_ai.PRODUCTS + prod_platform.PRODUCTS + prod_ops.PRODUCTS + prod_more.PRODUCTS + prod_int.PRODUCTS
for p in _all:
    if "wb" not in p: p["wb"] = WB[p["id"]]
    assert p["family"] in FAMILIES, (p["id"], "unknown family", p["family"])
PRODUCTS = sorted(_all, key=lambda p: FAMILIES.index(p["family"]))  # stable: keeps order within a family

# ------------------------------------------------------------------ deep reference architecture
# deep_*.py add, per product: deeper parts for existing components (extra), new top-level
# components (add), request paths, the reference diagram, planes, decisions, topologies,
# HA and DR, security, interfaces and operations, with their own sources.
import deep_sys, deep_ai, deep_auto, deep_ops, deep_int, deep_data, deep_plat, deep_sec
DEEP = {}
for _m in (deep_sys, deep_ai, deep_auto, deep_ops, deep_int, deep_data, deep_plat, deep_sec):
    for _pid, _d in _m.DEEP.items():
        assert _pid not in DEEP, ("deep content given twice", _pid)
        DEEP[_pid] = _d
DEEP_KEYS = ("ref", "planes", "dec", "topo", "ha", "sec", "ints", "ops")


import deep_more
for _pid, _ex in deep_more.MORE.items():
    _x = DEEP[_pid].setdefault("extra", {})
    for _cid, _kids in _ex.items():
        _x[_cid] = list(_x.get(_cid, [])) + list(_kids)


def _find(cs, cid):
    for c in cs:
        if c["id"] == cid: return c
        f = _find(c["k"], cid)
        if f: return f


for p in PRODUCTS:
    d = DEEP.get(p["id"])
    assert d, (p["id"], "has no deep reference architecture")
    p["src"] = dict(p["src"], **d.get("src", {}))
    for lid, cs in d.get("add", {}).items():
        p["layers"][lid] = p["layers"][lid] + list(cs)
    for cid, kids in d.get("extra", {}).items():
        c = next((f for cs in p["layers"].values() if (f := _find(cs, cid))), None)
        assert c, (p["id"], "extra names an unknown component", cid)
        c["k"] = c["k"] + list(kids)
    p["traces"] = p["traces"] + list(d.get("traces", []))
    p["xsrc"] = list(d.get("src", {})) + list(d.get("xsrc", []))
    p["fig"] = d.get("fig")  # optional overview illustration
    for k in DEEP_KEYS:
        assert k in d, (p["id"], "deep content misses", k)
        p[k] = d[k]
assert set(DEEP) == {p["id"] for p in PRODUCTS}, ("deep content for unknown products", set(DEEP) - {p["id"] for p in PRODUCTS})

# ------------------------------------------------------------------ overview illustrations
# Sovereign Core's figure lives in deep_sec.py; the others are in figs.py. A box that names a
# component (ref) takes its name, description, sources and parts from it when they are not given.
import figs
for _pid, _f in figs.FIGS.items():
    _p = next((q for q in PRODUCTS if q["id"] == _pid), None)
    assert _p, ("illustration for an unknown product", _pid)
    assert not _p.get("fig"), ("illustration given twice", _pid)
    _p["fig"] = _f


def _fill_fig(p):
    n = [0]
    def fill(x):
        if x is None: return
        n[0] += 1
        if not x["id"]: x["id"] = "f%d" % n[0]
        c = None
        if x["ref"]:
            c = next((f for cs in p["layers"].values() if (f := _find(cs, x["ref"]))), None)
            assert c, (p["id"], "illustration names an unknown component", x["ref"])
        if c:
            if not x["n"]: x["n"] = c["n"]
            if not x["d"]: x["d"] = c["d"]
            if not x["src"]: x["src"] = list(c["src"])
            if x["chips"] is None and x["t"] != "actor":
                x["chips"] = [k["n"] for k in c["k"] if len(k["n"]) <= 26][:4]
            if x["t"] == "actor" and not x["s"]: x["s"] = c["s"]
        if x["chips"] is None: x["chips"] = []
        assert x["n"], (p["id"], x["id"], "illustration box needs a name")
        for r in x.get("rows", []):
            for y in r: fill(y)
    for z in p["fig"]["zones"]:
        fill(z["actor"]); fill(z["aside"])
        for r in z["rows"]:
            for y in r: fill(y)
        for y in z["base"]: fill(y)
    f = p["fig"]
    if not f.get("caption"):
        t = p["src"][f["src"][0]][0] if f["src"] and f["src"][0] in p["src"] else "IBM documentation"
        f["caption"] = ("Drawn in the style of IBM's own overview figures, from " + t +
                        ". The parts in each box come from the architecture stack and its sources.")


for p in PRODUCTS:
    if p.get("fig"): _fill_fig(p)

def node_products():
    """Whiteboard block id -> list of (product id, short name)."""
    m = {}
    for p in PRODUCTS:
        for n in p["wb"]: m.setdefault(n, []).append((p["id"], p["short"]))
    return m
