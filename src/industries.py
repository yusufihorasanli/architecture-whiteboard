"""Industry readings: same nodes and edges, different labels, roles, regulations, tours and sample payloads."""

from regs import U as R, REGS, TEXT_FIX, reg, SECURE

def T(id, name, q, who, intro, steps):
    return dict(id=id, name=name, q=q, who=who, intro=intro, steps=steps)

INDUSTRIES = []

INDUSTRIES.append(dict(id="aviation", name="Aviation",
 sum="An airline: aircraft and flight events in real time, one passenger across reservations and loyalty, and technical manuals that agents read under access rules.",
 labels={"src_db": ("Flight operations", "schedules, crew, reservations"), "p_cc": ("IBM Content Cortex", "manuals, tech logs, MEL"),
  "src_evt": ("Aircraft events", "ACARS, aircraft health, OOOI"), "src_z": ("Legacy airline systems", "Db2, IMS, VSAM, if any"),
  "src_crm": ("Passenger records", "reservations, loyalty, DCS"), "pe_bi": ("Operations control center", "SQL through Presto"),
  "pe_ds": ("Reliability models", "delays, components, Spark"), "pe_biz": ("Controllers, crew and passenger apps", "data products, agent chat"),
  "mdm_ent": ("Master entities", "one passenger, one aircraft"), "wx_gold": ("Curated zone", "on-time, reliability and passenger data products")},
 roles={"p_cf": "Carries aircraft health messages and flight milestones to Flink while the aircraft is still in the air.",
  "p_mdm": "Links the same passenger across reservations, loyalty and departure control, and the same aircraft across operations and maintenance.",
  "p_cc": "Holds maintenance manuals, the minimum equipment list and tech logs that operations agents read in place over MCP.",
  "di_dpr": "Masks passport and contact details for users who only need flight-level counts."},
 regs=[],
 tours=[
  T("avdisrupt", "Disruption recovery", "Which connections will this aircraft fault break, and can we rebook passengers before they land?", "Operations control center",
    "You will follow an aircraft health message through Kafka and Flink to an operations agent, then into the lakehouse for history.", [
    ("Capture the events", "ACARS and aircraft health messages arrive through Kafka Connect. IBM Data Gate for Confluent streams crew and schedule changes from Db2 for z/OS into Kafka topics, so both sit on the same event log.", ["src_evt", "src_z", "cf_conn", "cf_dg", "cf_kafka"], ["e_evt_conn", "e_z_dg", "e_cf1"]),
    ("Enforce data contracts", "Schema Registry keeps the schema for each topic and rejects producers whose messages do not match it.", ["cf_sr", "cf_kafka"], []),
    ("See the knock-on effect", "Flink joins the fault with the aircraft rotation, crew duty limits and connecting passengers, and flags the flights at risk as each message arrives.", ["cf_kafka", "cf_flink"], ["e_cf2"]),
    ("Give the controller live state", "The Real-Time Context Engine serves the live disruption state over MCP to an Orchestrate agent, which proposes an aircraft swap and rebookings for the controller to approve.", ["cf_flink", "cf_rtce", "or_mcp", "or_agents", "pe_biz"], ["e_flink_rtce", "e_rtce_orch", "e_orch_people"]),
    ("Analyze history in place", "Tableflow keeps the topics as Iceberg tables. watsonx.data registers them as an external catalog, and Presto or Spark query them with nothing copied.", ["cf_tf", "wx_ext", "wx_presto", "wx_spark"], ["e_cf3", "e_tf_ext", "e_read", "e_read1", "e_read2"]),
  ]),
  T("avpassenger", "One passenger", "Is the passenger in seat 14C the same one who holds a gold loyalty card and needs wheelchair assistance?", "Customer and loyalty teams",
    "You will follow passenger records from reservations, loyalty and departure control into one master passenger that apps and agents can rely on.", [
    ("Load passenger records", "Engineers load records from reservations, loyalty and departure control into IBM Master Data Management, each with its own ID.", ["src_crm", "mdm_match"], ["e_crm_mdm"]),
    ("Profile and map", "MDM generates a data model from each new source. Profiling, automapping and quality workflows run through watsonx.data intelligence.", ["mdm_match", "di_cat", "di_dq"], []),
    ("Match into one passenger", "The matching engine resolves spelling variants and duplicate profiles into one passenger. Stewards review uncertain pairs before a merge goes live.", ["mdm_match", "mdm_ent"], []),
    ("Publish the golden record", "A flow lands the entities in the curated zone, and protection rules mask passport and contact details for anyone outside passenger services.", ["mdm_ent", "wx_gold", "di_dph", "di_dpr"], ["e_mdm_gold", "e_dph", "e_rules"]),
    ("Serve crew, apps and agents", "Gate agents, the passenger app and the rebooking assistant call the entity API for one passenger instead of choosing between three profiles.", ["mdm_ent", "or_agents", "pe_biz"], ["e_mdm_orch", "e_orch_people"]),
  ]),
  T("avreliability", "Reliability figure", "Where did this month's on-time performance and component reliability figure come from?", "Quality and safety assurance",
    "You will follow flight and maintenance records from the operations database to the reliability report, and see where each hop gets recorded.", [
    ("Capture changes at the source", "IBM Data Replication reads flight and maintenance changes from the operations database log with low load on the source. DataStage runs the nightly loads.", ["src_db", "in_rep", "in_batch"], ["e_db_rep"]),
    ("Land one open copy", "Pipelines write Apache Iceberg tables to object storage, registered in the metastore that Presto, Spark, Db2 and Netezza all share.", ["in_rep", "in_batch", "wx_ice", "wx_obj", "wx_meta", "wx_zones"], ["e_int_ice"]),
    ("Record what ran", "watsonx.data integration and watsonx.data emit OpenLineage events at run time, and watsonx.data intelligence joins them into one lineage graph.", ["in_obs", "di_lin", "wx_presto", "wx_spark"], ["e_int_lin", "e_wxd_lin"]),
    ("Give columns a meaning", "A data steward catalogs the tables. Glossary terms define what counts as a delay and a technical defect, and quality rules score each table.", ["di_cat", "di_dq", "wx_ice"], ["e_wxd_lin"]),
    ("Answer the auditor", "Quality assurance starts from the curated table behind the report and walks the graph back to the job run and the source table it read.", ["pe_bi", "wx_gold", "wx_presto", "di_lin", "src_db"], ["e_wxd_people"]),
  ]),
 ]))

INDUSTRIES.append(dict(id="airport", name="Airports",
 sum="An airport operator: flight and sensor events in real time, operational documents for agents, and passenger data kept apart from operations.",
 labels={"src_db": ("Operations database", "AODB, stands, resources"), "p_cc": ("IBM Content Cortex", "SOPs, incident reports"),
  "src_evt": ("Flight events", "A-CDM, bags, queues"), "src_z": ("Mainframe systems", "Db2, IMS, VSAM, if any"),
  "src_crm": ("Passenger records", "loyalty, retail, PRM"), "pe_bi": ("Airport ops center", "SQL through Presto"),
  "pe_ds": ("Forecasting models", "passenger flow, Spark"), "pe_biz": ("Ops staff and passenger apps", "data products, agent chat"),
  "mdm_ent": ("Master entities", "one passenger, one asset"), "wx_gold": ("Curated zone", "flight, passenger and asset data products")},
 roles={"p_cf": "Carries flight milestones, bag scans and queue sensors to Flink while a disruption unfolds.",
  "p_cc": "Holds SOPs and incident reports that operations agents read in place over MCP.",
  "di_dpr": "Keeps passenger identifiers masked for operational users who only need flight-level counts."},
 regs=[],
 tours=[
  T("airdisrupt", "Disruption recovery", "Which flights, stands and connections does this fog delay hit first?", "Airport operations center",
    "You will follow flight milestones and sensor events through Flink to an operations agent that proposes stand and gate changes.", [
    ("Stream the milestones", "A-CDM milestones, bag scans and queue sensors arrive through Kafka Connect into Kafka topics.", ["src_evt", "cf_conn", "cf_kafka"], ["e_evt_conn", "e_cf1"]),
    ("See the knock-on effects", "Flink joins delayed arrivals with the stand plan and connection times and flags conflicts as they form.", ["cf_kafka", "cf_flink", "cf_sr"], ["e_cf2"]),
    ("Propose the recovery", "An Orchestrate agent reads the live state over MCP and the stand allocation SOP from Content Cortex, then proposes changes for the duty manager to approve.", ["cf_rtce", "or_mcp", "or_agents", "p_cc", "pe_biz"], ["e_flink_rtce", "e_rtce_orch", "e_cc_orch", "e_orch_people"]),
    ("Review the day", "Tableflow keeps the events as Iceberg tables, and the ops center reviews the disruption in Presto without a separate export.", ["cf_tf", "wx_ext", "wx_presto", "pe_bi"], ["e_cf3", "e_tf_ext", "e_read", "e_read1", "e_wxd_people"]),
  ]),
  T("airflow", "Passenger flow", "How many security lanes do we need at 6 a.m. tomorrow?", "Terminal planning",
    "You will follow flight and queue history into a forecasting model, through registration and evaluation, to the planners who staff the lanes.", [
    ("Build the history", "Pipelines land schedules from the operations database and queue history as Iceberg tables, with lineage recorded for each run.", ["src_db", "in_batch", "wx_ice", "di_lin"], ["e_db_rep", "e_int_ice", "e_int_lin"]),
    ("Train the forecast", "Data scientists train the model with Spark and version it in the OpenShift AI model registry.", ["wx_spark", "pe_ds", "m_osai"], ["e_read2"]),
    ("Register and evaluate", "The model joins the watsonx.governance inventory, and evaluations track accuracy and drift as seasons and airline schedules change.", ["m_osai", "gv_inv", "gv_eval"], ["e_models_gov"]),
    ("Plan the lanes", "Planners see the forecast in the ops center, and an agent answers staffing questions from the same governed tables.", ["pe_bi", "or_agents", "wx_presto"], ["e_wxd_people", "e_orch_wxd", "e_models_orch"]),
  ]),
  T("airdocs", "SOPs for agents", "Can an ops agent quote the right procedure without exposing restricted documents?", "Safety and quality",
    "You will follow SOPs and incident reports from Content Cortex to an operations agent, with permissions and lineage intact.", [
    ("Govern the documents", "SOPs, manuals and incident reports live in IBM Content Cortex under its retention and access rules.", ["p_cc"], []),
    ("Answer in place", "Agents query Content Cortex over MCP, and repository security applies to every request, so restricted reports stay restricted.", ["p_cc", "or_mcp", "or_agents"], ["e_cc_orch"]),
    ("Index for retrieval", "Unstructured Data Integration turns approved manuals into embeddings in Milvus, with lineage back to each source document.", ["in_udi", "wx_milvus", "di_lin"], ["e_cc_udi", "e_int_milvus", "e_int_lin"]),
    ("Keep answers in policy", "Content guardrails block answers that cite restricted material, and the watsonx.governance inventory records which model the agent used.", ["or_guard", "gv_inv", "gv_guard"], []),
  ]),
 ]))

INDUSTRIES.append(dict(id="transportation", name="Transportation",
 sum="A public transport operator: vehicle and fare events in real time, one traveller account across cards and apps, and performance data shared with the transport authority.",
 labels={"src_db": ("Operations systems", "timetables, fleet, ticketing"), "p_cc": ("IBM Content Cortex", "rules, incident reports"),
  "src_evt": ("Network events", "vehicle GPS, fare taps, signals"), "src_z": ("Legacy systems", "Db2, IMS, VSAM, if any"),
  "src_crm": ("Traveller accounts", "travel cards, apps, CRM"), "pe_bi": ("Network control center", "SQL through Presto"),
  "pe_ds": ("Demand models", "ridership forecasts, Spark"), "pe_biz": ("Controllers and journey planner", "data products, agent chat"),
  "mdm_ent": ("Master entities", "one traveller, one vehicle, one stop"), "wx_gold": ("Curated zone", "punctuality and ridership data products")},
 roles={"p_cf": "Carries vehicle positions, signalling events and fare taps to Flink while a disruption unfolds.",
  "p_cc": "Holds operating rules and incident reports that control room agents read in place over MCP.",
  "di_dph": "Publishes punctuality and ridership data products to the transport authority and the open data portal.",
  "di_dpr": "Masks travel card numbers so planners see journeys, not people.",
  "in_remote": "Runs integration jobs inside the operational technology network, so analytics never connects to signalling directly."},
 regs=[],
 tours=[
  T("trdisrupt", "Disruption recovery", "Which trips will this signal failure delay, and what do we tell travellers now?", "Network control center",
    "You will follow vehicle and signalling events through Flink to travellers and to a control room agent that proposes a recovery.", [
    ("Stream the network", "Vehicle GPS, signalling events and fare taps arrive through Kafka Connect into Kafka topics, with a schema for each topic.", ["src_evt", "cf_conn", "cf_kafka", "cf_sr"], ["e_evt_conn", "e_cf1"]),
    ("Predict the knock-on", "Flink matches vehicle positions to the timetable, computes headways and arrival predictions per stop, and flags bunching as it forms.", ["cf_kafka", "cf_flink"], ["e_cf2"]),
    ("Propose the recovery", "An Orchestrate agent reads the live state over MCP and the operating rules from Content Cortex, then proposes a bus bridge for the controller to approve.", ["cf_rtce", "or_mcp", "or_agents", "p_cc", "pe_biz"], ["e_flink_rtce", "e_rtce_orch", "e_cc_orch", "e_orch_people"]),
    ("Review the day", "Tableflow keeps the events as Iceberg tables, and the control center reviews the disruption in Presto without a separate export.", ["cf_tf", "wx_ext", "wx_presto", "pe_bi"], ["e_cf3", "e_tf_ext", "e_read", "e_read1", "e_wxd_people"]),
  ]),
  T("trdemand", "Demand forecast", "How many trains do we need on line 2 on a rainy Monday morning?", "Network planning",
    "You will follow fare taps and timetables into a ridership model, through registration and evaluation, to the planners who build the timetable.", [
    ("Build the history", "Pipelines land timetables from the operations systems and fare tap history as Iceberg tables, with lineage recorded for each run.", ["src_db", "in_batch", "wx_ice", "di_lin"], ["e_db_rep", "e_int_ice", "e_int_lin"]),
    ("Train the forecast", "Data scientists train the ridership model with Spark and version it in the OpenShift AI model registry.", ["wx_spark", "pe_ds", "m_osai"], ["e_read2"]),
    ("Register and evaluate", "The model joins the watsonx.governance inventory, and evaluations track accuracy and drift as seasons, events and the network change.", ["m_osai", "gv_inv", "gv_eval"], ["e_models_gov"]),
    ("Plan the service", "Planners see the forecast in the control center, and an agent answers capacity questions from the same governed tables.", ["pe_bi", "or_agents", "wx_presto"], ["e_wxd_people", "e_orch_wxd", "e_models_orch"]),
  ]),
  T("trshare", "Share with the authority", "Can we give the transport authority punctuality and ridership data without handing over traveller identities?", "Data office and the transport authority",
    "You will follow journeys from travel cards into a masked data product that the authority and the open data portal subscribe to.", [
    ("Match the traveller", "Travel cards, app accounts and CRM records are matched into one traveller in IBM Master Data Management, so journeys count once.", ["src_crm", "mdm_match", "mdm_ent"], ["e_crm_mdm"]),
    ("Curate the journeys", "Refined tables link each tap to a trip and a stop; curated tables hold punctuality and ridership per line per hour.", ["mdm_ent", "wx_zones", "wx_gold"], ["e_mdm_gold"]),
    ("Mask and publish", "Protection rules remove card numbers, and the steward publishes the data product with a contract for freshness and quality.", ["di_dpr", "di_dph", "wx_gold"], ["e_rules", "e_dph"]),
    ("Prove where it came from", "The authority sees lineage from each published figure back to the source systems and job runs.", ["di_lin", "di_cat", "pe_biz"], ["e_wxd_lin"]),
  ]),
 ]))

for _I in INDUSTRIES:
    _I["regs"] = REGS[_I["id"]]
