"""The remaining whiteboard products: Red Hat OpenShift AI, Business Automation Workflow,
Operational Decision Manager, Decision Optimization, API Connect, IBM MQ, watsonx.data integration,
watsonx.data intelligence, Master Data Management, Content Cortex, Envizi, HashiCorp Vault,
Guardium, Sovereign Core and IBM Verify."""
from prod_common import C, D, own

SRC = {
    "rhoai": ("Red Hat OpenShift AI", "https://www.redhat.com/en/products/ai/openshift-ai"),
    "rhoai33": ("Red Hat OpenShift AI Self-Managed 3.3 release notes: new features", "https://docs.redhat.com/en/documentation/red_hat_openshift_ai_self-managed/3.3/html/release_notes/new-features-and-enhancements_relnotes"),
    "rhai3": ("Red Hat brings distributed AI inference to production AI workloads with Red Hat AI 3, Red Hat", "https://redhat.com/en/about/press-releases/red-hat-brings-distributed-ai-inference-production-ai-workloads-red-hat-ai-3"),
    "cp4ba": ("What's new in Cloud Pak for Business Automation 25.0.1, IBM Docs", "https://www.ibm.com/docs/SSYHZ8_25.0.1/com.ibm.dba.release/topics/con_whats_new.html"),
    "baw25": ("What's new in IBM Business Automation Workflow 25.0.1.0, IBM Docs", "https://www.ibm.com/docs/en/SS8JB4_25.x/com.ibm.wbpm.workflow.main.doc/topics/cbpm_whatsnew-25.0.1.0.html"),
    "baw": ("IBM Business Automation Workflow overview, IBM Docs", "https://www.ibm.com/docs/en/baw/24.0.x?topic=24x-product-overview"),
    "odm": ("IBM Operational Decision Manager", "https://www.ibm.com/products/operational-decision-manager"),
    "odm951": ("ODM 9.5.0.1, IBM Community, 20 December 2025", "https://community.ibm.com/community/user/blogs/antony-viaud1/2025/12/20/odm-9501"),
    "opt": ("IBM Decision Optimization", "https://www.ibm.com/products/decision-optimization"),
    "swh54": ("What's new in IBM Software Hub 5.4, IBM Docs", "https://www.ibm.com/docs/en/SSNFH6_5.4.x/hub/overview/whats-new.html"),
    "apic": ("IBM API Connect", "https://www.ibm.com/products/api-connect"),
    "apicrn": ("IBM API Connect v12.1.1.2 release notes, IBM Support", "https://www.ibm.com/support/pages/ibm%C2%AE-api-connect-v12112-now-available"),
    "mq10": ("IBM MQ 10.0 LTS is generally available, IBM Community, 11 June 2026", "https://community.ibm.com/community/user/blogs/ian-harwood1/2026/06/11/mq100ga"),
    "dint": ("watsonx.data integration overview, IBM Docs", "https://www.ibm.com/docs/SSNFH6_5.4.x/svc-welcome/wxd-integ.html"),
    "dintel": ("IBM watsonx.data intelligence", "https://www.ibm.com/products/watsonx-data-intelligence"),
    "mdm": ("Managing master data with IBM Master Data Management, IBM Docs", "https://www.ibm.com/docs/en/DSXDOC/wsj/mdm/getting-started.html"),
    "cc": ("IBM Content Cortex", "https://www.ibm.com/products/content-cortex"),
    "ccaws": ("Enable AI automation for your enterprise content with IBM Content Cortex, AWS blog", "https://aws.amazon.com/blogs/ibm-redhat/enable-ai-automation-for-your-enterprise-content-with-ibm-content-cortex/"),
    "ccgit": ("IBM Content Cortex container releases, GitHub (ibm-ecm)", "https://github.com/ibm-ecm/ibm-content-cortex-containers/releases"),
    "dvccmcp": ("Configuring MCP resources for AI agents, IBM Content Cortex documentation", "https://www.ibm.com/docs/en/content-cortex/26.0.1?topic=tasks-configuring-mcp-resources-ai-agents"),
    "envizi": ("IBM Envizi ESG Suite", "https://www.ibm.com/products/envizi"),
    "vault": ("HashiCorp Vault", "https://www.hashicorp.com/products/vault"),
    "vaultrn": ("Vault 2.x release notes, HashiCorp", "https://developer.hashicorp.com/vault/docs/updates/release-notes"),
    "vaultai": ("HashiCorp Vault Agentic IAM is now generally available, HashiCorp", "https://hashicorp.com/blog/hashicorp-vault-agentic-iam-is-now-generally-available"),
    "agentid": ("IBM introduces identity and control for AI agents, IBM Newsroom, 27 October 2026", "https://newsroom.ibm.com/2026-10-27-ibm-introduces-identity-and-control-for-ai-agents,-securing-frontier-intelligence-for-the-enterprise"),
    "dvsec": ("Secure AI agents with IBM watsonx Orchestrate, IBM Verify, and HashiCorp Vault, IBM Developer", "https://developer.ibm.com/tutorials/securing-ai-agents/"),
    "gdsc": ("IBM advances secure AI and quantum safe technology with IBM Guardium Data Security Center, IBM Newsroom", "https://newsroom.ibm.com/2024-10-22-ibm-advances-secure-ai-quantum-safe-technology-with-ibm-guardium-data-security-center"),
    "guardium": ("IBM Guardium Quantum Safe", "https://www.ibm.com/products/guardium-quantum-safe"),
    "gdocs": ("IBM Guardium Data Security Center 3.x documentation", "https://www.ibm.com/docs/en/gdsc/3.x"),
    "sov": ("IBM Sovereign Core general availability, IBM Newsroom, 5 May 2026", "https://newsroom.ibm.com/2026-05-05-think-2026-ibm-makes-digital-sovereignty-operational-with-general-availability-of-ibm-sovereign-core"),
    "verify": ("IBM Verify", "https://www.ibm.com/products/verify"),
    "ivia": ("IBM Verify Identity Access containers, IBM Verify documentation", "https://docs.verify.ibm.com/ibm-security-verify-access/docs/containers"),
}

SW_PLAT = lambda p, extra="": C(p + "_p_ocp", "Red Hat OpenShift", "via Software Hub 5.4" + extra, "Installed as a Software Hub service on OpenShift 4.16, 4.18 to 4.21.", src=["swh54"])
SAAS_HW = lambda p: C(p + "_h_cloud", "IBM-managed cloud infrastructure", "SaaS", "Runs on IBM-operated cloud infrastructure; the customer has no hardware to size.")
SW_DEPLOY = lambda p, src: [
    D(p + "_saas", "SaaS", "saas", "yes", "IBM runs the service.", own("cust", "shared", "ibm", "ibm", "ibm", "ibm", "ibm", "ibm"), src=src),
    D(p + "_onp", "On premises on IBM Software Hub", "onprem", "yes", "Customer-managed on OpenShift.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["swh54"]),
    D(p + "_cloud", "Customer-managed on cloud OpenShift", "cust-cloud", "yes", "Software Hub on ROSA, ARO or IBM Cloud.", own("cust", "cust", "cust", "cust", "cust", "rh", "cloud", "cloud"), src=["swh54"]),
]

# ================================================================== Red Hat OpenShift AI
RHOAI = {
    "id": "openshiftai", "name": "Red Hat OpenShift AI", "short": "OpenShift AI", "family": "AI and agents", "wb": ["ai_rhai"],
    "version": "3.3", "versionNote": "OpenShift AI Self-Managed 3.3 (patches to 3.3.7, September 2026), part of Red Hat AI 3; any model",
    "summary": "The customer's own AI platform on OpenShift: workbenches, pipelines, distributed training and model serving for any model, with distributed inference through llm-d and vLLM.",
    "layers": {
        "ux": [
            C("ra_u_ds", "Data scientists", "workbenches", "Notebook workbenches on chosen hardware profiles."),
            C("ra_u_app", "Applications and agents", "OpenAI-compatible endpoints", "Call served models over standard APIs."),
        ],
        "app": [
            C("ra_a_serve", "Model serving", "KServe, vLLM, llm-d", "Serves any model; llm-d distributes inference across nodes.", src=["rhai3", "rhoai33"]),
            C("ra_a_train", "Distributed training", "Kubeflow Trainer v2", "Kubeflow Trainer v2 is GA in 3.3 and replaces Training Operator v1 for PyTorch.", src=["rhoai33"], tag="new"),
            C("ra_a_pipe", "Pipelines", "data science pipelines", "Repeatable training and evaluation workflows."),
            C("ra_a_cat", "Model catalog and registry", "governed models", "Admins can hide or disallow models; public Hugging Face models deploy through hf:.", src=["rhoai33"]),
        ],
        "svc": [
            C("ra_s_hw", "Hardware profiles", "GA in 3.3", "Target accelerator or CPU nodes for workbenches, serving and pipelines.", src=["rhoai33"], tag="new"),
            C("ra_s_eval", "Evaluation and guardrails", "TrustyAI", "Model evaluation and safety checks."),
        ],
        "ops": [C("ra_o_op", "OpenShift AI operator", "components", "Installs and manages the platform components; ModelMesh and KServe Serverless mode are deprecated in 3.3.", src=["rhoai33"])],
        "data": [C("ra_d_obj", "S3 object storage", "models and artefacts", "Model weights, pipeline artefacts and datasets.")],
        "plat": [C("ra_p_ocp", "Red Hat OpenShift", "self-managed or cloud service", "Runs on OpenShift; also available as a cloud service.", src=["rhoai"])],
        "infra": [C("ra_i_any", "On premises, cloud or edge", "in-country", "Wherever OpenShift runs, including sovereign environments.")],
        "hw": [
            C("ra_h_gpu", "Accelerators", "NVIDIA, AMD, Intel Gaudi, IBM Spyre", "vLLM-Gaudi 1.23 and IBM Spyre on Power are supported in 3.3.", src=["rhoai33"]),
        ],
    },
    "deploy": [
        D("ra_self", "Self-managed on OpenShift", "onprem", "yes", "Customer runs platform and models.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["rhoai"]),
        D("ra_cloud", "Cloud service", "managed", "yes", "Red Hat-managed service on a managed OpenShift.", own("cust", "cust", "rh", "rh", "cust", "rh", "cloud", "cloud"), src=["rhoai"]),
        D("ra_power", "IBM Power with Spyre", "power", "yes", "Model serving with Spyre on Power is GA in 3.3.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["rhoai33"]),
    ],
    "traces": [], "facts": [("OpenShift AI", "3.3", "rhoai33")], "notes": ["Every customer chooses its own models."], "src": SRC,
}

# ================================================================== Business Automation Workflow
BAW = {
    "id": "baw", "name": "IBM Business Automation Workflow", "short": "Business Automation Workflow", "family": "Automation and decisions", "wb": ["au_flow"],
    "version": "25.0.1", "versionNote": "BAW 25.0.1.0 in Cloud Pak for Business Automation 25.0.1 (GA December 2025)",
    "summary": "Workflow and case management for human work outside Maximo: approvals, cases and hand-offs with a full audit trail, now able to call watsonx Orchestrate agents.",
    "layers": {
        "ux": [
            C("bw_u_wp", "Workplace", "task users", "Task lists, cases and Workplace Assistant.", src=["baw25"]),
            C("bw_u_auth", "Process authors", "Workflow Center", "Model processes and cases; AI Authoring Assistant in tech preview.", src=["baw25"]),
        ],
        "app": [
            C("bw_a_proc", "Processes", "BPMN", "Human and system steps with SLAs."),
            C("bw_a_case", "Case management", "case builder", "Unstructured work with saved searches in 25.0.1.", src=["baw25"]),
            C("bw_a_agent", "Agent invocation", "watsonx Orchestrate", "Workflows invoke Orchestrate agents in 25.0.1.", src=["baw25"], tag="new"),
        ],
        "svc": [
            C("bw_s_mq", "Automation services", "REST and MQ", "Publish MQ-based automation services in 25.0.1.", src=["baw25"]),
            C("bw_s_bai", "Business Automation Insights", "dashboards", "Business Performance Center dashboards.", src=["cp4ba"]),
        ],
        "ops": [C("bw_o_cp4ba", "CP4BA operator", "25.0.1", "Deploys capabilities; rolling updates and Instana observability; Platform UI 6.2.2.", src=["cp4ba"])],
        "data": [
            C("bw_d_db", "Process database", "PostgreSQL or Db2", "Process state and history; EDB Postgres no longer supported in 25.0.1.", src=["cp4ba"]),
            C("bw_d_fn", "FileNet content store", "case documents", "Case and document storage.", src=["cp4ba"]),
        ],
        "plat": [C("bw_p_ocp", "Red Hat OpenShift", "foundational services 4.15", "Cloud Pak foundational services 4.15.", src=["cp4ba"])],
        "infra": [C("bw_i_any", "On premises or cloud", "customer managed", "Also available as traditional software.", src=["baw"])],
        "hw": [C("bw_h_x86", "x86-64 nodes", "workers", "Sized by users and process volume.")],
    },
    "deploy": [
        D("bw_cp4ba", "Cloud Pak for Business Automation on OpenShift", "cust-cloud", "yes", "Customer-managed containers.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["cp4ba"]),
        D("bw_trad", "Traditional software", "onprem", "yes", "Installed on application servers.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["baw"]),
    ],
    "traces": [], "facts": [("BAW", "25.0.1.0", "baw25"), ("CP4BA", "25.0.1", "cp4ba")],
    "notes": ["Maintenance approvals stay in the Maximo Manage workflow; this product carries work outside Maximo."], "src": SRC,
}

# ================================================================== ODM
ODM = {
    "id": "odm", "name": "IBM Operational Decision Manager", "short": "ODM", "family": "Automation and decisions", "wb": ["au_odm"],
    "version": "9.5", "versionNote": "ODM 9.5.0 in CP4BA 25.0.1; fix pack 9.5.0.1 on 11 December 2025",
    "summary": "Business rules outside the code: the business edits rules in Decision Center and applications get an explained decision on every call, also as MCP tools for agents.",
    "layers": {
        "ux": [
            C("od_u_biz", "Business users", "Decision Center", "Author and test rules and decision tables.", src=["odm951"]),
            C("od_u_dev", "Developers", "Rule Designer", "Eclipse-based modelling of rulesets.", src=["odm951"]),
            C("od_u_agent", "AI agents", "ODM MCP server", "Decision services as MCP tools for watsonx Orchestrate and other agents.", src=["odm951"], tag="new"),
        ],
        "app": [
            C("od_a_dc", "Decision Center", "governance", "Versioning, releases and testing of rules.", src=["odm951"]),
            C("od_a_ds", "Decision Server Rules", "runtime", "Executes rulesets as decision services; engine 1.90 in 9.5.", src=["cp4ba", "odm951"]),
        ],
        "svc": [C("od_s_api", "Decision service APIs", "REST, JSON", "Stateless calls that return the decision and its trace.")],
        "ops": [C("od_o_k8s", "Containers", "HPA, topology spread", "Horizontal Pod Autoscaling, topology spread and rolling updates on certified Kubernetes.", src=["odm951"])],
        "data": [C("od_d_db", "Rule repository database", "Decision Center", "Rule projects and history.")],
        "plat": [C("od_p_ocp", "OpenShift or Kubernetes", "certified", "Through CP4BA or standalone containers.", src=["cp4ba", "odm951"])],
        "infra": [C("od_i_any", "On premises or cloud", "customer managed", "Close to the calling applications.")],
        "hw": [C("od_h_x86", "x86-64 nodes", "runtime", "Sized by decision throughput and ruleset size.")],
    },
    "deploy": [
        D("od_cont", "Containers on OpenShift or Kubernetes", "cust-cloud", "yes", "Customer-managed.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["odm951"]),
    ],
    "traces": [], "facts": [("ODM", "9.5.0.1", "odm951")], "notes": [], "src": SRC,
}

# ================================================================== Decision Optimization
DO = {
    "id": "decisionopt", "name": "IBM Decision Optimization (CPLEX)", "short": "Decision Optimization", "family": "Automation and decisions", "wb": ["au_opt"],
    "version": "13.0.0 (Software Hub 5.4)", "versionNote": "Decision Optimization 13.0.0 on Software Hub 5.4; CPLEX engine",
    "summary": "Prescriptive optimisation for plans with hard constraints (berths, stands, crews, aircraft): models solved by CPLEX and deployed as services.",
    "layers": {
        "ux": [C("do_u_mod", "Modellers and planners", "experiments, notebooks", "Build models with the modelling assistant, Python (docplex) or OPL, and compare scenarios.")],
        "app": [
            C("do_a_exp", "Experiments and scenarios", "what-if", "Compare plans and their costs."),
            C("do_a_cplex", "CPLEX solver", "LP, MIP, CP", "Linear, mixed-integer and constraint programming."),
        ],
        "svc": [C("do_s_dep", "Deployed models", "REST jobs", "Models deployed as job services that applications call.")],
        "ops": [C("do_o_svc", "Software Hub service", "13.0.0", "Installed with cpd-cli.", src=["swh54"])],
        "data": [C("do_d_in", "Input and output tables", "per job", "Scenario data in and plan out.")],
        "plat": [SW_PLAT("do")],
        "infra": [C("do_i_any", "SaaS or customer OpenShift", "managed or self", "IBM Cloud or on premises.", src=["opt"])],
        "hw": [C("do_h_cpu", "CPU-heavy nodes", "solver", "Solve time scales with cores and memory.")],
    },
    "deploy": SW_DEPLOY("do", ["opt"]),
    "traces": [], "facts": [("Decision Optimization", "13.0.0", "swh54")],
    "notes": ["Maintenance scheduling stays in Maximo Scheduler; this product plans operations outside Maximo."], "src": SRC,
}

# ================================================================== API Connect
APIC = {
    "id": "apiconnect", "name": "IBM API Connect", "short": "API Connect", "family": "Integration and events", "wb": ["in_api"],
    "version": "12.1.1", "versionNote": "API Connect 12.1.1.2 (August 2026); SaaS and software",
    "summary": "Full API lifecycle: design, publish, secure and meter APIs for customers, partners and authorities, with a developer portal and gateways close to the back ends.",
    "layers": {
        "ux": [
            C("ac_u_prov", "API providers", "API Manager", "Products, plans and lifecycle."),
            C("ac_u_cons", "Partner developers", "Developer Portal", "Self-service sign-up, keys and docs.", src=["apicrn"]),
        ],
        "app": [
            C("ac_a_mgmt", "Management subsystem", "API Manager, Cloud Manager", "Configuration, catalogs and lifecycle.", src=["apicrn"]),
            C("ac_a_portal", "Developer Portal", "CMS portal", "Partner-facing portal.", src=["apicrn"]),
            C("ac_a_an", "Analytics subsystem", "usage per consumer", "API calls, latency and errors.", src=["apicrn"]),
            C("ac_a_fed", "Federated API Management", "many gateways", "Govern APIs across gateways.", src=["apicrn"]),
        ],
        "svc": [
            C("ac_s_dp", "DataPower API Gateway", "security, rate limits", "OAuth, mTLS, threat protection and transformation.", src=["apic"]),
            C("ac_s_wm", "webMethods API Gateway", "also supported", "Second gateway type in 12.1.", src=["apicrn"]),
        ],
        "ops": [C("ac_o_op", "API Connect operator", "containers", "Container images and operator release files.", src=["apicrn"])],
        "data": [C("ac_d_mgmt", "Management and analytics stores", "per subsystem", "Configuration database and analytics storage.")],
        "plat": [C("ac_p_k8s", "OpenShift, Kubernetes or VMware OVA", "three form factors", "Containers or OVA appliances.", src=["apicrn"])],
        "infra": [C("ac_i_any", "SaaS or customer sites", "gateways near back ends", "Gateways in each region or site.", src=["apic"])],
        "hw": [C("ac_h_dp", "DataPower appliances or x86", "gateway", "Physical, virtual or container gateways.")],
    },
    "deploy": [
        D("ac_saas", "SaaS", "saas", "yes", "IBM runs management; gateways can be remote.", own("cust", "shared", "ibm", "ibm", "ibm", "ibm", "cloud", "cloud"), src=["apic"]),
        D("ac_ocp", "Software on OpenShift or Kubernetes", "cust-cloud", "yes", "Customer-managed.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["apicrn"]),
        D("ac_ova", "VMware OVA", "onprem", "yes", "Customer-managed appliances.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["apicrn"]),
    ],
    "traces": [], "facts": [("API Connect", "12.1.1.2", "apicrn")], "notes": [], "src": SRC,
}

# ================================================================== IBM MQ
MQ = {
    "id": "mq", "name": "IBM MQ", "short": "IBM MQ", "family": "Integration and events", "wb": ["in_b2b"],
    "version": "10.0 LTS", "versionNote": "IBM MQ 10.0 LTS, GA 16 June 2026 (distributed), 19 June 2026 (z/OS); MQ Appliance M2004",
    "summary": "Assured once-only messaging for transactions that must never be lost or duplicated, from z/OS to containers, with Native HA and cross-region replication.",
    "layers": {
        "ux": [C("mq_u_apps", "Applications", "Java 25, Jakarta EE 11, .NET 10 clients", "Clients connect over MQI, JMS, AMQP or REST.", src=["mq10"])],
        "app": [
            C("mq_a_qm", "Queue managers", "queues, topics", "Hold and deliver messages transactionally."),
            C("mq_a_agent", "MQ Agent", "AI-driven", "AI-driven agent enhancements in 10.0.", src=["mq10"], tag="new"),
            C("mq_a_kafka", "Kafka connectors", "bridge to Confluent", "Move messages between MQ and Kafka.", src=["mq10"]),
        ],
        "svc": [
            C("mq_s_ha", "Native HA", "3 nodes in region", "Replicated queue manager across three nodes.", src=["mq10"]),
            C("mq_s_crr", "Cross-region replication", "6 nodes, 3 per region", "HA and DR across regions; In-Region Replication is a two-node DR option.", src=["mq10"], tag="new"),
            C("mq_s_qs", "Quantum-safe TLS", "Linux, Windows, AIX", "Quantum-safe cryptography on TLS connections.", src=["mq10"], tag="new"),
        ],
        "ops": [C("mq_o_op", "MQ operator", "OpenShift, EKS", "Container images and operator.", src=["mq10"])],
        "data": [C("mq_d_log", "Queue files and recovery logs", "persistent", "Persistent messages and logs on block storage.")],
        "plat": [C("mq_p_os", "AIX, Linux, Windows, z/OS, IBM i", "and containers", "Linux on Z and Power in continuous delivery releases.", src=["mq10"])],
        "infra": [C("mq_i_saas", "MQ SaaS on IBM Cloud or AWS", "or self-managed", "Managed service or customer-run.", src=["mq10"])],
        "hw": [
            C("mq_h_app", "MQ Appliance M2004", "100 Gb, NVMe, DDR5", "Four 100 Gb ports and NVMe storage.", src=["mq10"], tag="new"),
            C("mq_h_z", "IBM Z", "z/OS", "MQ for z/OS next to CICS and IMS.", src=["mq10"]),
        ],
    },
    "deploy": [
        D("mq_saas", "MQ SaaS", "saas", "yes", "On IBM Cloud or AWS.", own("cust", "shared", "ibm", "ibm", "ibm", "ibm", "cloud", "cloud"), src=["mq10"]),
        D("mq_ocp", "Containers on OpenShift or EKS", "cust-cloud", "yes", "Operator-managed.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["mq10"]),
        D("mq_dist", "Software on AIX, Linux, Windows", "onprem", "yes", "Customer-managed.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["mq10"]),
        D("mq_z", "IBM MQ for z/OS", "z", "yes", "On the mainframe.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "ibm"), src=["mq10"]),
        D("mq_appl", "MQ Appliance", "onprem", "yes", "M2004 or M2003 appliances.", own("cust", "cust", "cust", "cust", "cust", "ibm", "cust", "ibm"), src=["mq10"]),
    ],
    "traces": [], "facts": [("IBM MQ", "10.0 LTS", "mq10"), ("Support", "at least 5 years", "mq10")], "notes": [], "src": SRC,
}

# ================================================================== watsonx.data integration
WXDI = {
    "id": "wxdint", "name": "IBM watsonx.data integration", "short": "watsonx.data integration", "family": "Data", "wb": ["da_int"],
    "version": "2.4 (Software Hub 5.4)", "versionNote": "watsonx.data integration 2.4.0 with DataStage 5.4.0 on Software Hub 5.4; SaaS",
    "summary": "One control plane for batch, replication, streaming and unstructured pipelines, with remote engines next to the data and observability on every run.",
    "layers": {
        "ux": [C("di_u_eng", "Data engineers", "visual, code, agents", "Build pipelines visually, in code or by describing them.", src=["dint"])],
        "app": [
            C("di_a_ds", "Batch ETL and ELT", "DataStage 5.4", "Parallel batch pipelines.", src=["swh54"], v="5.4.0"),
            C("di_a_rep", "Replication", "change data capture", "Low-latency replication from databases.", src=["dint"]),
            C("di_a_str", "Streaming pipelines", "continuous", "Event and stream flows.", src=["dint"]),
            C("di_a_udi", "Unstructured data integration", "documents to text and vectors", "Unstructured Data Integration 5.4.0.", src=["swh54"]),
            C("di_a_obs", "Data observability", "freshness, volume, quality", "Checks every run.", src=["dint"]),
        ],
        "svc": [C("di_s_ctl", "Control plane", "design and monitor", "One place to design, run and watch pipelines.", src=["dint"])],
        "ops": [C("di_o_remote", "Remote engines", "next to the data", "Engines run in-country or in the source's network.", src=["dint"])],
        "data": [C("di_d_tgt", "Targets", "watsonx.data, warehouses, vectors", "Iceberg tables and vector stores.")],
        "plat": [SW_PLAT("di")],
        "infra": [C("di_i_any", "SaaS or customer OpenShift", "hybrid", "Control plane in SaaS, engines anywhere.", src=["dint"])],
        "hw": [C("di_h_x86", "x86-64 nodes", "engines", "Sized by data volume and parallelism.")],
    },
    "deploy": SW_DEPLOY("di", ["dint"]),
    "traces": [], "facts": [("watsonx.data integration", "2.4.0", "swh54"), ("DataStage", "5.4.0", "swh54")], "notes": [], "src": SRC,
}

# ================================================================== watsonx.data intelligence
WXDINT = {
    "id": "wxdintel", "name": "IBM watsonx.data intelligence", "short": "watsonx.data intelligence", "family": "Data", "wb": ["da_intel"],
    "version": "2.4 (Software Hub 5.4)", "versionNote": "watsonx.data intelligence 2.4.0 with IBM Knowledge Catalog 5.4.0; MCP server",
    "summary": "Catalog, glossary, lineage, data quality, protection rules enforced at query time, and data products, with an MCP server for agents.",
    "layers": {
        "ux": [
            C("dl_u_stew", "Stewards and consumers", "catalog", "Find, understand and request data."),
            C("dl_u_agent", "AI agents", "MCP server", "Natural language access to catalog, quality, lineage and Data Product Hub tasks.", src=["swh54"], tag="new"),
        ],
        "app": [
            C("dl_a_cat", "Knowledge Catalog", "5.4.0", "Assets, glossary and classification.", src=["swh54"], v="5.4.0"),
            C("dl_a_dq", "Data quality", "rules and scores", "Quality checks and scores."),
            C("dl_a_lin", "Lineage", "end to end", "Where data came from."),
            C("dl_a_dp", "Data Product Hub", "data products", "Data with contracts and owners.", src=["swh54"]),
        ],
        "svc": [C("dl_s_prot", "Data protection rules", "mask and filter", "Applied at query time to people, apps and agents.", src=["dintel"])],
        "ops": [C("dl_o_svc", "Software Hub service", "2.4.0", "Installed with cpd-cli.", src=["swh54"])],
        "data": [C("dl_d_meta", "Metadata repository", "catalog store", "Assets, terms, lineage and policies.")],
        "plat": [SW_PLAT("dl")],
        "infra": [C("dl_i_any", "SaaS or customer OpenShift", "hybrid", "IBM Cloud or on premises.", src=["dintel"])],
        "hw": [C("dl_h_x86", "x86-64 nodes", "workers", "General-purpose nodes.")],
    },
    "deploy": SW_DEPLOY("dl", ["dintel"]),
    "traces": [], "facts": [("watsonx.data intelligence", "2.4.0", "swh54"), ("Knowledge Catalog", "5.4.0", "swh54")], "notes": [], "src": SRC,
}

# ================================================================== MDM
MDM = {
    "id": "mdm", "name": "IBM Master Data Management", "short": "Master Data Management", "family": "Data", "wb": ["da_mdm"],
    "version": "4.12.43 (Software Hub 5.4)", "versionNote": "IBM Master Data Management 4.12.43 on Software Hub 5.4; SaaS",
    "summary": "Matches records from many systems into trusted master entities: a customer, a shipper, an aircraft, a partner.",
    "layers": {
        "ux": [C("md_u_stew", "Data stewards", "resolve matches", "Review uncertain matches and tasks.", src=["mdm"])],
        "app": [
            C("md_a_match", "Matching engine", "probabilistic", "Compares and links records across sources.", src=["mdm"]),
            C("md_a_model", "Entity model", "configurable", "Customer, partner, asset and custom entities.", src=["mdm"]),
        ],
        "svc": [C("md_s_api", "Entity API", "REST, events", "Lookup, search and change events.")],
        "ops": [C("md_o_svc", "Software Hub service", "4.12.43", "Installed with cpd-cli.", src=["swh54"])],
        "data": [C("md_d_store", "Master data store", "records and entities", "Source records, links and golden views.")],
        "plat": [SW_PLAT("md")],
        "infra": [C("md_i_any", "SaaS or customer OpenShift", "hybrid", "IBM Cloud or on premises.", src=["mdm"])],
        "hw": [C("md_h_x86", "x86-64 nodes", "workers", "Sized by record count and match load.")],
    },
    "deploy": SW_DEPLOY("md", ["mdm"]),
    "traces": [], "facts": [("Master Data Management", "4.12.43", "swh54")], "notes": [], "src": SRC,
}

# ================================================================== Content Cortex
CC = {
    "id": "contentcortex", "name": "IBM Content Cortex", "short": "Content Cortex", "family": "Data", "wb": ["da_cc"],
    "version": "26.0.1", "versionNote": "Content Cortex 26.0.1 (the FileNet lineage), containers on OpenShift",
    "summary": "Governs documents and the AI that acts on them: repository, retention and access rules, natural language access in Navigator, and a remote MCP server for agents.",
    "layers": {
        "ux": [
            C("cx_u_nav", "Content Navigator", "users", "Users reach content in natural language; the Navigator Core Agent handles requests.", src=["ccaws"]),
            C("cx_u_agent", "AI agents", "Remote MCP Server", "Agents read and act on documents in place with the same document security.", src=["ccaws", "dvccmcp"]),
        ],
        "app": [
            C("cx_a_cpe", "Content Platform Engine", "repository", "Object stores, versions, security and retention.", src=["ccaws"]),
            C("cx_a_ret", "Records and retention", "governance", "Records management.", src=["cc"]),
        ],
        "svc": [C("cx_s_search", "Search", "semantic and full text", "OpenSearch for vector and text retrieval in the AWS reference.", src=["ccaws"])],
        "ops": [C("cx_o_cont", "Container deployment", "operator", "Released as containers.", src=["ccgit"])],
        "data": [
            C("cx_d_db", "Metadata database", "PostgreSQL", "System metadata (RDS or Aurora PostgreSQL in the AWS reference).", src=["ccaws"]),
            C("cx_d_obj", "Content storage", "S3, file", "S3 with infrequent-access tier; EFS or FSx for shared and transactional stores.", src=["ccaws"]),
        ],
        "plat": [C("cx_p_ocp", "Red Hat OpenShift", "including ROSA HCP", "ROSA with hosted control planes in the AWS reference.", src=["ccaws"])],
        "infra": [C("cx_i_any", "On premises or cloud", "customer managed", "Any OpenShift.", src=["ccaws"])],
        "hw": [C("cx_h_x86", "x86-64 nodes", "workers", "Sized by documents and users.")],
    },
    "deploy": [
        D("cx_rosa", "Customer-managed on ROSA", "cust-cloud", "yes", "Reference architecture on AWS.", own("cust", "cust", "cust", "cust", "cust", "rh", "cloud", "cloud"), src=["ccaws"]),
        D("cx_onp", "On premises on OpenShift", "onprem", "yes", "Customer-managed.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["ccgit"]),
    ],
    "traces": [], "facts": [("Content Cortex", "26.0.1", "dvccmcp")], "notes": [], "src": SRC,
}

# ================================================================== Envizi
ENVIZI = {
    "id": "envizi", "name": "IBM Envizi ESG Suite", "short": "Envizi", "family": "Data", "wb": ["da_esg"],
    "version": "SaaS", "versionNote": "SaaS, updated continuously",
    "summary": "Collects energy, fuel and emissions data and produces ESG and emissions reporting against recognised frameworks.",
    "layers": {
        "ux": [C("ev_u_sus", "Sustainability and finance teams", "reports", "Emissions, targets and disclosures.", src=["envizi"])],
        "app": [
            C("ev_a_calc", "Emissions calculation", "scopes 1, 2, 3", "Factors and methods by scope."),
            C("ev_a_rep", "Reporting", "GHG Protocol, CSRD", "Framework-aligned reports."),
            C("ev_a_tgt", "Targets", "goals", "Track progress against goals."),
        ],
        "svc": [C("ev_s_conn", "Data collection", "connectors, uploads", "Meters, invoices and supplier data.")],
        "ops": [C("ev_o_saas", "Multitenant service", "IBM operated", "Operated by IBM.", src=["envizi"])],
        "data": [C("ev_d_store", "ESG data store", "per tenant", "Activity data, factors and audit of changes.")],
        "plat": [C("ev_p_saas", "IBM SaaS platform", "managed", "No customer platform.", src=["envizi"])],
        "infra": [C("ev_i_saas", "SaaS regions", "managed", "IBM-operated.", src=["envizi"])],
        "hw": [SAAS_HW("ev")],
    },
    "deploy": [D("ev_saas", "SaaS", "saas", "yes", "IBM runs the service.", own("cust", "shared", "ibm", "ibm", "ibm", "ibm", "ibm", "ibm"), src=["envizi"])],
    "traces": [], "facts": [], "notes": [], "src": SRC,
}

# ================================================================== HashiCorp Vault
VAULT = {
    "id": "vault", "name": "HashiCorp Vault", "short": "Vault", "family": "Security and sovereignty", "wb": ["pl_vault"],
    "version": "2.2", "versionNote": "Vault 2.2.2 (11 November 2026); 2.x GA 14 April 2026; Agentic IAM GA in 2.1",
    "summary": "Identity-based secrets: short-lived credentials for every connection and agent, PKI, encryption as a service, and agent identities with policy ceilings.",
    "layers": {
        "ux": [
            C("va_u_apps", "Applications and pipelines", "auth methods", "Log in with Kubernetes, JWT/OIDC, cloud or AppRole identities."),
            C("va_u_agents", "AI agents", "Agentic IAM", "Each agent has its own identity and auto-renewed credentials; GA in 2.1.", src=["vaultrn", "vaultai"]),
            C("va_u_ops", "Operators", "UI, CLI, namespaces", "Namespace onboarding workflow in the UI from 2.0.", src=["vaultrn"]),
        ],
        "app": [
            C("va_a_dyn", "Dynamic secrets", "databases, clouds", "Short-lived credentials per request.", src=["dvsec"]),
            C("va_a_pki", "PKI", "ML-DSA certificates in 2.2", "Certificates, public CA integration, post-quantum ML-DSA X.509.", src=["vaultrn"], tag="new"),
            C("va_a_transit", "Transit", "encryption as a service", "Encrypt and sign without exposing keys."),
            C("va_a_sync", "Secrets sync", "to cloud secret managers", "Workload identity federation, database secret sync, multi-region targets.", src=["vaultrn"]),
            C("va_a_reg", "Agent registry", "ceiling policies", "Ceiling policies with deny statements bound agent authority.", src=["vaultrn"], tag="new"),
        ],
        "svc": [
            C("va_s_policy", "Policies and audit", "every read", "ACL policies and audit devices."),
            C("va_s_ibmid", "IBM Agent Identity", "owner, status, authority", "Records each agent's owner and grants for real-time revocation.", src=["agentid"], tag="new"),
        ],
        "ops": [C("va_o_cluster", "Vault cluster", "active and standby nodes", "One active node with standbys; Enterprise adds performance and DR replication.")],
        "data": [C("va_d_raft", "Integrated storage", "Raft", "Encrypted storage replicated across cluster nodes.")],
        "plat": [C("va_p_any", "Linux, Kubernetes or OpenShift", "self-managed", "Binary, containers or Helm.")],
        "infra": [
            C("va_i_hcp", "HCP Vault Dedicated", "managed", "Managed clusters."),
            C("va_i_seal", "Seal", "KMS or HSM", "Auto-unseal with a cloud KMS or HSM."),
        ],
        "hw": [C("va_h_x86", "x86-64 or Arm nodes", "three or five per cluster", "Fast local disks for Raft.")],
    },
    "deploy": [
        D("va_hcp", "HCP Vault Dedicated", "managed", "yes", "Managed by HashiCorp, an IBM company.", own("cust", "shared", "ibm", "ibm", "ibm", "ibm", "cloud", "cloud"), src=["vault"]),
        D("va_ent", "Vault Enterprise self-managed", "onprem", "yes", "Customer-managed on VMs, Kubernetes or OpenShift.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["vault"]),
    ],
    "traces": [{"id": "va_t_agent", "n": "An agent gets a short-lived database credential",
                "steps": [("va_u_agents", "The agent logs in with its own JWT identity."),
                          ("va_a_reg", "Its ceiling policy limits what it may request."),
                          ("va_a_dyn", "Vault issues a read-only database credential that expires in minutes."),
                          ("va_s_policy", "The read is written to the audit log.")]}],
    "facts": [("Vault", "2.2.2", "vaultrn"), ("Vault 2.x GA", "14 April 2026", "vaultrn")], "notes": [], "src": SRC,
}

# ================================================================== Guardium
GUARD = {
    "id": "guardium", "name": "IBM Guardium Data Security Center", "short": "Guardium", "family": "Security and sovereignty", "wb": ["pl_sec"],
    "version": "3.x", "versionNote": "Guardium Data Security Center 3.x; SaaS-first, with software options",
    "summary": "Data and AI security in one place: discovery, activity monitoring and detection, posture management, AI security and a cryptography inventory for the move to quantum-safe algorithms.",
    "layers": {
        "ux": [C("gd_u_sec", "Security and compliance teams", "one dashboard", "Risks, alerts and reports with generated summaries.", src=["gdsc"])],
        "app": [
            C("gd_a_ai", "Guardium AI Security", "shadow AI", "Finds unsanctioned models and fixes AI vulnerabilities; integrates with watsonx.governance.", src=["gdsc"]),
            C("gd_a_qs", "Guardium Quantum Safe", "cryptography inventory", "Algorithms in code, vulnerabilities and network use in one view, with policy.", src=["gdsc", "guardium"]),
            C("gd_a_dspm", "Data and AI security posture", "DSPM", "Finds sensitive data across clouds.", src=["gdsc"]),
            C("gd_a_ddr", "Monitoring, detection and response", "activity", "Watches data access and responds.", src=["gdsc"]),
        ],
        "svc": [C("gd_s_conn", "Connectors and agents", "data stores, code, network", "Collect activity and inventory.")],
        "ops": [C("gd_o_svc", "Platform services", "per module", "Modules share one platform.", src=["gdocs"])],
        "data": [C("gd_d_store", "Findings and audit store", "separate", "Kept apart from the systems monitored.")],
        "plat": [C("gd_p_saas", "IBM SaaS or software", "SaaS-first", "SaaS-first, protecting data in any environment.", src=["gdsc"])],
        "infra": [C("gd_i_any", "Monitors any environment", "hybrid", "Cloud and on-premises data stores.", src=["gdsc"])],
        "hw": [SAAS_HW("gd")],
    },
    "deploy": [
        D("gd_saas", "SaaS", "saas", "yes", "IBM runs the platform; collectors reach customer data stores.", own("cust", "shared", "ibm", "shared", "ibm", "ibm", "ibm", "ibm"), src=["gdsc"]),
        D("gd_sw", "Software", "onprem", "yes", "Customer-managed.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["gdocs"]),
    ],
    "traces": [], "facts": [], "notes": [], "src": SRC,
}

# ================================================================== Sovereign Core
SOV = {
    "id": "sovereign", "name": "IBM Sovereign Core", "short": "Sovereign Core", "family": "Security and sovereignty", "wb": ["pl_sov"],
    "version": "GA 5 May 2026", "versionNote": "Generally available 5 May 2026 (Think 2026); built on Red Hat OpenShift and Red Hat AI",
    "summary": "Sovereign software platform under the customer's own control: customer-operated control plane, in-boundary identity, keys and logs, continuous compliance evidence and governed AI.",
    "layers": {
        "ux": [C("sv_u_ops", "Customer operators and regulators", "control and evidence", "The customer runs operations; evidence stays inside the boundary.", src=["sov"])],
        "app": [
            C("sv_a_comp", "Continuous compliance", "preloaded frameworks", "Monitoring, drift detection and automated evidence against tailorable frameworks.", src=["sov"]),
            C("sv_a_ai", "Governed AI services", "in-boundary inference", "Models, agents and inference run inside the boundary with traceability.", src=["sov"]),
            C("sv_a_cat", "Catalog", "IBM, partner, open source", "Curated and pre-vetted software.", src=["sov"]),
        ],
        "svc": [C("sv_s_in", "In-boundary services", "identity, secrets, keys, logs", "Access, secrets, keys, logs and audit evidence under customer control.", src=["sov"])],
        "ops": [C("sv_o_cp", "Customer-operated control plane", "lifecycle", "Configuration, operations and lifecycle by the customer.", src=["sov"])],
        "data": [C("sv_d_ev", "Evidence and logs", "inside the boundary", "Kept in-country.", src=["sov"])],
        "plat": [C("sv_p_rh", "Red Hat OpenShift and Red Hat AI", "foundation", "Standard templates for CPU, GPU and inference environments.", src=["sov"])],
        "infra": [C("sv_i_part", "Customer and partner environments", "sovereign regions", "Hybrid and partner deployments across sovereign regions.", src=["sov"])],
        "hw": [C("sv_h_conf", "CPU, GPU and confidential computing", "partner hardware", "Partners include AMD, Dell and Intel (TDX for data in use).", src=["sov"])],
    },
    "deploy": [
        D("sv_cust", "Customer-operated", "onprem", "yes", "In the customer's environment.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["sov"]),
        D("sv_part", "Partner sovereign environment", "managed", "yes", "In-country partner environments.", own("cust", "cust", "cust", "shared", "cust", "shared", "shared", "shared"), src=["sov"]),
    ],
    "traces": [], "facts": [("General availability", "5 May 2026", "sov")], "notes": [], "src": SRC,
}

# ================================================================== IBM Verify
VERIFY = {
    "id": "verify", "name": "IBM Verify", "short": "IBM Verify", "family": "Security and sovereignty", "wb": ["pl_id"],
    "version": "SaaS; Verify Identity Access 11.0", "versionNote": "IBM Verify SaaS and Verify Identity Access 11.0 containers",
    "summary": "Identity and access for staff, partners, customers and agents: single sign-on, multi-factor and adaptive access, governance and token exchange for agents.",
    "layers": {
        "ux": [
            C("vf_u_people", "Staff, partners, customers", "sign-in", "Single sign-on, passwordless and MFA.", src=["verify"]),
            C("vf_u_agents", "AI agents", "token exchange", "Verify is the OIDC provider for agents; tokens are exchanged so tools act for the user.", src=["dvsec"]),
        ],
        "app": [
            C("vf_a_sso", "Single sign-on", "OIDC, SAML", "Federation for applications.", src=["verify"]),
            C("vf_a_adapt", "Adaptive access", "risk-based", "Risk checks at sign-in.", src=["verify"]),
            C("vf_a_gov", "Identity governance", "access reviews", "Who has access to what.", src=["verify"]),
        ],
        "svc": [C("vf_s_api", "Standards APIs", "OIDC, SAML, SCIM", "Provisioning and tokens.")],
        "ops": [
            C("vf_o_wrp", "Web Reverse Proxy", "ivia-wrp", "Protects web applications.", src=["ivia"]),
            C("vf_o_rt", "AAC and Federation Runtime", "ivia-runtime", "Advanced access control and federation.", src=["ivia"]),
            C("vf_o_cfg", "Configuration container", "ivia-config", "Configures the environment.", src=["ivia"]),
        ],
        "data": [C("vf_d_dsc", "Distributed session cache", "ivia-dsc or Redis", "Session state.", src=["ivia"])],
        "plat": [C("vf_p_k8s", "Docker, Kubernetes, OpenShift", "operator", "Identity Access deploys with an operator.", src=["ivia"])],
        "infra": [C("vf_i_saas", "Verify SaaS", "or self-managed", "IBM-run tenant or customer-run containers.", src=["verify"])],
        "hw": [C("vf_h_x86", "x86-64 nodes", "self-managed", "Sized by sessions and authentications.")],
    },
    "deploy": [
        D("vf_saas", "Verify SaaS", "saas", "yes", "IBM runs the tenant.", own("cust", "shared", "ibm", "ibm", "ibm", "ibm", "ibm", "ibm"), src=["verify"]),
        D("vf_ivia", "Verify Identity Access containers", "onprem", "yes", "Customer-managed on Kubernetes or OpenShift.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["ivia"]),
    ],
    "traces": [], "facts": [], "notes": [], "src": SRC,
}

PRODUCTS = [RHOAI, BAW, ODM, DO, APIC, MQ, WXDI, WXDINT, MDM, CC, ENVIZI, VAULT, GUARD, SOV, VERIFY]
