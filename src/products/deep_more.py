"""Further levels for the products whose stacks were thinnest: the shared IBM Software Hub
platform, IBM-operated SaaS, and product-specific parts. Merged into each product's
drill-down by prod_catalog.py, after deep_*.py."""
from prod_common import C


def swh(p):
    """IBM Software Hub 5.4 control plane, for services installed on it."""
    return [
        C(p + "_y_swh", "IBM Software Hub control plane", "5.4", "The platform every Software Hub service installs into, on Red Hat OpenShift.",
          C(p + "_y_zen", "Platform UI and gateway", "zen", "Common web console, navigation and API gateway for all services."),
          C(p + "_y_iam", "Identity Management Service", "SSO", "Single sign-on federated to LDAP, SAML or OIDC identity providers; user groups map to platform roles."),
          C(p + "_y_lic", "License Service", "usage", "Records virtual processor core use for licence reporting."),
          C(p + "_y_sch", "Scheduling service", "quotas", "Applies resource quotas and scheduling rules to service workloads."),
          C(p + "_y_bro", "Backup Restore Orchestration", "new in 5.4", "Coordinates online backup and restore of the platform and its services.", src=["swh54"]),
          C(p + "_y_cpdcli", "cpd-cli and operators", "install and upgrade", "Installs, upgrades and mirrors services; each service has its own operator.", src=["swh54"]),
          src=["swh54"]),
        C(p + "_y_store", "Supported storage", "RWX and RWO", "OpenShift Data Foundation, IBM Fusion, IBM Storage Scale, Portworx or NFS storage classes for service volumes."),
    ]


def saas(p, extra=()):
    """What 'IBM-operated SaaS' means in practice."""
    return [
        C(p + "_y_tenant", "Tenant", "per customer", "Each customer gets an isolated tenant with its own data and configuration."),
        C(p + "_y_region", "Hosting region", "chosen at onboarding", "Data is held in the region chosen when the tenant is created."),
        C(p + "_y_sre", "IBM operations", "SRE, patching, backup", "IBM runs availability, patching, backup and incident response for the service."),
        C(p + "_y_rel", "Continuous releases", "no upgrades to plan", "New features arrive in the service without customer upgrades."),
    ] + list(extra)


def nodes(p, what):
    return [
        C(p + "_y_wk", "Worker nodes", "x86-64", "General-purpose nodes for " + what + "; sized by IBM specialists from volumes and users."),
        C(p + "_y_az", "Spread across zones", "three failure domains", "Replicas spread over zones or racks so one failure does not stop the service."),
    ]


MORE = {
    "cloudability": {
        "cl_h_cloud": saas("cl"),
        "cl_a_alloc": [C("cl_z_bm", "Business mappings", "rules", "Rules on accounts, tags and labels assign cost to owners, products and cost centres."),
                       C("cl_z_views", "Views", "scoped dashboards", "Each team sees only its own cost.")],
        "cl_a_fc": [C("cl_z_anom", "Anomaly detection", "spend spikes", "Alerts owners when spend changes unexpectedly."),
                    C("cl_z_bud", "Budgets", "per view", "Budgets with alerts by threshold.")],
        "cl_a_com": [C("cl_z_ri", "Reservation planning", "coverage and utilisation", "Recommends purchases and tracks utilisation of commitments."),
                     C("cl_z_ex", "Commitment exchanges", "optimise", "Suggests modifications to existing commitments.")],
        "cl_d_bill": [C("cl_z_norm", "Normalised cost data", "across clouds", "Billing lines from every cloud mapped to one model."),
                      C("cl_z_amort", "Amortised and blended cost", "views", "Shows upfront and commitment cost spread over time.")],
    },
    "apptio": {
        "ap_h_cloud": saas("ap"),
        "ap_a_tbm": [C("ap_z_towers", "Cost pools and IT towers", "standard layers", "Ledger cost mapped to cost pools, then to IT towers such as compute, storage and network."),
                     C("ap_z_svc", "Services and applications", "consumption", "Tower cost flows to the services and applications that consume it.")],
        "ap_a_plan": [C("ap_z_bud", "Budgets", "by cost centre", "Annual budget by cost centre and tower."),
                      C("ap_z_fc", "Forecasts", "rolling", "Rolling forecast against actuals.")],
        "ap_a_show": [C("ap_z_bill", "Bill of IT", "per business unit", "Statement of the IT services each unit consumed and what they cost.")],
        "ap_d_model": [C("ap_z_hist", "Monthly history", "time series", "Every month's model is kept for trend and variance.")],
    },
    "mdm": {
        "md_p_ocp": swh("md"),
        "md_h_x86": nodes("md", "matching and entity services"),
        "md_a_model": [C("md_z_rtype", "Record types", "per source", "Attributes and their mapping from each source."),
                       C("md_z_etype", "Entity types", "person, organisation, more", "How records are composed into entities."),
                       C("md_z_comp", "Composition rules", "survivorship", "Which source wins for each attribute in the golden view.")],
        "md_d_store": [C("md_z_rec", "Records", "from sources", "Source records with provenance."),
                       C("md_z_link", "Links", "record to entity", "Match decisions with history."),
                       C("md_z_hist", "History", "audit", "Every change kept for audit.")],
    },
    "decisionopt": {
        "do_p_ocp": swh("do"),
        "do_h_cpu": [C("do_z_cores", "Cores per solve", "parallel search", "CPLEX uses several threads per solve; more cores shorten MIP search."),
                     C("do_z_mem", "Memory", "model size", "Large models need memory more than cores.")],
        "do_d_in": [C("do_z_csv", "Tables", "CSV or data assets", "Input and output tables per job."),
                    C("do_z_log", "Solve logs", "gap, time", "Solver logs with gap and time for audit.")],
    },
    "envizi": {
        "ev_h_cloud": saas("ev"),
        "ev_a_rep": [C("ev_z_ghg", "GHG Protocol inventory", "scopes 1, 2, 3", "Corporate inventory by scope and category."),
                     C("ev_z_csrd", "Disclosure reports", "CSRD and others", "Reports aligned to disclosure frameworks."),
                     C("ev_z_dash", "Dashboards", "site and portfolio", "Performance by site, region and business unit.")],
        "ev_a_tgt": [C("ev_z_sbt", "Reduction targets", "science-based", "Targets with baselines and tracking."),
                     C("ev_z_init", "Initiatives", "projects", "Energy and emissions projects tracked against targets.")],
        "ev_d_store": [C("ev_z_org", "Organisation hierarchy", "sites, units", "Sites, meters and accounts in the reporting structure."),
                       C("ev_z_act", "Activity data", "monthly", "Consumption and spend by month.")],
    },
    "kubecost": {
        "ku_h_nodes": [C("ku_z_req", "Agent resources", "small", "The unified agent needs little CPU and memory per cluster."),
                       C("ku_z_chn", "ClickHouse storage", "central cluster", "Disk for cost history, sized by clusters and retention.")],
        "ku_a_rs": [C("ku_z_cont", "Container request sizing", "CPU and memory", "Recommends requests from usage percentiles."),
                    C("ku_z_quota", "Resource quota sizing", "namespaces", "Recommends namespace quotas (from 3.1)."),
                    C("ku_z_node", "Node and cluster sizing", "instance types", "Suggests node types and counts.")],
        "ku_s_api": [C("ku_z_alloc", "Allocation API", "by any dimension", "Cost by namespace, label, controller or pod over any window."),
                     C("ku_z_assets", "Assets API", "nodes, disks, LBs", "Cost of infrastructure assets.")],
        "ku_d_ch": [C("ku_z_ret", "Retention", "history", "Cost history kept for trend and forecasts.")],
    },
    "wxdintel": {
        "dl_p_ocp": swh("dl"),
        "dl_h_x86": nodes("dl", "catalog and quality services"),
        "dl_s_prot": [C("dl_z_mask", "Masking", "redact, substitute, obfuscate", "Columns masked by rule depending on who queries."),
                      C("dl_z_filter", "Row filtering", "by user attribute", "Rows filtered by rule."),
                      C("dl_z_enf", "Enforcement points", "engines", "Rules enforced in watsonx.data and other integrated engines.")],
        "dl_d_meta": [C("dl_z_graph", "Knowledge graph", "relationships", "Relationships between assets, terms and lineage.")],
        "dl_u_agent": [C("dl_z_mcp", "Catalog MCP tools", "search, describe", "Agents search assets and read definitions with the user's permissions.")],
    },
    "odm": {
        "od_h_x86": nodes("od", "Decision Server and Decision Center"),
        "od_a_dc": [C("od_z_bc", "Business console", "web", "Rule authoring and governance for business users.")],
        "od_s_api": [C("od_z_swag", "OpenAPI per decision", "Swagger UI", "Each decision service publishes its OpenAPI definition."),
                     C("od_z_trace", "Decision trace", "rules fired", "Optional trace of the rules that fired, for explanation.")],
        "od_d_db": [C("od_z_hist", "Rule history", "versions, baselines", "Every rule version and release baseline.")],
    },
    "wxdint": {
        "di_p_ocp": swh("di"),
        "di_h_x86": nodes("di", "pipeline engines"),
        "di_a_obs": [C("di_z_fresh", "Freshness and volume", "monitors", "Alerts when data is late or volumes change."),
                     C("di_z_dq", "Quality checks", "rules", "Checks on landed data.")],
        "di_d_tgt": [C("di_z_ice", "Iceberg tables", "watsonx.data", "Open tables in the lakehouse."),
                     C("di_z_wh", "Warehouses", "Db2, Netezza, others", "Relational targets."),
                     C("di_z_vec", "Vector stores", "Milvus and others", "Embeddings for retrieval.")],
    },
    "concert": {
        "co_p_ocp": [C("co_z_saas", "IBM SaaS", "multitenant", "IBM runs the service."), C("co_z_onp", "OpenShift on premises", "customer run", "Installed on the customer's OpenShift.")],
        "co_a_obs": [C("co_z_apm", "Application observability", "Instana", "Traces and metrics from Instana.")],
        "co_a_opt": [C("co_z_res", "Resource actions", "Turbonomic", "Rightsizing and placement actions.")],
        "co_d_store": [C("co_z_inv", "Application inventory", "apps and dependencies", "Applications, owners and their components."),
                       C("co_z_risk", "Risk register", "CVEs, certificates", "Open risks with priority.")],
    },
    "terraform": {
        "tf_a_reg": [C("tf_z_mod", "Modules", "versioned", "Approved modules with versions and documentation."),
                     C("tf_z_prov", "Providers", "mirrored", "Provider binaries mirrored for private and air-gapped use.")],
        "tf_o_agents": [C("tf_z_pool", "Agent pools", "per network", "Agents grouped by network zone and assigned to workspaces."),
                        C("tf_z_hooks", "Agent hooks", "custom steps", "Scripts that run before or after plan and apply.")],
        "tf_d_obj": [C("tf_z_sv", "State versions", "encrypted", "Every state version encrypted at rest.")],
    },
    "sovereign": {
        "sv_d_ev": [C("sv_z_imm", "Immutable evidence", "retention", "Evidence kept immutable for the audit period.")],
        "sv_i_part": [C("sv_z_cust", "Customer data centres", "owned", "Customer-owned sites."), C("sv_z_partn", "Partner sovereign regions", "in-country providers", "Approved in-country providers.")],
    },
    "power": {
        "p_h_models": [C("p_z_e1180", "Power E1180", "enterprise", "Largest Power11 server for consolidation."),
                       C("p_z_e1150", "Power E1150", "mid-range", "Mid-range enterprise server."),
                       C("p_z_s1124", "Power S1124 and S1122", "scale-out", "Two-socket and one-socket scale-out servers.")],
        "p_i_dc": [C("p_z_pvs", "Power Virtual Server", "IBM Cloud", "Power partitions as a service in IBM Cloud data centres."),
                   C("p_z_onp", "Customer data centre", "on premises", "Servers in the customer's sites.")],
        "p_d_db": [C("p_z_db2i", "Db2 for i", "integrated", "Database built into IBM i."), C("p_z_ora", "Oracle Database on AIX", "common", "Oracle on AIX for ERP and core systems.")],
    },
    "ansible": {
        "an_o_ee": [C("an_z_eeb", "ansible-builder", "build EEs", "Builds execution environment images with collections and Python dependencies."),
                    C("an_z_eecert", "Certified EEs", "Red Hat", "Supported base images.")],
        "an_a_hub": [C("an_z_coll", "Certified and validated content", "collections", "Red Hat certified and validated collections."),
                     C("an_z_reg", "Container registry", "EEs", "Hosts execution environment images.")],
        "an_d_pg": [C("an_z_jobs", "Job history", "events", "Job events and output."), C("an_z_cfg", "Configuration", "objects", "Templates, inventories and credentials.")],
    },
    "instana": {
        "in_p_k8s": [C("in_z_op", "Instana operator", "self-hosted", "Deploys the backend on Kubernetes or OpenShift."),
                     C("in_z_ds", "Data store operators", "Kafka, ClickHouse, more", "Run the backend's data stores.")],
        "in_a_apm": [C("in_z_svc", "Services and endpoints", "automatic", "Discovered from traces."), C("in_z_dep", "Dependency map", "live", "Who calls whom.")],
        "in_a_infra": [C("in_z_dyn", "Dynamic graph", "entities", "Hosts, containers, processes and their relationships.")],
    },
    "webmethods": {
        "wm_s_reg": [C("wm_z_inv", "Runtime inventory", "where and what", "Every registered runtime with version and location.")],
        "wm_s_gov": [C("wm_z_api", "API governance", "standards", "Design rules and policies for APIs.")],
        "wm_d_q": [C("wm_z_mq", "Queue managers", "persistent", "MQ queue files and logs."), C("wm_z_gwa", "Gateway analytics", "API events", "Call events for dashboards.")],
    },
}
