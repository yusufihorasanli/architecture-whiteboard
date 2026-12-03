"""Shared IBM automation, data and AI architecture used by every customer view.

Layers are drawn as horizontal bands. Nodes in the IBM layers are the same for
every customer; the channel row and the systems row are relabelled per customer.
"""

# Layer id, label, short label, colour key
LAYERS = [
    ("st", "Their strategy", "Strategy", "st"),
    ("ch", "Customers, partners and staff", "Channels", "ch"),
    ("ai", "AI and agents", "AI", "ai"),
    ("au", "Automation and decisions", "Automation", "au"),
    ("in", "Integration and events", "Integration", "in"),
    ("da", "Data and governance", "Data", "da"),
    ("pl", "Hybrid platform and security", "Platform", "pl"),
    ("sy", "Customer systems of record", "Systems", "sy"),
]
IBM_LAYERS = ["ai", "au", "in", "da", "pl"]

# Whiteboard session: the order the board is drawn in, and what to draw and say at each stage.
# "{name}" is replaced with the customer's name; "{stated}" with the count of publicly named systems.
SESSION = [
    dict(l="st", t="Write down their strategy",
         draw="One sticky note per strategy pillar across the top of the board.",
         say="Start with what {name} has said in public, not with products. Every box drawn after this has to earn its place against one of these notes."),
    dict(l="sy", t="Draw what they run today",
         draw="Their systems of record along the bottom, drawn dashed because they are not IBM.",
         say="These stay the systems of record. {stated} of 5 are named in {name}\u2019s public material; the rest are typical for this kind of operator and need confirming in discovery."),
    dict(l="ch", t="Add who the work is for",
         draw="Customers, partners, authorities and staff under the strategy notes.",
         say="Every use case starts or ends with one of these groups. Design for them, not for the platform."),
    dict(l="in", t="Connect each source once",
         draw="The integration layer: IBM Confluent for events, real-time context for agents, API Connect for partners, webMethods and MQ for messages.",
         say="Events carry what happened, under a data contract, to every consumer that needs it, and land as tables for history. Nobody builds a point-to-point feed again."),
    dict(l="da", t="Keep one governed copy of the data",
         draw="The data layer: integration, the watsonx.data lakehouse, data intelligence, master data, content and emissions data.",
         say="One open copy of each table, one set of rules applied at query time, and master records for the things everyone argues about: the customer, the asset, the partner."),
    dict(l="au", t="Decide and act",
         draw="Automation: workflow for approvals, business rules, optimisation, Maximo for assets, and IT automation.",
         say="Insight only matters when it changes a decision. Rules the business owns, optimisation for hard constraints, and a person approving where it counts."),
    dict(l="ai", t="Add agents, with governance from day one",
         draw="AI: Orchestrate agents, watsonx.ai models, Red Hat AI serving and watsonx.governance.",
         say="Agents reach only the tools they are granted, and every model, from any provider, is registered and evaluated before it reaches production."),
    dict(l="pl", t="Run it anywhere, securely",
         draw="The platform: OpenShift, Vault, Guardium and Verify under everything.",
         say="The same stack runs on premises, at the edge or in a UAE cloud region, with secrets, sensitive data and identity protected the same way everywhere."),
    dict(l="trace", t="Trace each pillar to the board",
         draw="Lines from each sticky note to the building blocks it depends on.",
         say="This is the alignment test: if a pillar has no line, the architecture does not serve it yet. Select each note in turn."),
    dict(l="walk", t="Walk a use case end to end",
         draw="A numbered route from the triggering event to a decision and its record.",
         say="Pick the use case closest to the room's current pain and walk it step by step."),
]

# id: (layer, title, subtitle, description, source key)
NODES = {
    # AI
    "ai_orch": ("ai", "watsonx Orchestrate", "agents, flows, control plane",
                "Builds and runs AI agents and multi-agent flows. The agentic control plane decides which tools and data each agent may reach, records what it did and applies content guardrails.", "orch"),
    "ai_wxai": ("ai", "watsonx.ai", "Granite, time series, tuning",
                "Studio to build, tune, evaluate and deploy models: Granite language, embedding and time-series models, open models and third-party models.", "wxai"),
    "ai_rhai": ("ai", "Red Hat AI", "OpenShift AI, vLLM serving",
                "Serves and scales models, including open and third-party models, on OpenShift in the customer's own data centre or chosen cloud region.", "rhai"),
    "ai_gov": ("ai", "watsonx.governance", "inventory, evaluation, risk",
               "Registers every model and agent, including ones hosted by other providers, records factsheets and evaluations, monitors drift and quality, and maps use cases to risk controls.", "gov"),
    # Automation
    "au_flow": ("au", "Workflow and case", "Business Automation Workflow",
                "Runs the human steps: approvals, cases and hand-offs between teams, with a full audit trail. Robotic process automation covers legacy screens where no API exists.", "baw"),
    "au_odm": ("au", "Business rules", "Operational Decision Manager",
               "Keeps operational and regulatory rules outside the code so the business can change them, and returns an explained decision on every call.", "odm"),
    "au_opt": ("au", "Optimization", "Decision Optimization, CPLEX",
               "Solves planning problems with hard constraints (berths, stands, crews, staff, aircraft) and returns a feasible plan with the cost of each option.", "opt"),
    "au_max": ("au", "Maximo Application Suite", "assets, monitor, predict",
               "Enterprise asset management with monitoring, health scoring, failure prediction, inspection and mobile work for technicians.", "max"),
    "au_it": ("au", "IT automation", "Ansible, Terraform, Instana, Concert",
              "Provisions and configures the platform as code, watches application health end to end and links incidents to the change that caused them.", "itops"),
    # Integration
    "in_cf": ("in", "IBM Confluent", "Kafka, Flink, Tableflow",
              "The event backbone. Kafka carries operational events once, Flink joins and detects patterns in flight, Schema Registry enforces data contracts and Tableflow lands topics as Iceberg tables.", "cf"),
    "in_ctx": ("in", "Real-time context", "live state to agents over MCP",
               "Serves the latest state of a flight, vessel, shipment or queue to agents, so an agent reasons on what is true now rather than on last night's table.", "rtce"),
    "in_api": ("in", "API Connect", "partner and customer APIs",
               "Publishes, secures and meters APIs for customers, partners and authorities, with a developer portal and DataPower gateways.", "api"),
    "in_b2b": ("in", "webMethods and MQ", "B2B, EDI, messaging",
               "Connects packaged systems and partners: EDI and industry messages, managed file transfer and assured messaging with IBM MQ.", "wm"),
    # Data
    "da_int": ("da", "watsonx.data integration", "CDC, batch, streams, docs",
               "One control plane for replication, batch ETL, streaming pipelines and document ingestion, with data observability on every run.", "dint"),
    "da_wxd": ("da", "watsonx.data", "Iceberg lakehouse, Presto",
               "Open hybrid lakehouse. One copy of each table in Apache Iceberg, queried by Presto, Spark, Db2 or Netezza, with Milvus for vectors.", "wxd"),
    "da_intel": ("da", "watsonx.data intelligence", "catalog, lineage, protection",
                 "Business glossary, data quality, lineage, data protection rules that mask or filter data at query time, and data products with contracts. Its MCP server gives agents governed context.", "dintel"),
    "da_mdm": ("da", "Master Data Management", "one customer, asset, partner",
               "Matches records from many systems into trusted master entities: a customer, a shipper, an aircraft, a partner.", "mdm"),
    "da_cc": ("da", "Content Cortex", "manuals, SOPs, contracts",
              "Stores documents under retention and access rules, and lets agents read and act on them in place over MCP.", "cc"),
    "da_esg": ("da", "Envizi", "emissions and ESG data",
               "Collects energy, fuel and emissions data and produces ESG and emissions reporting against recognised frameworks.", "envizi"),
    # Platform
    "pl_ocp": ("pl", "Red Hat OpenShift", "hybrid, in-country",
               "Runs the self-managed stack the same way on premises, at the edge and in any cloud region, so residency choices do not force a different design.", "ocp"),
    "pl_vault": ("pl", "HashiCorp Vault", "secrets, keys, PKI",
                 "Issues short-lived credentials for every connection and agent tool, and holds encryption keys and certificates.", "vault"),
    "pl_sec": ("pl", "Guardium", "data security, quantum safe",
               "Finds and monitors sensitive data, watches AI use, and inventories cryptography so it can move to quantum-safe algorithms.", "guardium"),
    "pl_id": ("pl", "IBM Verify", "workforce and customer identity",
              "Identity and access for staff, partners and customers, including consent and identity threat detection.", "verify"),
}

# Short source list for each IBM building block (title, url)
PSRC = {
    "orch": ("IBM watsonx Orchestrate", "https://www.ibm.com/products/watsonx-orchestrate"),
    "wxai": ("IBM watsonx.ai", "https://www.ibm.com/products/watsonx-ai"),
    "rhai": ("Red Hat OpenShift AI", "https://www.redhat.com/en/products/ai/openshift-ai"),
    "gov": ("IBM watsonx.governance", "https://www.ibm.com/products/watsonx-governance"),
    "baw": ("IBM Business Automation Workflow overview, IBM Docs", "https://www.ibm.com/docs/en/baw/24.0.x?topic=24x-product-overview"),
    "odm": ("IBM Operational Decision Manager", "https://www.ibm.com/products/operational-decision-manager"),
    "opt": ("IBM Decision Optimization", "https://www.ibm.com/products/decision-optimization"),
    "max": ("IBM Maximo Application Suite", "https://www.ibm.com/products/maximo"),
    "itops": ("IBM observability solutions (Instana, Concert)", "https://ibm.com/observability"),
    "cf": ("IBM completes acquisition of Confluent, IBM Newsroom, 17 March 2026", "https://newsroom.ibm.com/2026-03-17-ibm-completes-acquisition-of-confluent,-making-real-time-data-the-engine-of-enterprise-ai-and-agents"),
    "rtce": ("Real-Time Context Engine in Confluent Intelligence, Confluent documentation", "https://docs.confluent.io/cloud/current/ai/confluent-intelligence/overview.html"),
    "api": ("IBM API Connect", "https://www.ibm.com/products/api-connect"),
    "wm": ("IBM webMethods Integration", "https://www.ibm.com/products/webmethods-integration"),
    "dint": ("watsonx.data integration overview, IBM Docs", "https://www.ibm.com/docs/SSNFH6_5.4.x/svc-welcome/wxd-integ.html"),
    "wxd": ("What's new in watsonx.data, IBM Docs", "https://dataplatform.cloud.ibm.com/docs/content/wsj/wx-data/whats_new-wdp.html?context=wxd&audience=wdp"),
    "dintel": ("IBM watsonx.data intelligence", "https://www.ibm.com/products/watsonx-data-intelligence"),
    "mdm": ("Managing master data with IBM Master Data Management, IBM Docs", "https://www.ibm.com/docs/en/DSXDOC/wsj/mdm/getting-started.html"),
    "cc": ("IBM Content Cortex", "https://www.ibm.com/products/content-cortex"),
    "envizi": ("IBM Envizi ESG Suite", "https://www.ibm.com/products/envizi"),
    "ocp": ("Red Hat OpenShift", "https://www.redhat.com/en/technologies/cloud-computing/openshift"),
    "vault": ("HashiCorp Vault", "https://www.hashicorp.com/products/vault"),
    "guardium": ("IBM Guardium Quantum Safe", "https://www.ibm.com/products/guardium-quantum-safe"),
    "verify": ("IBM Verify", "https://www.ibm.com/products/verify"),
    "govext": ("Governing external models, watsonx.governance, IBM Docs", "https://www.ibm.com/docs/en/DSXDOC/wsj/analyze-data/xgov-external-models.html"),
    "acp": ("Introducing the agentic control plane, watsonx Orchestrate, IBM", "https://www.ibm.com/new/announcements/introducing-the-agentic-control-plane"),
}
