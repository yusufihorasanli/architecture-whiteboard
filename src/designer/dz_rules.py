"""Designer knowledge that the use cases do not carry on their own.

The recommended connections come from the use cases in cust_content.py: every hop a use case's
data takes, and every parallel control link, is a connection the designer knows and explains.
This file adds what a use case cannot say: what a block depends on, connections to avoid and why,
and where a block runs when it differs from its product's deployment options.

Block ids are cust_model.NODES ids; "sys" is a customer system of record and "chan" a group of
customers, partners or staff.
"""

# DEPS: block -> [(other block, "need" or "want", why)]. "a|b" means either block satisfies it.
# need: the block does not work, or is not safe, without the other. want: most designs add it.
DEPS = {
    "ai_orch": [("ai_gov", "need", "Every agent is registered, evaluated and watched in watsonx.governance before it reaches production, and its code is scanned against the OWASP Top 10 for agentic applications."),
                ("pl_vault", "need", "Each agent gets its own identity and short-lived credentials for every tool, so access can be revoked in real time and no password sits in a tool."),
                ("in_ctx|da_intel|in_cp4i", "want", "Agents act on governed context: live state from real-time context, governed data from watsonx.data intelligence, or business systems through managed APIs."),
                ("pl_id", "want", "Customers and staff sign in through Verify, and the agent acts with the signed-in person's rights."),
                ("op_kube", "want", "Kubecost shows what each agent costs to run, per team.")],
    "ai_rhai": [("ai_gov", "need", "Every model, from any provider, is registered and evaluated before production and monitored for drift and fairness after it."),
                ("pl_ocp", "want", "Red Hat AI serves models on OpenShift, which keeps an in-country option open.")],
    "ai_gov": [("ai_orch|ai_rhai", "want", "Governance needs agents or models to govern.")],
    "au_flow": [("au_odm", "want", "Rules the business owns sit in ODM, so a workflow asks for a decision instead of hard-coding it.")],
    "au_opt": [("au_flow|ai_orch", "want", "A plan only changes the operation when a person approves it in a workflow or an agent proposes it.")],
    "mx_monitor": [("mx_manage", "need", "Condition data ends as planned work: Monitor raises the anomaly, Manage holds the asset and its work order.")],
    "mx_predict": [("mx_manage", "need", "Health and Predict score assets from Manage's asset register and work history."),
                   ("mx_monitor", "want", "Live condition from Monitor sharpens the health score and the failure prediction.")],
    "mx_mvi": [("mx_manage", "need", "Defects found in images are raised as work in Manage."),
               ("pl_scale", "want", "Storage Scale holds inspection images and video close to the servers that train and score the models.")],
    "mx_ai": [("mx_manage", "need", "Maximo AI reads and drafts work in Manage, and its MCP server lets other agents call Manage.")],
    "in_ctx": [("in_cf", "need", "Real-time context keeps the latest state from event streams in IBM Confluent.")],
    "in_cf": [("da_wxd", "want", "Tableflow lands topics as Iceberg tables in watsonx.data, so the history is queryable without a copy job.")],
    "da_int": [("da_wxd", "want", "Pipelines land curated tables in the watsonx.data lakehouse.")],
    "da_wxd": [("da_intel", "want", "Protection rules from watsonx.data intelligence mask and filter data at query time, for people and agents alike."),
               ("pl_fusion", "want", "Fusion backs up the data services and recovers them in another site.")],
    "da_intel": [("da_wxd|da_int", "want", "The catalog governs tables and pipelines; it needs data to govern.")],
    "da_esg": [("da_int|da_wxd", "want", "Emissions data traced back to meters and fuel records comes through governed pipelines.")],
    "op_concert": [("au_it", "want", "Concert links incidents to the change that caused them using Instana traces and automation runs.")],
    "op_kube": [("pl_ocp", "want", "Kubecost allocates Kubernetes and OpenShift cost to namespaces, workloads and teams.")],
    "pl_fusion": [("pl_ocp", "need", "Fusion provides storage, backup and disaster recovery for OpenShift.")],
    "pl_sov": [("pl_ocp", "need", "IBM Sovereign Core is built on Red Hat OpenShift."), ("pl_fusion", "want", "Sovereign Core runs on IBM Fusion as one supported foundation.")],
    "in_b2b": [("in_cp4i|in_cf", "want", "Partner messages feed the same APIs and events as everything else, so nobody builds a point-to-point feed again.")],
}

# AVOID: (from, to, why, route[, instead]). route lists the blocks to go through instead (may be empty when the advice is to not connect).
# instead, when given, is (from, to, name, what): the connection to draw in its place; a generic block gets the name and what.
AVOID = [
    ("in_cf", "mx_monitor", "Equipment data goes straight into Maximo Monitor through its own connectors: Edge Data Collector for OPC UA, MQTT gateways, OSIsoft PI or REST. At container terminals the equipment data follows the TIC 4.0 standard. Do not put IBM Confluent between equipment and Maximo; Confluent carries operational events that many systems share.", [],
     ("sys", "mx_monitor", "Equipment and sensors", "OT and IoT telemetry")),
    ("sys", "in_cf", "Only when the system sends operational events many consumers share (vessel, gate, flight, passenger, cargo). Equipment telemetry for asset condition goes straight into Maximo Monitor instead.", []),
    ("au_flow", "mx_manage", "Work order creation and approval run in the Manage workflow, not in Business Automation Workflow. Use Workflow only for work outside Maximo, such as operations decisions, customer cases and readiness gates.", []),
    ("au_opt", "mx_manage", "Maintenance windows are scheduled with Maximo Scheduler inside Manage. Decision Optimization plans berths, stands, crews and tail swaps.", []),
    ("ai_orch", "sys", "Agents do not reach systems of record with stored passwords. They call tools: managed APIs in Cloud Pak for Integration, or MCP servers that act with the calling person's rights.", ["in_cp4i"]),
    ("ai_orch", "da_wxd", "Agents read governed data, so the rules that apply to people apply to agents too. Go through watsonx.data intelligence's MCP server, which applies the protection rules.", ["da_intel"]),
    ("sys", "ai_orch", "Systems do not call agents directly. Their events reach agents through IBM Confluent and real-time context, or a workflow starts the agent.", ["in_cf", "in_ctx"]),
    ("ai_rhai", "chan", "Models do not answer customers on their own. An agent in watsonx Orchestrate calls the model, applies guardrails and records what it did.", ["ai_orch"]),
    ("sys", "da_wxd", "Data reaches the lakehouse through watsonx.data integration (replication, batch, streams) or as events through Confluent Tableflow, so every load is observed and reported as lineage.", ["da_int"]),
]

# Where a block runs, when it differs from the union of its products' deployment options.
# runs: "both", "cloud" or "self". text and src (title, url) are shown in the guide.
RUNS = {
    "in_ctx": dict(runs="cloud", text="The Real-Time Context Engine is a managed service in Confluent Cloud only. Self-managed, a Flink job on Confluent Platform keeps the latest state in a serving store, and agents reach it through MCP tools you expose.",
                   src=("Real-Time Context Engine, Confluent", "https://www.confluent.io/product/real-time-context-engine/"),
                   alt="Flink keeping live state, behind your own MCP tools"),
    "in_cf": dict(runs="both", text="Confluent Cloud, or Confluent Platform on OpenShift, on premises or in-country. Tableflow is Confluent Cloud only; self-managed, a Kafka Connect Iceberg sink connector writes topics into watsonx.data through its Iceberg REST catalog.",
                  src=("Tableflow in Confluent Cloud, Confluent documentation", "https://docs.confluent.io/cloud/current/topics/tableflow/overview.html")),
}
