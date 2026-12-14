"""Deep reference architecture for the automation and decision products: IBM Business
Automation Workflow, IBM Operational Decision Manager and IBM Decision Optimization."""
from prod_common import C, N, L, T

DEEP = {}

# ================================================================== Business Automation Workflow
DEEP["baw"] = dict(
    src={
        "cp4bdr": ("Disaster recovery in Cloud Pak for Business Automation, IBM Docs", "https://ibm.com/docs/SSYHZ8_24.0.0/com.ibm.dba.managing/topics/tsk_overview_dr.html"),
    },
    extra={
        "bw_a_proc": [
            C("bw_z_bpd", "Process definitions", "BPMN 2.0", "Activities, gateways, timers and events modelled in the process designer."),
            C("bw_z_svc", "Services and service flows", "integration steps", "Call REST, SOAP, MQ and databases from a process."),
            C("bw_z_task", "Human tasks", "teams and routing", "Assigned by team, role or rule; with deadlines and escalation."),
            C("bw_z_coach", "Coaches", "task user interfaces", "Forms built with reusable views."),
            C("bw_z_ver", "Snapshots and versions", "deployment units", "Process apps are deployed as snapshots; instances keep their snapshot or migrate."),
        ],
        "bw_a_case": [
            C("bw_z_ctype", "Case types", "properties, documents, tasks", "Case data, documents in the content store and discretionary tasks."),
            C("bw_z_cact", "Activities", "ad hoc or planned", "Case workers add activities as the situation demands."),
        ],
        "bw_o_cp4ba": [
            C("bw_z_wfs", "Workflow server", "process and case runtime", "Runs process and case instances; scaled with replicas."),
            C("bw_z_wfa", "Workflow authoring", "Workflow Center", "Design and test environment, kept separate from runtime."),
            C("bw_z_pfs", "Process Federation Server", "one task list", "Federates task lists across several workflow servers."),
            C("bw_z_ums", "User Management and Zen", "identity", "Single sign-on and user directories for the Cloud Pak."),
        ],
        "bw_s_bai": [
            C("bw_z_evt", "Event emitter", "to Kafka", "Process and case events are emitted to Kafka."),
            C("bw_z_dash", "Dashboards", "OpenSearch", "Operational dashboards on process performance."),
        ],
        "bw_d_db": [
            C("bw_z_db_rt", "Runtime database", "process instances", "Instances, tasks and variables."),
            C("bw_z_db_au", "Authoring database", "process apps", "Process apps and snapshots."),
        ],
    },
    traces=[{"id": "bw_t_swap", "n": "A tail swap is approved and executed",
             "steps": [("bw_u_agent", "An Orchestrate agent proposes a tail swap and starts a process through the BAW MCP server."),
                       ("bw_z_wfs", "The workflow server creates the process instance."),
                       ("bw_z_task", "A duty manager gets an approval task."),
                       ("bw_z_svc", "On approval a service flow updates the operations system."),
                       ("bw_z_evt", "Events go to Kafka for Business Automation Insights.")]}],
    ref=dict(nodes=[
        N("b_usr", "users", 0.5, "Task workers", "Workplace", "bw_u_wp"),
        N("b_ag", "users", 2, "AI agents", "BAW MCP server", "bw_u_agent"),
        N("b_auth", "users", 3.5, "Process authors", "Workflow Center", "bw_u_auth"),
        N("b_zen", "edge", 1.25, "Cloud Pak front door", "Zen, IAM, routes", "bw_z_ums"),
        N("b_pfs", "edge", 3, "Process Federation", "one task list", "bw_z_pfs"),
        N("b_op", "ctl", 0.5, "CP4BA operator", "26.0.0", "bw_o_cp4ba"),
        N("b_wfa", "ctl", 2.5, "Workflow authoring", "snapshots", "bw_z_wfa"),
        N("b_wfs", "run", 1, "Workflow server", "process and case", "bw_z_wfs"),
        N("b_svc", "run", 2.5, "Service flows", "REST, MQ, DB", "bw_z_svc"),
        N("b_gen", "run", 4, "Gen AI and agents", "model gateway", "bw_a_gen"),
        N("b_db", "state", 0.5, "Process database", "PostgreSQL, Db2", "bw_d_db"),
        N("b_cc", "state", 2, "Content store", "Content Cortex", "bw_d_fn"),
        N("b_kafka", "state", 3.5, "Kafka", "process events", "bw_z_evt"),
        N("b_bai", "plat", 3.5, "Automation Insights", "BAI dashboards", "bw_s_bai"),
        N("b_sys", "plat", 1.5, "Business systems", "ERP, ops, ODM", None),
    ], links=[
        L("b_usr", "b_zen", "work on tasks"), L("b_ag", "b_zen", "start process"), L("b_auth", "b_wfa", "design", "ctl"),
        L("b_zen", "b_wfs", "route"), L("b_pfs", "b_wfs", "federate tasks"), L("b_wfa", "b_wfs", "deploy snapshot", "ctl"),
        L("b_op", "b_wfs", "reconcile", "ctl"), L("b_wfs", "b_svc", "invoke"), L("b_svc", "b_sys", "integrate"),
        L("b_wfs", "b_gen", "AI step"), L("b_wfs", "b_db", "JDBC"), L("b_wfs", "b_cc", "case documents"),
        L("b_wfs", "b_kafka", "events", "obs"), L("b_kafka", "b_bai", "dashboards", "obs"), L("b_usr", "b_pfs", "task list"),
    ]),
    planes=[
        ("Control plane", "The CP4BA operator deploys workflow authoring and runtime; authors design process apps in Workflow Center and deploy snapshots to runtime servers."),
        ("Data plane", "Workflow servers run process and case instances, assign human tasks and call services, decisions, AI steps and agents."),
        ("State and insight", "Instances live in the process database, case documents in Content Cortex; events flow through Kafka to Business Automation Insights."),
    ],
    dec=[
        ("Workflow in BAW or in Maximo?", "Work orders, approvals and maintenance scheduling stay in Maximo; BAW runs operations work outside Maximo such as tail swaps and readiness gates.", "Avoids duplicating Maximo's native workflow."),
        ("Container or traditional install?", "Containers on OpenShift through CP4BA for new work.", "Operator-managed upgrades and scaling."),
        ("Where do rules live?", "Decisions in ODM, called from the process.", "Business users change rules without redeploying processes."),
    ],
    topo=[
        T("Single cluster, separate authoring", "Production", "Authoring and runtime in separate namespaces or clusters; runtime replicas across zones; database with HA.",
          "Minutes", "Zero to seconds (database HA)",
          [("Authoring", ["Workflow Center", "Authoring database"]), ("Runtime", ["Workflow servers x3", "Runtime database with HA"])],
          "Snapshot deployment"),
        T("Active-passive DR", "Regional DR", "Second cluster with the same CR; database and content store replicated; deployed scaled down.",
          "Hours", "Minutes (database replication)",
          [("Primary", ["CP4BA runtime"]), ("DR", ["CP4BA scaled down", "Replicated databases"])],
          "Database and storage replication", src=["cp4bdr"]),
    ],
    ha=[
        ("Workflow server", "Several replicas.", "Configuration in the CR and Git.", "Scale up in DR."),
        ("Process database", "Database HA (for example PostgreSQL replicas or Db2 HADR).", "Database backups.", "Database replication."),
        ("Content store", "Content Cortex replicas.", "Database and storage backups.", "Replicate."),
        ("Business Automation Insights", "Kafka and OpenSearch replicas.", "Index snapshots.", "Rebuild from events."),
    ],
    sec=[
        ("Identity and access", "Cloud Pak identity with SSO to the enterprise IdP; teams and roles drive task routing.", "cp4ba26"),
        ("Network", "Routes with TLS; network policies between components.", None),
        ("Data protection", "Process variables with personal data can be masked in tracking and logs.", None),
        ("Secrets and keys", "Database and service credentials in secrets, optionally from Vault.", None),
        ("Audit and compliance", "Process history records who did what and when.", None),
        ("AI and agents", "Agents start processes through the MCP server with their own credentials; approvals keep a human in the loop.", "baw26"),
    ],
    ints=[
        ("in", "Users", "Workplace, Process Portal", "SSO", "Tasks"),
        ("in", "AI agents and applications", "BAW MCP server, REST", "OAuth or API keys", "Start and query processes"),
        ("out", "Business systems", "REST, SOAP, MQ, JDBC", "Service credentials", "Service flows"),
        ("out", "Decisions", "ODM REST", "Basic or OAuth", "Business rules"),
        ("out", "Events", "Kafka", "SASL", "Insights"),
    ],
    ops=[
        ("Install", "CP4BA operator with the BAW pattern; separate authoring from runtime."),
        ("Deployment", "Promote snapshots through test and production; migrate running instances when needed."),
        ("Monitoring", "Process dashboards in BAI; platform metrics in Prometheus."),
        ("Sizing", "Concurrent users, process starts per hour and task volume."),
    ],
)

# ================================================================== Operational Decision Manager
DEEP["odm"] = dict(
    src={
        "odmdoc": ("IBM Operational Decision Manager 9.6 documentation", "https://www.ibm.com/docs/odm/9.6.0"),
        "odmtopo": ("Topology for ODM on premises, IBM Community", "https://community.ibm.com/community/user/automation/blogs/pierre-andre-paumelle1/2023/11/23/topology-for-odm-on-premise"),
    },
    extra={
        "od_a_dc": [
            C("od_z_proj", "Decision services and projects", "branches", "Rules, decision tables and models organised in branches with releases and change activities."),
            C("od_z_test", "Testing and simulation", "scenarios", "Business users test and simulate rule changes before release."),
            C("od_z_gov", "Governance", "releases, approvals", "Releases and approvals before rules reach production."),
        ],
        "od_a_ds": [
            C("od_z_res", "Rule Execution Server console", "RuleApps", "Deploys and manages RuleApps and rulesets."),
            C("od_z_xu", "Execution units", "rule engine", "Execute rulesets in-process with the decision runner."),
            C("od_z_htds", "Hosted transparent decision service", "REST and SOAP", "Each ruleset exposed as a service."),
            C("od_z_runner", "Decision runner", "tests", "Runs test suites and simulations for Decision Center."),
        ],
        "od_u_agent": [
            C("od_z_mcp", "Decision MCP tools", "agents call decisions", "Rulesets exposed as tools so agents get the same answer as applications.", src=["odm96"]),
        ],
    },
    traces=[{"id": "od_t_dec", "n": "An agent asks whether a rebooking qualifies for compensation",
             "steps": [("od_u_agent", "The agent calls the compensation decision as a tool."),
                       ("od_z_htds", "The decision service receives the request."),
                       ("od_z_xu", "The rule engine evaluates the regulation rules."),
                       ("od_s_api", "The answer and the rules that fired return to the agent.")]}],
    ref=dict(nodes=[
        N("d_biz", "users", 0.5, "Business users", "Decision Center", "od_u_biz"),
        N("d_dev", "users", 2, "Developers", "Rule Designer", "od_u_dev"),
        N("d_app", "users", 3.5, "Applications", "REST, Java", None),
        N("d_ag", "users", 5, "AI agents", "MCP tools", "od_u_agent"),
        N("d_lb", "edge", 4.25, "Decision service API", "REST, JSON", "od_s_api"),
        N("d_dc", "ctl", 1.25, "Decision Center", "author, test, govern", "od_a_dc"),
        N("d_res", "ctl", 3, "RES console", "deploy RuleApps", "od_z_res"),
        N("d_run", "run", 1.25, "Decision runner", "tests, simulation", "od_z_runner"),
        N("d_ds", "run", 3, "Decision Server Rules", "execution units", "od_a_ds"),
        N("d_hpa", "run", 4.5, "Runtime replicas", "autoscaled", "od_o_k8s"),
        N("d_db", "state", 1.25, "Decision Center DB", "rules repository", "od_d_db"),
        N("d_resdb", "state", 3, "RES database", "RuleApps", None),
        N("d_sys", "plat", 3.5, "Calling systems", "BAW, apps", None),
    ], links=[
        L("d_biz", "d_dc", "edit rules"), L("d_dev", "d_dc", "publish projects", "ctl"), L("d_app", "d_lb", "decide"), L("d_ag", "d_lb", "decide"),
        L("d_lb", "d_ds", "execute"), L("d_dc", "d_run", "test"), L("d_dc", "d_res", "deploy release", "ctl"), L("d_res", "d_resdb", "store RuleApp"),
        L("d_ds", "d_resdb", "load ruleset"), L("d_dc", "d_db", "store"), L("d_ds", "d_hpa", "scale out"), L("d_hpa", "d_sys", "answers"),
    ]),
    planes=[
        ("Control plane", "Decision Center is where rules are written, tested, governed and released; the RES console deploys RuleApps to runtimes."),
        ("Data plane", "Decision Server runtimes execute rulesets for applications, processes and agents over REST, scaling horizontally."),
        ("Repository", "The Decision Center database stores rule projects and history; the RES database stores deployed RuleApps."),
    ],
    dec=[
        ("Rules in code or in ODM?", "Policy rules that business owners change (eligibility, compensation, pricing) in ODM.", "Changes go live through governance without a software release."),
        ("Share decisions between apps and agents?", "Yes: the same decision service as a REST API and an MCP tool.", "Agents and systems give the same, explainable answer."),
        ("How to scale runtimes?", "Stateless Decision Server replicas with autoscaling.", "Rule execution is stateless per call."),
    ],
    topo=[
        T("Authoring and runtime separated", "Production", "Decision Center in one environment; several Decision Server runtimes per environment.",
          "Minutes", "Zero for runtimes; database HA for repository",
          [("Authoring", ["Decision Center", "Repository DB"]), ("Runtime", ["Decision Server replicas", "RES DB"])],
          "Release deployment", src=["odmtopo"]),
        T("Runtimes in two sites", "Regional DR", "Runtimes active in both sites reading the same RuleApps; Decision Center recovered from backup.",
          "Minutes (runtimes); hours (authoring)", "Backup interval for authoring",
          [("Site A", ["Decision Server replicas"]), ("Site B", ["Decision Server replicas"])],
          "RuleApps deployed to both"),
    ],
    ha=[
        ("Decision Server", "Stateless replicas.", "RuleApps exported.", "Runtimes in both sites."),
        ("Decision Center", "Replicas.", "Database backups.", "Restore."),
        ("Databases", "Database HA.", "Backups.", "Replication."),
        ("RES console", "One per environment.", "RuleApp archives.", "Redeploy."),
    ],
    sec=[
        ("Identity and access", "Decision Center groups decide who edits which branch; OIDC or LDAP authentication.", "odmdoc"),
        ("Network", "Runtimes reached only through an API gateway or internal services.", None),
        ("Audit and compliance", "Every rule change and release recorded with author and approval.", None),
        ("Data protection", "Requests may hold personal data; disable payload logging in production.", None),
        ("AI and agents", "Agents call decisions as tools, so outcomes are rule-based and explainable.", "odm96"),
    ],
    ints=[
        ("in", "Applications and processes", "REST/JSON, Java API", "Basic or OAuth", "Decisions"),
        ("in", "AI agents", "MCP tools", "OAuth", "Decisions"),
        ("in", "Developers", "Rule Designer (Eclipse)", "Decision Center credentials", "Publish projects"),
        ("both", "Decision Center to RES", "REST deployment", "Admin credentials", "Release deployment"),
        ("out", "Monitoring", "Metrics endpoints", "None or token", "Runtime health"),
    ],
    ops=[
        ("Install", "Helm or CP4BA on OpenShift, Kubernetes or EKS."),
        ("Release", "Govern releases in Decision Center; deploy with RES or pipelines."),
        ("Scaling", "Horizontal pod autoscaling on Decision Server."),
        ("Sizing", "Decisions per second and ruleset size."),
    ],
)

# ================================================================== Decision Optimization
DEEP["decisionopt"] = dict(
    src={},
    extra={
        "do_a_cplex": [
            C("do_z_lp", "LP and MIP", "linear and mixed integer", "Plans and schedules with costs and constraints."),
            C("do_z_cp", "Constraint programming", "scheduling", "Detailed scheduling such as crews, stands and berths."),
            C("do_z_docplex", "docplex and OPL", "modelling", "Python and OPL modelling languages."),
        ],
        "do_s_dep": [
            C("do_z_job", "Jobs", "asynchronous", "Each solve is a job with inputs, outputs and logs."),
            C("do_z_size", "Deployment sizes", "S, M, L, XL", "CPU and memory per solve."),
        ],
        "do_a_exp": [
            C("do_z_scen", "Scenarios", "compare plans", "Scenarios with different data and constraints compared side by side."),
            C("do_z_mb", "Modeling Assistant", "natural language", "Build models without code for common problem types."),
        ],
    },
    traces=[{"id": "do_t_stand", "n": "A stand plan is re-optimised after a delay",
             "steps": [("do_u_mod", "Operations trigger a re-plan after a late arrival."),
                       ("do_s_dep", "The deployed model receives the flights and stands as input tables."),
                       ("do_z_cp", "CPLEX constraint programming assigns stands."),
                       ("do_d_in", "The plan is returned as output tables.")]}],
    ref=dict(nodes=[
        N("p_mod", "users", 1, "Modellers", "notebooks, experiments", "do_u_mod"),
        N("p_app", "users", 3.5, "Applications and agents", "REST jobs", None),
        N("p_api", "edge", 3.5, "Deployment API", "REST", "do_s_dep"),
        N("p_exp", "ctl", 1, "Experiments", "scenarios", "do_a_exp"),
        N("p_dep", "ctl", 3.5, "Deployed models", "versions, sizes", "do_s_dep"),
        N("p_job", "run", 2.25, "Solve jobs", "queued", "do_z_job"),
        N("p_cplex", "run", 3.75, "CPLEX engines", "LP, MIP, CP", "do_a_cplex"),
        N("p_tab", "state", 3, "Input and output tables", "per job", "do_d_in"),
        N("p_proj", "state", 1, "Project assets", "models, data", None),
        N("p_ocp", "plat", 2.5, "OpenShift via Software Hub", "or SaaS", "do_p_ocp"),
    ], links=[
        L("p_mod", "p_exp", "build models"), L("p_exp", "p_proj", "save"), L("p_exp", "p_dep", "promote", "ctl"),
        L("p_app", "p_api", "submit job"), L("p_api", "p_job", "queue"), L("p_dep", "p_job", "model version", "ctl"),
        L("p_job", "p_cplex", "solve"), L("p_cplex", "p_tab", "results"), L("p_job", "p_tab", "inputs"), L("p_cplex", "p_ocp", "runs on"),
    ]),
    planes=[
        ("Control plane", "Experiments build and compare models; deployment spaces hold versioned models with sizes."),
        ("Data plane", "Applications submit jobs with input tables; CPLEX engines solve and return output tables."),
        ("Assets", "Projects keep models and data; each job keeps its inputs, outputs and logs."),
    ],
    dec=[
        ("Optimise in the operations system or separately?", "Separately, as a deployed model called by the operations system or a process.", "The model can change without changing the operations system."),
        ("Which technique?", "MIP for planning, constraint programming for detailed scheduling.", "Each solves its problem class best."),
        ("How large a deployment?", "Size per model by solve time tests.", "Large models need more memory, not more replicas."),
    ],
    topo=[
        T("SaaS", "Most deployments", "Models deployed to IBM SaaS and called over REST.", "Service-managed", "Service-managed",
          [("IBM SaaS", ["Deployment spaces", "Solve engines"])], "HTTPS", src=["opt"]),
        T("Software Hub", "On premises", "Decision Optimization service on Software Hub 5.4.", "Hours", "Backup interval",
          [("Cluster", ["Decision Optimization service", "Project storage"])], "Software Hub backup", src=["swh54"]),
    ],
    ha=[
        ("Solve engines", "Several engine pods.", "Stateless.", "Redeploy."),
        ("Deployment spaces", "Platform services replicated.", "Software Hub backup.", "Restore."),
        ("Jobs", "Retried on failure by the caller.", "Inputs and outputs kept with the job.", "Resubmit."),
        ("Projects", "Platform storage.", "Backup.", "Restore."),
    ],
    sec=[
        ("Identity and access", "Platform IAM; API keys per calling application.", None),
        ("Network", "REST over TLS.", None),
        ("Data protection", "Job data retained only as long as needed.", None),
        ("Audit and compliance", "Job history shows who ran which model on which data.", None),
        ("Platform and supply chain", "Runs on Software Hub on OpenShift.", "swh54"),
    ],
    ints=[
        ("in", "Applications and processes", "REST jobs", "Bearer token", "Solve"),
        ("in", "Modellers", "Notebooks, experiments", "Platform login", "Build"),
        ("out", "Data sources", "Connections", "Credentials", "Input data"),
        ("out", "Results", "Output tables, files", "Platform", "Plans"),
        ("in", "Agents", "REST tool", "Token", "What-if plans"),
    ],
    ops=[
        ("Model lifecycle", "Version models and test solve times before promotion."),
        ("Performance", "Set time limits and gaps per job."),
        ("Capacity", "Size engines by model size and concurrency."),
        ("Monitoring", "Job durations and failures."),
    ],
)
