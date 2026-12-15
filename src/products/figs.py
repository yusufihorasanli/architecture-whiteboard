"""Overview illustrations for every product except Sovereign Core (whose figure, redrawn from
IBM's Figure 1, is in deep_sec.py). Each one is drawn in the same style: the zones the product
spans, the people and systems that work with it, the product boundary with its parts in rows,
and what it runs on underneath. A box that names a component (ref) takes its name, description,
sources and parts from the architecture stack (see prod_catalog._fill_fig), so nothing is
written twice. src names the documentation each figure follows.
"""
from prod_common import B, G, A, FZ

FIGS = {}

USERS = "Users and connected systems"
CLUSTER = "Customer's Red Hat OpenShift cluster"


def _fig(pid, title, src, zones):
    FIGS[pid] = dict(title=title, caption=None, src=src, zones=zones)


def _grp(name, desc, rows, w=1):
    return G(None, name, rows, desc=desc, tone="group", w=w)


# ================================================================== Asset operations
_fig("maximo", "IBM Maximo Application Suite 9.2 architecture", ["mastech", "mas92", "mascat"], [
    FZ(USERS, "cust", [[B("mx_u_mob")], [B("mx_u_dev")], [B("mx_u_int")]], actor=A("mx_u_web", "Web users", "browser, role-based"), w=1.25),
    FZ(CLUSTER, "high", [[G("mx_o_core", "Maximo Application Suite", [
        [_grp("Applications", "The suite applications a customer licenses with AppPoints, each deployed by its own operator.", [
            [B("mx_a_manage"), B("mx_a_monitor"), B("mx_a_predict")],
            [B("mx_a_mvi"), B("mx_a_opt"), B("mx_a_ai")]])],
        [B("mx_s_core", "Suite core"), B("mx_s_idp"), B("mx_s_lic"), B("mx_s_api")],
        [_grp("Dependencies", "Databases and services the suite needs, inside or beside the cluster.", [
            [B("mx_d_mdb"), B("mx_d_mongo"), B("mx_d_kafka"), B("mx_d_obj")]])],
    ], desc="The suite on Red Hat OpenShift: the core (identity, administration, licensing, APIs) and the applications that share it.")]],
        aside=A("mx_u_ops", "Platform administrators", "CLI, Ansible, GitOps"),
        base=[B("mx_p_ocp", "Red Hat OpenShift", tone="hw"), B("mx_i_where", tone="hw")], w=5),
])

# ================================================================== AI and agents
_fig("orchestrate", "IBM watsonx Orchestrate architecture", ["acp", "orchgw", "agentid", "orch"], [
    FZ(USERS, "cust", [[B("wo_u_ext")], [B("wo_u_build")]], actor=A("wo_u_chat", "Business users", "chat, embedded"), w=1.25),
    FZ("IBM SaaS or the customer's Software Hub", "high", [[G("wo_o_op", "watsonx Orchestrate", [
        [B("wo_a_agents"), B("wo_a_tools"), B("wo_a_knowledge")],
        [G("wo_s_acp", "Agentic control plane", [
            [B("wo_s_gw", chips=["Third-party agents", "Models", "MCP servers"]), B("wo_z_disc", chips=["Tech preview", "Bedrock, Foundry, Gemini"]), B("wo_z_gcat", chips=["Versions", "Evaluation data"]), B("wo_z_eval", chips=["Generally available", "Before and after release"])],
            [B("wo_z_cont", chips=["Tech preview", "Sandbox", "Kill switch"]), B("wo_z_aops", chips=["Announced 27 Oct 2026"]), B("wo_z_pol", chips=["Content Guardrails", "Agent Access overview"]), B("wo_a_flows", chips=["Decision tables", "Schedules"])],
        ], tone="group")],
        [B("wo_s_mcpgw"), B("wo_s_catalog"), B("wo_s_obs"), B("wo_z_ops")],
        [B("wo_d_stores"), B("wo_d_obj")],
    ], desc="Agents, their tools and knowledge, and the agentic control plane that governs agents built on any platform.")]],
        base=[B("wo_i_saas", tone="hw"), B("wo_i_onprem", tone="hw")], w=5),
])

_fig("governance", "IBM watsonx.governance architecture", ["gov", "govref"], [
    FZ(USERS, "cust", [[A("gv_u_ds")], [A("gv_u_val")], [B("gv_s_ext")]], actor=A("gv_u_risk"), w=1.25),
    FZ("IBM SaaS or the customer's Software Hub", "high", [[G("gv_o_svc", "watsonx.governance", [
        [B("gv_a_console"), B("gv_a_fact"), B("gv_a_mon")],
        [B("gv_a_enf"), B("gv_a_agsec"), B("gv_s_api")],
        [B("gv_d_db"), B("gv_d_mart")],
    ], desc="Three services that work as one: the Governance console (OpenPages), AI Factsheets and monitoring (OpenScale).")]],
        base=[B("gv_p_ocp", "Red Hat OpenShift", tone="hw"), B("gv_i_saas", tone="hw")], w=5),
])

_fig("openshiftai", "Red Hat OpenShift AI architecture", ["rhoaiarch", "rhai35"], [
    FZ(USERS, "cust", [[A("ra_u_app")], [B("ra_u_maas")]], actor=A("ra_u_ds"), w=1.25),
    FZ(CLUSTER, "high", [[G("ra_o_op", "Red Hat OpenShift AI", [
        [B("ra_a_serve"), B("ra_a_train"), B("ra_a_pipe")],
        [B("ra_a_cat"), B("ra_a_agentops"), B("ra_s_eval")],
        [B("ra_s_gw"), B("ra_s_hw"), B("ra_d_obj")],
    ], desc="The OpenShift AI operator installs the components a customer enables in its DataScienceCluster.")]],
        base=[B("ra_p_ocp", tone="hw"), B("ra_h_gpu", tone="hw")], w=5),
])

# ================================================================== Automation and decisions
_fig("baw", "IBM Business Automation Workflow architecture", ["baw", "baw26", "cp4ba26"], [
    FZ(USERS, "cust", [[A("bw_u_auth")], [B("bw_u_agent")]], actor=A("bw_u_wp"), w=1.25),
    FZ(CLUSTER, "high", [[G("bw_o_cp4ba", "Business Automation Workflow in Cloud Pak for Business Automation", [
        [B("bw_a_proc"), B("bw_a_case"), B("bw_a_agent"), B("bw_a_gen")],
        [B("bw_s_mq"), B("bw_s_bai")],
        [B("bw_d_db"), B("bw_d_fn")],
    ], desc="Workflow authoring and runtime, deployed by the Cloud Pak for Business Automation operator.")]],
        base=[B("bw_p_ocp", tone="hw"), B("bw_i_any", tone="hw")], w=5),
])

_fig("odm", "IBM Operational Decision Manager architecture", ["odm96", "odmdoc"], [
    FZ(USERS, "cust", [[A("od_u_dev")], [B("od_u_agent")]], actor=A("od_u_biz"), w=1.25),
    FZ(CLUSTER, "high", [[G("od_o_k8s", "Operational Decision Manager", [
        [_grp("Design and governance", "Where decisions are written, tested and approved.", [[B("od_a_dc"), B("od_d_db")]], w=2),
         _grp("Execution", "Where approved rulesets run for applications and agents.", [[B("od_a_ds"), B("od_s_api")]], w=2)],
    ], desc="Decision Center for authoring and governance, Decision Server for execution, deployed as containers.")]],
        base=[B("od_p_ocp", tone="hw"), B("od_i_any", tone="hw")], w=5),
])

_fig("decisionopt", "IBM Decision Optimization architecture", ["opt", "swh54"], [
    FZ(USERS, "cust", [[B("do_d_in")]], actor=A("do_u_mod"), w=1.25),
    FZ("IBM SaaS or the customer's Software Hub", "high", [[G("do_o_svc", "Decision Optimization", [
        [B("do_a_exp"), B("do_a_cplex")],
        [B("do_s_dep")],
    ], desc="Build optimisation models in experiments, then deploy them as REST jobs solved by CPLEX.")]],
        base=[B("do_p_ocp", tone="hw"), B("do_h_cpu", tone="hw")], w=4),
])

# ================================================================== Build, operate and FinOps
_fig("bob", "IBM Bob architecture", ["bob", "bobsh"], [
    FZ("Developer workstation", "cust", [[B("bo_d_repo")]], actor=A("bo_u_dev"), w=1.25),
    FZ("IBM SaaS or self-hosted", "high", [[G(None, "IBM Bob", [
        [B("bo_a_agents"), B("bo_a_skills"), B("bo_a_sc")],
        [B("bo_s_route"), B("bo_s_gov"), B("bo_s_audit")],
        [B("bo_d_model")],
    ], desc="Role-based agents that plan, write, test and modernise code, with model routing and policy in the loop.")]],
        aside=A("bo_u_lead"),
        base=[B("bo_o_saas", tone="hw"), B("bo_o_self", tone="hw")], w=5),
])

_fig("concert", "IBM Concert architecture", ["concert", "concertp"], [
    FZ("Customer applications and infrastructure", "cust", [[B("co_s_ingest")], [A("co_u_ai")]], actor=A("co_u_sre"), w=1.3),
    FZ("IBM SaaS or the customer's OpenShift", "high", [[G("co_o_mods", "IBM Concert", [
        [B("co_a_opt"), B("co_a_obs"), B("co_a_pro"), B("co_a_op")],
        [B("co_a_sc"), B("co_s_mcp")],
        [B("co_d_store")],
    ], desc="One platform with four modules (Optimize, Observe, Protect, Operate) over shared application inventory and signals.")]],
        base=[B("co_p_ocp", tone="hw")], w=5),
])

_fig("ansible", "Red Hat Ansible Automation Platform 2.7 architecture", ["aap27", "aap", "aaptopo"], [
    FZ(USERS, "cust", [[A("an_u_dev")], [B("an_u_ls")], [B("an_u_mcp")]], actor=A("an_u_ui"), w=1.25),
    FZ("Customer data centre or cloud", "high", [[G("an_s_gw", "Ansible Automation Platform", [
        [B("an_s_gw", "Platform gateway", chips=[])],
        [B("an_a_ctl"), B("an_a_eda"), B("an_a_hub")],
        [B("an_o_ee"), B("an_o_mesh")],
        [B("an_d_pg"), B("an_d_redis")],
    ], desc="The platform gateway fronts automation controller, Event-Driven Ansible and private automation hub; jobs run in execution environments across the automation mesh.")]],
        aside=A("an_u_portal"),
        base=[B("an_p_ocp", tone="hw"), B("an_p_rhel", tone="hw")], w=5),
])

_fig("terraform", "HashiCorp Terraform Enterprise architecture", ["tfearch", "tfe21"], [
    FZ(USERS, "cust", [[A("tf_u_agent")]], actor=A("tf_u_eng"), w=1.2),
    FZ("HCP Terraform or self-managed Terraform Enterprise", "high", [[G("tf_s_app", "Terraform Enterprise", [
        [B("tf_a_ws"), B("tf_a_pol"), B("tf_a_reg")],
        [B("tf_s_app", "Application container"), B("tf_o_agents")],
        [B("tf_d_pg"), B("tf_d_obj"), B("tf_d_redis")],
    ], desc="A stateless application with external PostgreSQL, object storage and Redis; runs can execute on isolated agents.")]],
        base=[B("tf_p_k8s", tone="hw"), B("tf_i_hcp", tone="hw")], w=5),
])

_fig("instana", "IBM Instana Observability architecture", ["insarch", "inssh"], [
    FZ("Monitored environments", "cust", [[B("in_u_agents")], [B("in_u_eum")]], w=1.3),
    FZ("Instana backend (SaaS or self-hosted)", "high", [[G("in_o_pods", "Instana backend", [
        [B("in_s_acc")],
        [B("in_a_apm"), B("in_a_infra"), B("in_a_logs"), B("in_a_sli")],
        [B("in_s_issue"), B("in_s_auth")],
        [_grp("Data stores", "Where calls, metrics, logs and entities are kept.", [[B("in_d_kafka"), B("in_d_ch"), B("in_d_es"), B("in_d_cass")]])],
    ], desc="Acceptors take in agent and OpenTelemetry data; processors build the dynamic graph, traces, logs and alerts.")]],
        aside=A("in_u_ui", "Operators and SREs", "Instana UI"),
        base=[B("in_p_k8s", tone="hw"), B("in_i_saas", tone="hw")], w=5),
])

_fig("apptio", "Apptio (ApptioOne) architecture", ["apptio"], [
    FZ("Customer finance and IT data", "cust", [[B("ap_s_conn")]], actor=A("ap_u_fin"), w=1.2),
    FZ("IBM-managed SaaS", "ibm", [[G("ap_o_saas", "ApptioOne", [
        [B("ap_a_model"), B("ap_a_tbm")],
        [B("ap_a_plan"), B("ap_a_show")],
        [B("ap_d_model")],
    ], desc="A multitenant service that allocates IT cost through the TBM taxonomy for planning and showback.")]],
        base=[B("ap_h_cloud", tone="hw")], w=4),
])

_fig("cloudability", "IBM Cloudability architecture", ["cloud"], [
    FZ("Customer clouds and clusters", "cust", [[B("cl_s_conn")], [B("cl_o_agent")]], actor=A("cl_u_finops"), w=1.25),
    FZ("IBM-managed SaaS", "ibm", [[G("cl_p_saas", "Cloudability", [
        [B("cl_a_alloc"), B("cl_a_fc")],
        [B("cl_a_rs"), B("cl_a_com")],
        [B("cl_d_bill")],
    ], desc="Normalises billing data from every cloud, then allocates, forecasts and optimises spend.")]],
        base=[B("cl_h_cloud", tone="hw")], w=4),
])

_fig("kubecost", "IBM Kubecost 3.3 architecture", ["kube3", "kube"], [
    FZ(USERS, "cust", [[B("ku_s_mcp")]], actor=A("ku_u_teams"), w=1.2),
    FZ("Customer Kubernetes and OpenShift clusters", "high", [[G(None, "Kubecost", [
        [B("ku_o_agent")],
        [B("ku_a_alloc"), B("ku_a_idle"), B("ku_a_rs"), B("ku_a_turn")],
        [B("ku_s_api"), B("ku_d_ch")],
    ], desc="A unified agent in every cluster feeds allocation, efficiency and sizing, stored in ClickHouse.")]],
        base=[B("ku_p_k8s", tone="hw"), B("ku_i_any", tone="hw")], w=5),
])

# ================================================================== Integration and events
_fig("confluent", "IBM Confluent (Confluent Platform 8.4) architecture", ["cp84", "kafka44", "cfacq"], [
    FZ(USERS, "cust", [[A("cf_u_apps")], [B("cf_u_ai")]], actor=A("cf_u_ops"), w=1.25),
    FZ("Self-managed, Confluent Cloud or WarpStream", "high", [[G(None, "Confluent Platform", [
        [B("cf_a_kafka")],
        [B("cf_a_flink"), B("cf_a_connect"), B("cf_a_streams")],
        [B("cf_s_sr"), B("cf_s_sec"), B("cf_s_link")],
        [B("cf_s_tf"), B("cf_s_rtce"), B("cf_d_obj")],
    ], desc="Kafka brokers at the centre, with stream processing, connectors, schemas, security and replication around them.")]],
        base=[B("cf_o_cfk", tone="hw"), B("cf_i_cc", tone="hw"), B("cf_i_wsb", tone="hw")], w=5),
])

_fig("webmethods", "IBM webMethods Hybrid Integration architecture", ["wmhi", "wmcp"], [
    FZ(USERS, "cust", [[A("wm_u_part")], [B("wm_u_ai")]], actor=A("wm_u_dev"), w=1.25),
    FZ("IBM-managed control plane", "ibm", [[G("wm_s_cp", "Hybrid control plane", [[B("wm_s_cp", "Control plane services")]],
        desc="One SaaS control plane manages, governs and meters every integration runtime, wherever it runs.")]],
        aside=A("wm_u_ops"), w=2.2),
    FZ("Runtimes anywhere", "high", [[G("wm_o_rt", "Hybrid runtimes", [
        [B("wm_a_api"), B("wm_a_app")],
        [B("wm_a_mq"), B("wm_a_b2b")],
        [B("wm_d_q")],
    ], desc="Integration runtimes on premises, in any cloud or at the edge, connected to the control plane by agents.")]],
        base=[B("wm_p_ocp", tone="hw"), B("wm_h_any", tone="hw")], w=3.6),
])

_fig("mq", "IBM MQ 10 architecture", ["mq10", "mq101", "mqnha"], [
    FZ(USERS, "cust", [[B("mq_a_agent")], [B("mq_a_kafka")]], actor=A("mq_u_apps"), w=1.25),
    FZ("Customer systems, containers or MQ SaaS", "high", [[G("mq_a_qm", "IBM MQ", [
        [B("mq_a_qm", "Queue managers"), B("mq_a_mqtt")],
        [B("mq_s_ha"), B("mq_s_crr")],
        [B("mq_s_qs"), B("mq_s_ams"), B("mq_o_con")],
        [B("mq_d_log")],
    ], desc="Queue managers hold queues and topics; Native HA and cross-region replication keep them available.")]],
        base=[B("mq_p_os", tone="hw"), B("mq_h_app", tone="hw"), B("mq_i_saas", tone="hw")], w=5),
])

_fig("cp4i", "IBM Cloud Pak for Integration 16.2 architecture", ["cp4i162", "iis1621", "cp4idoc"], [
    FZ(USERS, "cust", [[A("ci_u_dev")], [A("ci_u_part")], [B("ci_u_ai")]], actor=A("ci_u_pui", "Integration teams", "Platform UI"), w=1.25),
    FZ(CLUSTER, "high", [[G("ci_o_ops", "Cloud Pak for Integration", [
        [B("ci_u_pui", "Platform UI")],
        [B("ci_a_ace"), B("ci_a_apic"), B("ci_a_mq"), B("ci_a_eem")],
        [B("ci_s_dp"), B("ci_a_asp"), B("ci_a_wm"), B("ci_a_asm")],
        [B("ci_s_iam")],
    ], desc="Each integration capability is installed by its own operator and managed from the Platform UI.")]],
        base=[B("ci_p_ocp", tone="hw"), B("ci_h_dp", tone="hw")], w=5),
])

# ================================================================== Data
_fig("wxdata", "IBM watsonx.data architecture", ["wxd", "wxdinst"], [
    FZ(USERS, "cust", [[A("wd_u_sql")], [A("wd_u_spark")]], actor=A("wd_u_web", "Administrators", "infrastructure manager"), w=1.25),
    FZ("IBM SaaS or the customer's Software Hub", "high", [[G("wd_o_svc", "watsonx.data", [
        [_grp("Engines", "Query and processing engines that share the same tables.", [[B("wd_a_presto"), B("wd_a_spark"), B("wd_a_milvus"), B("wd_a_ext")]])],
        [B("wd_s_cat"), B("wd_s_acc"), B("wd_s_tf")],
    ], desc="An open lakehouse: engines, a shared metadata service and access control over open table formats.")]],
        base=[B("wd_d_obj", tone="hw"), B("wd_d_fmt", tone="hw")], w=5),
])

_fig("wxdint", "IBM watsonx.data integration architecture", ["dint", "swh54"], [
    FZ("Sources", "cust", [[B("di_o_remote")]], actor=A("di_u_eng"), w=1.25),
    FZ("IBM SaaS or the customer's Software Hub", "high", [[G("di_s_ctl", "watsonx.data integration", [
        [B("di_a_ds"), B("di_a_rep"), B("di_a_str")],
        [B("di_a_udi"), B("di_a_obs")],
        [B("di_s_ctl", "Control plane")],
    ], desc="One control plane designs and monitors batch, replication, streaming and unstructured pipelines.")]],
        aside=B("di_d_tgt"),
        base=[B("di_p_ocp", tone="hw")], w=5),
])

_fig("wxdintel", "IBM watsonx.data intelligence architecture", ["dintel", "swh54"], [
    FZ(USERS, "cust", [[B("dl_u_agent")]], actor=A("dl_u_stew"), w=1.25),
    FZ("IBM SaaS or the customer's Software Hub", "high", [[G("dl_o_svc", "watsonx.data intelligence", [
        [B("dl_a_cat"), B("dl_a_dq"), B("dl_a_lin"), B("dl_a_dp")],
        [B("dl_s_prot")],
        [B("dl_d_meta")],
    ], desc="Catalog, quality, lineage and data products over one metadata repository, with protection rules enforced on use.")]],
        base=[B("dl_p_ocp", tone="hw")], w=5),
])

_fig("mdm", "IBM Master Data Management architecture", ["mdm", "swh54"], [
    FZ("Source systems", "cust", [[B("md_s_api")]], actor=A("md_u_stew"), w=1.25),
    FZ("IBM SaaS or the customer's Software Hub", "high", [[G("md_o_svc", "Master Data Management", [
        [B("md_a_model"), B("md_a_match")],
        [B("md_d_store")],
    ], desc="Records from source systems are standardised, matched and linked into trusted entities.")]],
        base=[B("md_p_ocp", tone="hw")], w=4),
])

_fig("envizi", "IBM Envizi ESG Suite architecture", ["envizi"], [
    FZ("Customer data sources", "cust", [[B("ev_s_conn")]], actor=A("ev_u_sus"), w=1.25),
    FZ("IBM-managed SaaS", "ibm", [[G("ev_o_saas", "Envizi ESG Suite", [
        [B("ev_a_calc"), B("ev_a_rep"), B("ev_a_tgt")],
        [B("ev_d_store")],
    ], desc="Collects activity data, calculates emissions and produces disclosure reports.")]],
        base=[B("ev_h_cloud", tone="hw")], w=4),
])

_fig("contentcortex", "IBM Content Cortex 26.0.1 architecture", ["cc", "ccdocs", "ccprem"], [
    FZ(USERS, "cust", [[B("cx_u_agent")], [B("cx_u_prem")]], actor=A("cx_u_nav", "Content users", "IBM Content Navigator"), w=1.3),
    FZ(CLUSTER, "high", [[G("cx_o_content", "Content Cortex", [
        [B("cx_a_cpe"), B("cx_a_ret"), B("cx_a_arch")],
        [B("cx_s_api"), B("cx_s_mcp"), B("cx_s_gw"), B("cx_s_wdu")],
        [B("cx_d_db"), B("cx_d_obj"), B("cx_d_vec")],
    ], desc="The Content Platform Engine repository with AI services, deployed and run by its operators.")]],
        base=[B("cx_p_ocp", tone="hw"), B("cx_i_any", tone="hw")], w=5),
])

# ================================================================== Platform and storage
_fig("openshift", "Red Hat OpenShift 5.0 architecture", ["ocp50", "ocp422"], [
    FZ(USERS, "cust", [[A("oc_u_cli")], [B("oc_u_ls")]], actor=A("oc_u_con", "Administrators and developers", "web console"), w=1.2),
    FZ("Any infrastructure", "high", [[G(None, "Red Hat OpenShift cluster", [
        [_grp("Workloads", "What runs on the platform, side by side.", [[B("oc_a_virt"), B("oc_a_mesh"), B("oc_a_pipe"), B("oc_a_ai")]])],
        [B("oc_s_ing"), B("oc_s_olm"), B("oc_s_obs"), B("oc_s_acm")],
        [B("oc_o_cp"), B("oc_o_crio"), B("oc_o_sec")],
        [B("oc_p_rhcos"), B("oc_p_net"), B("oc_d_csi")],
    ], desc="Kubernetes with an immutable OS, networking, storage, operators and observability as one platform.")]],
        base=[B("oc_i_self", tone="hw"), B("oc_i_managed", tone="hw"), B("oc_h_arch", tone="hw")], w=5),
])

_fig("fusion", "IBM Fusion 2.14 architecture", ["fusion", "fus214"], [
    FZ("Applications on OpenShift", "cust", [[B("fu_s_csi")]], actor=A("fu_u_con", "Administrators", "Fusion console"), w=1.2),
    FZ("Fusion software or Fusion HCI", "high", [[G("fu_o_op", "IBM Fusion", [
        [B("fu_a_fdf"), B("fu_a_gdp"), B("fu_a_br")],
        [B("fu_a_dc"), B("fu_a_cas"), B("fu_a_bp"), B("fu_a_sov")],
        [B("fu_o_fips"), B("fu_d_disk")],
    ], desc="Storage, backup and data services for OpenShift, as software on any cluster or as the Fusion HCI appliance.")]],
        base=[B("fu_p_ocp", "Red Hat OpenShift", tone="hw"), B("fu_h_hci", tone="hw")], w=5),
])

_fig("scale", "IBM Storage Scale 6.0 architecture", ["scale", "scale601", "scaledoc"], [
    FZ("Clients", "cust", [[B("sc_u_ai")], [B("sc_p_os")]], actor=A("sc_u_admin"), w=1.25),
    FZ("Storage Scale cluster", "high", [[G("sc_o_nodes", "IBM Storage Scale", [
        [B("sc_a_fs")],
        [B("sc_a_cas"), B("sc_a_afm"), B("sc_a_mt")],
        [B("sc_s_proto"), B("sc_s_gds"), B("sc_s_mgmt")],
        [B("sc_d_pools")],
    ], desc="One global namespace across nodes, sites and tiers, served by the parallel file system and protocol nodes.")]],
        base=[B("sc_i_sys", tone="hw"), B("sc_i_sw", tone="hw")], w=5),
])

# ================================================================== Security and sovereignty
_fig("vault", "HashiCorp Vault 2.2 architecture", ["vaultra", "vault"], [
    FZ("Clients", "cust", [[B("va_u_apps")], [B("va_u_agents")]], actor=A("va_u_ops"), w=1.3),
    FZ("Self-managed or HCP Vault Dedicated", "high", [[G("va_o_cluster", "Vault cluster", [
        [_grp("Secrets engines", "Mounted engines that issue, store or use secrets.", [[B("va_a_dyn"), B("va_a_pki"), B("va_a_transit"), B("va_a_sync")]])],
        [B("va_s_policy"), B("va_a_reg"), B("va_s_ibmid")],
        [B("va_d_raft")],
    ], desc="Active and standby nodes behind one API; every request is authenticated, checked against policy and audited.")]],
        base=[B("va_i_seal", tone="hw"), B("va_p_any", tone="hw"), B("va_i_hcp", tone="hw")], w=5),
])

_fig("guardium", "IBM Guardium Data Security Center architecture", ["gdsc", "gdocs"], [
    FZ("Monitored data and AI estate", "cust", [[B("gd_s_conn")]], actor=A("gd_u_dba"), w=1.3),
    FZ("IBM SaaS or software", "ibm", [[G("gd_o_svc", "Guardium Data Security Center", [
        [B("gd_a_dspm"), B("gd_a_ddr"), B("gd_a_ai")],
        [B("gd_a_qs"), B("gd_a_agent")],
        [B("gd_d_store")],
    ], desc="One platform for data and AI security posture, activity monitoring, AI security and cryptography inventory.")]],
        aside=A("gd_u_sec"),
        base=[B("gd_p_saas", tone="hw")], w=5),
])

_fig("verify", "IBM Verify architecture", ["verify", "ivia"], [
    FZ(USERS, "cust", [[A("vf_u_agents")], [B("vf_o_bridge")]], actor=A("vf_u_people"), w=1.25),
    FZ("Verify SaaS or self-managed Verify Identity Access", "high", [[G(None, "IBM Verify", [
        [B("vf_a_sso"), B("vf_a_adapt"), B("vf_a_gov")],
        [B("vf_s_api")],
        [_grp("Verify Identity Access containers", "The self-managed runtime for web and federated access.", [[B("vf_o_wrp"), B("vf_o_rt"), B("vf_o_cfg"), B("vf_d_dsc")]])],
    ], desc="Single sign-on, adaptive access and identity governance, as SaaS or as self-managed containers.")]],
        base=[B("vf_p_k8s", tone="hw"), B("vf_i_saas", tone="hw")], w=5),
])

# ================================================================== Systems
_fig("z", "IBM z17 and LinuxONE 5 architecture", ["z17", "spyre"], [
    FZ("Users and channels", "cust", [[B("z_s_sec")]], actor=A("z_u_ops"), w=1.2),
    FZ("Customer data centre", "high", [[G(None, "IBM z17 or LinuxONE 5", [
        [B("z_a_tx"), B("z_a_linux"), B("z_a_ai")],
        [B("z_o_os"), B("z_s_crypto")],
        [B("z_p_prsm"), B("z_d_db")],
        [B("z_h_telum"), B("z_h_spyre")],
    ], desc="Transaction systems, Linux and AI on one system, partitioned by PR/SM and secured with on-chip cryptography.")]],
        base=[B("z_d_ds8k", tone="hw"), B("z_h_rack", tone="hw")], w=5),
])

_fig("power", "IBM Power11 architecture", ["p11", "p1112"], [
    FZ("Operations", "cust", [[B("p_u_auto")]], actor=A("p_u_ops"), w=1.2),
    FZ("Data centre or Power Virtual Server", "high", [[G(None, "IBM Power11 server", [
        [B("p_a_core"), B("p_a_linux"), B("p_a_ai")],
        [B("p_s_qs"), B("p_s_ha"), B("p_d_db")],
        [B("p_o_vm")],
        [B("p_h_spyre")],
    ], desc="AIX, IBM i and Linux partitions on PowerVM, with Spyre for AI and quantum-safe security.")]],
        base=[B("p_h_models", tone="hw"), B("p_h_s1112", tone="hw"), B("p_i_dc", tone="hw")], w=5),
])
