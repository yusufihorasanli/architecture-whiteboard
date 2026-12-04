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

def node_products():
    """Whiteboard block id -> list of (product id, short name)."""
    m = {}
    for p in PRODUCTS:
        for n in p["wb"]: m.setdefault(n, []).append((p["id"], p["short"]))
    return m
