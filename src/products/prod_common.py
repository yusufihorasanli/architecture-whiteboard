"""Shared structure for the Product Architectures page: the eight layers every product is
drawn in, the parties that can own a layer in a deployment option, and the helper that
builds a component with its drill-down children."""

CHECKED = "4 December 2026"

# Every product is drawn top to bottom in these eight layers, from the person using it
# down to the silicon it runs on.
LAYERS = [
    ("ux",    "Users and channels",      "Who and what uses the product: people, devices, agents, integrations"),
    ("app",   "Applications",            "The functional applications and modules of the product"),
    ("svc",   "Services and APIs",       "Shared services, identity, licensing and the interfaces the product exposes"),
    ("ops",   "Operators and workloads", "Kubernetes operators, pods, processes and the custom resources that run them"),
    ("data",  "Data and messaging",      "Databases, message brokers, object and file storage the product depends on"),
    ("plat",  "Platform",                "Container platform, operating system and platform services"),
    ("infra", "Infrastructure",          "Where it runs: cloud, data centre, network, storage and identity services"),
    ("hw",    "Hardware",                "Processor architectures, servers, accelerators and devices"),
]
LAYER_IDS = [l[0] for l in LAYERS]

# Who operates a layer in a deployment option.
OWNERS = {
    "ibm":   ("IBM", "#b8106e"),
    "rh":    ("Red Hat", "#a32424"),
    "cloud": ("Cloud provider", "#2a66b0"),
    "cust":  ("Customer", "#2f7d3a"),
    "shared": ("Shared", "#8a6a12"),
    "na":    ("Not applicable", "#c9d1d4"),
}

# Support status of a deployment option.
STATUS = {
    "yes":     "Supported",
    "partial": "Partly supported",
    "no":      "Not supported",
}


def C(cid, name, sub, desc, *kids, src=(), tag=None, v=None):
    """One component. kids are the components it breaks down into when selected.
    tag: optional, ext (outside the product), new (new in the latest release), deprecated.
    v: version or release fact shown as a badge."""
    return {"id": cid, "n": name, "s": sub, "d": desc, "k": list(kids), "src": list(src), "tag": tag, "v": v}


def D(did, name, kind, status, summary, own, src=(), notes=()):
    """One deployment option. own maps each layer id to an owner key from OWNERS."""
    return {"id": did, "n": name, "kind": kind, "st": status, "d": summary, "own": own, "src": list(src), "notes": list(notes)}


def own(ux, app, svc, ops, data, plat, infra, hw):
    return dict(zip(LAYER_IDS, (ux, app, svc, ops, data, plat, infra, hw)))


# ------------------------------------------------------------------ reference architecture
# The deep views added to every product (deep_*.py): a reference architecture diagram drawn
# in lanes, planes, key design decisions, topologies with HA and DR, security controls,
# interfaces and day-two operations.
REF_LANES = [
    ("users", "Users, clients and agents"),
    ("edge",  "Access and edge"),
    ("ctl",   "Control and management plane"),
    ("run",   "Data plane and runtime"),
    ("state", "State and storage"),
    ("plat",  "Platform and external services"),
]
LINK_KINDS = {
    "data": "Data or request flow",
    "ctl":  "Control, configuration or policy",
    "repl": "Replication or backup",
    "obs":  "Telemetry, audit or events",
}
SEC_DOMAINS = ["Identity and access", "Network", "Data protection", "Secrets and keys",
               "Audit and compliance", "Platform and supply chain", "AI and agents"]


def N(nid, lane, col, name, sub="", ref=None):
    """One box on the reference diagram. col: 0 to 5 (halves allowed). ref: a component id
    on the stack that the box opens."""
    return {"id": nid, "lane": lane, "col": col, "n": name, "s": sub, "ref": ref}


def L(a, b, label, kind="data"):
    """One connection on the reference diagram, from box a to box b."""
    return {"a": a, "b": b, "t": label, "k": kind}


def T(name, use, desc, rto, rpo, sites, link, src=()):
    """One deployment topology. sites: list of (site name, [what runs there]). link: how the
    sites are joined (replication, backup, failover)."""
    return {"n": name, "use": use, "d": desc, "rto": rto, "rpo": rpo,
            "sites": [{"n": s, "items": list(i)} for s, i in sites], "link": link, "src": list(src)}


# ------------------------------------------------------------------ overview illustration
# An optional "fig" on a product's deep content redraws IBM's own overview figure for the
# product: trust zones side by side, each with the people who work there, nested frames and
# boxes, and the hardware underneath. Every box can open a component on the stack (ref) and
# lists the parts it holds (chips). prod.js draws it; prod_build.py checks it.
FIG_TONES = ("part", "group", "frame", "tenant", "more", "hw")
ZONE_TONES = ("low", "high", "neutral", "ibm", "cust")


def FB(fid, name, desc="", ref=None, chips=None, tone="part", src=(), w=1):
    """One box. tone: part (grey box), tenant (blue box inside a tenant group), more (an
    ellipsis between repeated boxes), hw (hardware under the frame). w: relative width in its row."""
    return {"id": fid, "t": "box", "n": name, "d": desc, "ref": ref, "chips": None if chips is None else list(chips),
            "tone": tone, "src": list(src), "w": w}


def FG(fid, name, rows, desc="", ref=None, tone="frame", src=(), w=1, chips=None):
    """A titled container of rows (a row is a list of FB or FG). tone: frame (outlined, the
    product boundary) or group (tinted, such as the tenant plane)."""
    return {"id": fid, "t": "group", "n": name, "rows": [list(r) for r in rows], "d": desc, "ref": ref,
            "tone": tone, "src": list(src), "w": w, "chips": None if chips is None else list(chips)}


def FA(fid, name, role, desc="", ref=None, src=()):
    """A person or team drawn with an icon, such as the platform operator."""
    return {"id": fid, "t": "actor", "n": name, "s": role, "d": desc, "ref": ref, "chips": [], "src": list(src)}


def FZ(name, tone, rows, actor=None, aside=None, base=(), w=1):
    """One zone, drawn as a column with a coloured band. actor: drawn above the rows; aside:
    drawn to the right of them; base: boxes under the frame (the hardware)."""
    return {"n": name, "tone": tone, "rows": [list(r) for r in rows], "actor": actor, "aside": aside,
            "base": list(base), "w": w}


# Short forms for the figures in figs.py: the id is given when the figure is filled in, and a
# box with a ref and no name, description, sources or chips takes them from its component
# (chips: the names of its parts, up to six).
def B(ref, name=None, desc="", chips=None, tone="part", w=1, src=()):
    return FB(None, name, desc, ref, chips, tone, src, w)


def G(ref, name, rows, desc="", tone="frame", w=1, chips=None, src=()):
    return FG(None, name, rows, desc, ref, tone, src, w, chips)


def A(ref, name=None, role="", desc="", src=()):
    return FA(None, name, role, desc, ref, src)
