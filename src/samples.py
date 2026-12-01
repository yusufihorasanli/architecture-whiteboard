"""Illustrative payloads for each connection. Formats follow public specs where they exist
(OpenLineage RunEvent, MCP JSON-RPC, Iceberg snapshot summary, OpenAI-compatible API served by vLLM, Flink SQL).
Product-specific field and tool names are illustrative."""
import json

def j(o):
    return json.dumps(o, indent=1, ensure_ascii=False).replace('\n ', '\n  ')

def S(fmt, code, note=None):
    return {"f": fmt, "c": code, "n": note}

GENERIC = {
 "e_db_rep": S("CDC change record", j({"table": "CORE.ACCOUNTS", "op": "UPDATE", "commit_ts": "2026-11-30T07:42:11Z",
   "before": {"acct_id": 88213, "addr_line1": "Villa 12"}, "after": {"acct_id": 88213, "addr_line1": "Apt 1405"}})),
 "e_int_ice": S("Iceberg snapshot summary", j({"operation": "append", "added-data-files": "12", "added-records": "48211",
   "total-records": "91822310", "snapshot-id": 6214790233018845117})),
 "e_read": S("Same snapshot, three engines", "-- Presto, Spark and Db2 read one copy\nSELECT * FROM silver.transactions\n  FOR VERSION AS OF 6214790233018845117;"),
 "e_int_lin": S("OpenLineage RunEvent", j({"eventType": "COMPLETE", "eventTime": "2026-11-30T02:14:08Z",
   "run": {"runId": "0193f6c2-7a1e-7d40-9c55-2f1e0b6a9d31"}, "job": {"namespace": "wxdi", "name": "nightly_core_load"},
   "inputs": [{"namespace": "db2://core", "name": "CORE.TRANSACTIONS"}],
   "outputs": [{"namespace": "iceberg://lakehouse", "name": "silver.transactions"}]})),
 "e_wxd_lin": S("OpenLineage RunEvent from a query", j({"eventType": "COMPLETE", "job": {"namespace": "presto://wxd", "name": "ctas_daily_summary"},
   "inputs": [{"namespace": "iceberg://lakehouse", "name": "silver.transactions"}],
   "outputs": [{"namespace": "iceberg://lakehouse", "name": "gold.daily_summary"}]})),
 "e_dph": S("Data product contract", j({"product": "customer-360", "version": "1.3", "owner": "data-office",
   "contract": {"freshness": "daily by 06:00", "quality_min": 0.95, "personal_data": "masked"},
   "delivery": "direct access in watsonx.data"})),
 "e_dmcp_orch": S("MCP tools/call", "→ " + json.dumps({"jsonrpc": "2.0", "id": 7, "method": "tools/call",
   "params": {"name": "search_assets", "arguments": {"query": "monthly revenue"}}}) +
   "\n← gold.monthly_revenue\n  term: Recognised revenue (finance glossary)\n  quality: 0.97   lineage: 4 hops\n  rule: mask customer columns for non-finance roles",
   "Tool names are illustrative."),
 "e_wxd_people": S("SQL through Presto", "SELECT region, SUM(amount) AS total\nFROM gold.daily_summary\nWHERE day >= current_date - INTERVAL '7' DAY\nGROUP BY region;"),
 "e_orch_wxd": S("Agent query under its own identity", "-- runs as service ID agent:assistant-01\nSELECT status, last_update\nFROM gold.case_status\nWHERE entity_id = 'ent-40921';\n-- masking rules for agent:assistant-01 apply"),
 "e_gov_orch": S("Agent activity linked to risk", j({"agent": "assistant-01", "event": "tool_call", "tool": "score",
   "model": "risk-model v4.2", "risk": "R-114 unfair outcome", "control": "C-31 human review", "status": "within tolerance"}),
   "Field names are illustrative."),
 "e_read1": None, "e_read2": None, "e_read3": None,
}

# Per-industry ingredients for the templated connections
ING = {
 "aviation": dict(
  topic="aircraft.health", key="A6-ZZB",
  value={"tail": "A6-ZZB", "flight": "ZZ118", "ata": "21-31", "message": "PACK 2 FAULT", "phase": "cruise", "eta": "08:05", "ts": "2026-11-30T06:12:40Z"},
  flink="SELECT h.tail, r.next_flight, c.pax_at_risk\nFROM aircraft_health AS h\nJOIN rotation FOR SYSTEM_TIME AS OF h.proc_time AS r\n  ON h.tail = r.tail\nJOIN connections FOR SYSTEM_TIME AS OF h.proc_time AS c\n  ON r.flight = c.flight\nWHERE h.mel_category IN ('A', 'B');",
  alert={"alert": "aircraft_swap_needed", "tail": "A6-ZZB", "next_flight": "ZZ305", "pax_at_risk": 41, "spare": "A6-ZZK", "reasons": ["MEL item 21-31-02", "next sector over 6 h", "41 tight connections"]},
  table="ops.aircraft_health", state={"tail": "A6-ZZB", "status": "swap_proposed", "spare": "A6-ZZK", "rebooked": 29, "pending": 12},
  ztopic="z.crew.rosters", zval={"source": "Db2 for z/OS", "table": "ROSTER", "op": "U", "crew_id": "C-20931", "duty_end": "14:30"},
  src={"source": "loyalty", "source_id": "FF-4410982", "name": "Lina Farouk", "tier": "Gold", "ssr": "WCHR"},
  ent={"entity_id": "pax-5120", "type": "passenger", "name": "Lina Farouk", "records": [{"source": "reservations", "id": "PNR K7QX2L"}, {"source": "loyalty", "id": "FF-4410982"}, {"source": "dcs", "id": "BP-118-14C"}], "confidence": 0.95},
  rule=("mask passport unless group passenger_services", "SELECT flight, passenger, passport_no\nFROM gold.connections WHERE flight = 'ZZ305';",
        [("ops_control", "ZZ305 | •••••• | P•••••21"), ("passenger_services", "ZZ305 | Lina Farouk | P4400121")]),
  doc={"id": "MEL-21-31-02", "cls": "Minimum equipment list", "acl": "maintenance-control", "query": "dispatch with one pack inoperative", "passage": "One pack may be inoperative provided flight level is limited to…"},
  model={"name": "component-reliability", "ver": "3.0", "use": "Unscheduled removal forecasts", "risk": "Medium", "metrics": {"recall": 0.86}},
  chat=("Can A6-ZZB operate ZZ305?", "Not as planned. MEL 21-31-02 limits the flight level, and ZZ305 is a 6-hour sector. Spare A6-ZZK is free from 09:10; 29 of 41 connecting passengers are already rebooked. Sources: aircraft health 06:12, MEL-21-31-02."),
 ),
 "airport": dict(
  topic="acdm.milestones", key="ZZ431-20261130",
  value={"flight": "ZZ431", "milestone": "ELDT", "planned": "07:55", "estimated": "08:40", "stand": "C14", "connecting_pax": 63},
  flink="SELECT m.flight, p.stand, p.next_flight\nFROM milestones AS m\nJOIN stand_plan FOR SYSTEM_TIME AS OF m.proc_time AS p\n  ON m.flight = p.flight\nWHERE m.estimated > p.next_on_block;",
  alert={"alert": "stand_conflict", "stand": "C14", "flights": ["ZZ431", "ZZ208"], "overlap_min": 25},
  table="ops.acdm_milestones", state={"stand": "C14", "conflict": True, "options": ["C16", "D02"]},
  ztopic="z.legacy.resources", zval={"source": "Db2 for z/OS", "table": "RES", "op": "U", "resource": "BELT-07", "status": "down"},
  src={"source": "loyalty", "source_id": "L-90031", "name": "Lina Farouk", "prm": "WCHR"},
  ent={"entity_id": "pax-5120", "type": "passenger", "records": [{"source": "loyalty", "id": "L-90031"}, {"source": "retail", "id": "R-118"}, {"source": "prm", "id": "P-77"}], "confidence": 0.93},
  rule=("ops sees counts, not names", "SELECT flight, passenger, document_no\nFROM gold.connections WHERE flight = 'ZZ431';",
        [("ops_center", "ZZ431 | •••••• | P•••••21"), ("prm_service", "ZZ431 | Lina Farouk | P4400121")]),
  doc={"id": "SOP-OPS-112", "cls": "Stand allocation SOP", "acl": "ops", "query": "remote stand for wide-body", "passage": "Wide-body aircraft may use remote stands D01 to D04 when…"},
  model={"name": "pax-flow", "ver": "2.0", "use": "Security lane staffing", "risk": "Low", "metrics": {"mape": 0.07}},
  chat=("Where should ZZ431 park?", "Stand C16 is free from 08:30 and fits the aircraft. C14 overlaps ZZ208 by 25 minutes. Source: stand plan, SOP-OPS-112."),
 ),
 "transportation": dict(
  topic="vehicle.positions", key="train-2214",
  value={"vehicle": "train-2214", "line": "L2", "trip": "L2-0742", "next_stop": "Central", "delay_s": 410, "signal": "S-118 FAIL", "ts": "2026-11-30T07:42:09Z"},
  flink="SELECT line, next_stop, AVG(delay_s) AS avg_delay\nFROM TABLE(TUMBLE(TABLE vehicle_positions,\n  DESCRIPTOR(ts), INTERVAL '5' MINUTES))\nGROUP BY line, next_stop, window_start, window_end\nHAVING AVG(delay_s) > 180;",
  alert={"alert": "line_disruption", "line": "L2", "segment": "Harbour to Central", "trips_affected": 14, "travellers_est": 5200, "reasons": ["signal S-118 failure", "headway over 12 min", "platform crowding at Central"]},
  table="network.vehicle_positions", state={"line": "L2", "status": "disrupted", "bus_bridge": "proposed", "eta_clear": "09:10"},
  ztopic="z.ticketing.fares", zval={"source": "Db2 for z/OS", "table": "FARE", "op": "I", "card_hash": "4be1…", "stop": "Central"},
  src={"source": "travel_card", "source_id": "TC-77120", "name": "Omar Haddad", "card_no": "6014 •••• 4512"},
  ent={"entity_id": "trv-1192", "type": "traveller", "name": "Omar Haddad", "records": [{"source": "travel_card", "id": "TC-77120"}, {"source": "app", "id": "APP-20931"}, {"source": "crm", "id": "CR-4410"}], "confidence": 0.94},
  rule=("mask card number unless group customer_service", "SELECT trip, card_no, tap_time\nFROM gold.journeys WHERE trip = 'L2-0742' LIMIT 1;",
        [("planning", "L2-0742 | •••• •••• 4512 | 07:31"), ("customer_service", "L2-0742 | 6014 0000 0000 4512 | 07:31")]),
  doc={"id": "OPR-L2-07", "cls": "Operating rule", "acl": "control-room", "query": "bus bridge for signal failure", "passage": "When a signal failure blocks the Harbour to Central segment for more than 20 minutes, request a bus bridge…"},
  model={"name": "ridership-forecast", "ver": "1.6", "use": "Timetable and capacity planning", "risk": "Low", "metrics": {"mape": 0.08}},
  chat=("What do we do about line 2?", "Signal S-118 has failed between Harbour and Central. 14 trips are affected. Rule OPR-L2-07 applies after 20 minutes: request a bus bridge. Source: live network state, OPR-L2-07."),
 ),
}

import screens as _scr
for _k, _v in _scr.GENERIC.items():
    if GENERIC.get(_k): GENERIC[_k].update(_v)

def industry_samples(ind):
    g = ING[ind]
    rule_t, rule_q, rows = g["rule"]
    d = g["doc"]; m = g["model"]
    out = {
     "e_evt_conn": S("Kafka record, value in Avro via Schema Registry", f"topic: {g['topic']}\nkey:   {g['key']}\nvalue: " + j(g["value"])),
     "e_cf1": S("Connector writes to a topic", f"connector: source-{g['topic'].split('.')[0]}\ntopic: {g['topic']}  partition 3\noffset: 918204  status: RUNNING"),
     "e_z_dg": S("CDC from IBM Z into Kafka", f"topic: {g['ztopic']}\nvalue: " + j(g["zval"])),
     "e_cf2": S("Flink SQL over the topic", g["flink"]),
     "e_cf3": S("Tableflow materialization", f"topic {g['topic']}\n  → Iceberg table {g['table']}\nschema: from Schema Registry\ncommits: continuous"),
     "e_flink_rtce": S("Derived event from Flink", j(g["alert"])),
     "e_rtce_orch": S("MCP tools/call for live state", "→ " + json.dumps({"jsonrpc": "2.0", "id": 3, "method": "tools/call",
        "params": {"name": "get_current_state", "arguments": {"key": g["key"]}}}) + "\n← " + json.dumps(g["state"]), "Tool names are illustrative."),
     "e_tf_ext": S("Presto query on a Tableflow table, no copy", f"SELECT *\nFROM tableflow.{g['table']}\nWHERE ts > current_date - INTERVAL '30' DAY\nLIMIT 100;", "Catalog names are illustrative."),
     "e_crm_mdm": S("Source record sent to MDM", j(g["src"])),
     "e_mdm_orch": S("Entity API response", f"GET /entities/{g['ent']['type']}/{g['ent']['entity_id']}\n" + j(g["ent"]), "Path and fields are illustrative."),
     "e_mdm_gold": S("Row in the curated zone", j({"entity_id": g["ent"]["entity_id"], "type": g["ent"]["type"], "source_count": len(g["ent"]["records"]), "updated": "2026-11-30"})),
     "e_rules": S("Data protection rule at query time", f"rule: {rule_t}\n{rule_q}\n" + "\n".join(f"{who:<14}→ {val}" for who, val in rows)),
     "e_cc_udi": S("Document handed to the pipeline", j({"doc_id": d["id"], "class": d["cls"], "acl": [d["acl"]], "retention": "per records schedule"})),
     "e_int_milvus": S("Chunk and embedding into Milvus", j({"collection": d["cls"].lower().replace(" ", "_"), "id": d["id"] + "#c3", "text": d["passage"], "vector": "[0.0132, -0.0441, 0.0897, …]", "source_doc": d["id"]})),
     "e_cc_orch": S("MCP call to Content Cortex", "→ " + json.dumps({"jsonrpc": "2.0", "id": 9, "method": "tools/call",
        "params": {"name": "search_documents", "arguments": {"query": d["query"], "doc": d["id"]}}}) +
        f"\n← 3 passages, access checked for role {d['acl']}\n  \"{d['passage']}\"", "Tool names are illustrative."),
     "e_models_gov": S("Inventory and factsheet entry", j({"model": m["name"], "version": m["ver"], "source": "OpenShift AI model registry",
        "use_case": m["use"], "risk_rating": m["risk"], "approved": True, "metrics": m["metrics"]}), "Field names are illustrative."),
     "e_models_orch": S("OpenAI-compatible request served by vLLM", "POST /v1/chat/completions\n" + j({"model": m["name"] + "-" + m["ver"],
        "messages": [{"role": "user", "content": g["chat"][0]}], "max_tokens": 300})),
     "e_orch_people": S("Agent answer with sources", f"user:  {g['chat'][0]}\nagent: {g['chat'][1]}"),
    }
    for _k, _v in _scr.industry(ind, g).items():
        if out.get(_k): out[_k].update(_v)
    return out
