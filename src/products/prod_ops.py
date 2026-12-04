"""Build, operate and FinOps products: IBM Bob, IBM Concert, Red Hat Ansible Automation Platform,
HashiCorp Terraform, IBM Instana, Apptio, Cloudability and Kubecost."""
from prod_common import C, D, own

SRC = {
    "bob": ("Introducing IBM Bob, IBM Newsroom, 28 April 2026", "https://newsroom.ibm.com/2026-04-28-introducing-ibm-bob-ai-development-partner-that-takes-enterprises-from-ai-assisted-coding-to-production-ready-software"),
    "secoder": ("Announcing IBM Concert Secure Coder, IBM", "https://www.ibm.com/new/announcements/announcing-ibm-concert-secure-coder-bringing-security-to-the-moment-code-is-written"),
    "dvbob": ("Build AI agents with IBM Bob and watsonx Orchestrate, IBM Developer", "https://developer.ibm.com/tutorials/build-agents-mcp-tools-watsonx-orchestrate-using-bob/"),
    "dvinst": ("Build observability dashboards with Bob, Instana, Concert, IBM Developer", "https://developer.ibm.com/tutorials/observability-security-dashboards-bob-instana-concert/"),
    "concertp": ("IBM Concert platform advances the path to cross-domain agentic IT operations, IBM, 27 October 2026", "https://www.ibm.com/new/announcements/ibm-concert-platform-advances-the-path-to-cross-domain-agentic-it-operations"),
    "concert": ("IBM Concert Observe", "https://www.ibm.com/products/concert/observe"),
    "concertaws": ("Announcing IBM Concert SaaS availability on AWS Marketplace, AWS blog", "https://aws.amazon.com/blogs/ibm-redhat/announcing-ibm-concert-saas-availability-on-aws-marketplace"),
    "aap": ("Red Hat Ansible Automation Platform 2.6 components, Red Hat documentation", "https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.6/html/planning_your_installation/ref-aap-components"),
    "aap27": ("What's new in Red Hat Ansible Automation Platform 2.7, Red Hat Developer, 10 June 2026", "https://developers.redhat.com/articles/2026/06/10/whats-new-red-hat-ansible-automation-platform-2-7"),
    "aap27rn": ("Ansible Automation Platform 2.7 release notes (async releases), Red Hat documentation", "https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.7/whats_new-aap_27_2026_10_05"),
    "bobsh": ("IBM Bob expands to self-hosted environments, IBM, 1 October 2026", "https://www.ibm.com/new/announcements/ibm-bob-expands-to-self-hosted-environments-for-sensitive-and-mission-critical-enterprise-software"),
    "bobshnr": ("IBM introduces self-hosted deployment for IBM Bob, IBM Newsroom, 1 October 2026", "https://newsroom.ibm.com/2026-10-01-ibm-introduces-self-hosted-deployment-for-ibm-bob-to-help-enterprises-advance-ai-sovereignty-and-governance"),
    "insnext": ("The next chapter for Instana Self-Hosted: why it's time to move to Standard Edition, IBM Community, 17 September 2026", "https://community.ibm.com/community/user/blogs/martin-zabojnik/2026/09/17/the-next-chapter-for-instana-self-hosted"),
    "kuberel": ("IBM Kubecost releases, GitHub (kubecost/kubecost)", "https://github.com/kubecost/kubecost/releases"),
    "kube31": ("IBM Kubecost 3.1: Kubernetes resource quota rightsizing, Apptio blog", "https://www.apptio.com/blog/ibm-kubecost-3-1-kubernetes-resource-quota-rightsizing/"),
    "aaprn": ("Red Hat Ansible Automation Platform 2.6 release notes", "https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.6/html-single/release_notes/index"),
    "tfearch": ("Terraform Enterprise architecture, HashiCorp Validated Design", "https://developer.hashicorp.com/validated-designs/terraform/installation-guide/architecture"),
    "tfe21": ("Terraform Enterprise 2.1.x releases, HashiCorp", "https://developer.hashicorp.com/terraform/enterprise/releases/2.1.x"),
    "tfagent": ("Terraform advances infrastructure lifecycle management for the agentic era, HashiCorp", "https://hashicorp.com/blog/terraform-advances-infrastructure-lifecycle-management-for-the-agentic-era"),
    "insarch": ("Instana backend components, IBM Docs", "https://www.ibm.com/docs/en/SSE1JP5/src/pages/self_hosted/backend_architecture.html"),
    "inssh": ("Installing and configuring self-hosted Instana backend, IBM Docs", "https://www.ibm.com/docs/en/SSE1JP5/src/pages/self_hosted/index.html"),
    "dvotel": ("Updated Instana plug-in for OpenTelemetry, IBM Community", "https://community.ibm.com/community/user/blogs/zhen-gao/2024/05/15/updated-instana-plug-in-for-opentelemetry"),
    "itops": ("IBM observability solutions (Instana)", "https://ibm.com/observability"),
    "apptio": ("Apptio, an IBM company", "https://www.apptio.com/"),
    "cloud": ("IBM Cloudability", "https://www.apptio.com/products/cloudability/"),
    "kube": ("IBM Kubecost", "https://www.ibm.com/products/kubecost"),
    "kube3": ("IBM Kubecost 3.0: faster, smarter, and built for scale, Apptio blog, 30 September 2025", "https://www.apptio.com/blog/ibm-kubecost-3-0-faster-smarter-and-built-for-scale/"),
    "dvturbo": ("IBM Turbonomic announces preview of integration with IBM Kubecost Free and OpenCost, IBM Community", "https://community.ibm.com/community/user/blogs/jason-shaw/2025/10/01/turbonomic-integration-with-kubecost-free-opencost"),
}

SAAS_HW = lambda p: C(p + "_h_cloud", "IBM-managed cloud infrastructure", "SaaS", "Runs on IBM-operated cloud infrastructure; the customer has no hardware to size.")

# ================================================================== IBM Bob
BOB = {
    "id": "bob", "name": "IBM Bob", "short": "IBM Bob", "family": "Build, operate and FinOps", "wb": ["op_bob"],
    "version": "SaaS and self-hosted", "versionNote": "SaaS GA 28 April 2026; self-hosted GA 30 September 2026, including air-gapped, with customer-provided models",
    "summary": "AI development partner across the software lifecycle: role-based agents plan, write, test, document and modernise code under enterprise policy, with every action traceable.",
    "layers": {
        "ux": [
            C("bo_u_dev", "Developers and architects", "IDE and BobShell", "Persona-based modes embed Bob in each role; BobShell is a CLI that records an agentic process log as it works.", src=["bob"]),
            C("bo_u_lead", "Engineering leads", "approvals", "Configurable approval checkpoints, from manual approval to auto-approval by task type.", src=["bob"]),
        ],
        "app": [
            C("bo_a_agents", "Role-based agents", "discovery to operations", "Agents coordinate across discovery, planning, design, coding, testing, deployment and operations.",
              C("bo_a_plan", "Planning and design", "break work down", "Turns a requirement into steps and designs.", src=["bob"]),
              C("bo_a_code", "Code, tests and documentation", "generation", "Writes and explains code, tests, documentation and pipelines.", src=["bob"]),
              C("bo_a_mod", "Modernisation", "language and framework upgrades", "Specialised agents for upgrades such as Java versions.", src=["bob"]),
              C("bo_a_orch", "Agents and MCP tools", "for watsonx Orchestrate", "Generates Orchestrate agents and MCP tools from a description.", src=["dvbob"]),
              src=["bob"]),
            C("bo_a_skills", "Skills and playbooks", "reusable", "Reusable skills, playbooks and governed workflows with enforced standards.", src=["bob"]),
            C("bo_a_sc", "Concert Secure Coder", "public preview", "Finds and fixes code security risks as code is written, inside Bob and VS Code.", src=["secoder"], tag="new"),
        ],
        "svc": [
            C("bo_s_route", "Model routing", "accuracy, latency, cost", "Routes each task to a frontier, open or specialised model; lighter tasks go to lighter models, with pass-through pricing and usage visibility.", src=["bob"]),
            C("bo_s_gov", "Security and governance", "policy in the loop", "Prompt normalisation, sensitive data scanning, real-time policy enforcement and AI red-teaming in the workflow.", src=["bob"]),
            C("bo_s_audit", "Audit trail", "end to end", "Every action is traceable from start to finish.", src=["bob"]),
        ],
        "ops": [
            C("bo_o_saas", "Multitenant service", "bob.ibm.com", "Individual and enterprise plans run as an IBM-operated service.", src=["bob"]),
            C("bo_o_self", "Self-hosted deployment", "customer-managed, GA 30 Sep 2026", "The IDE, BobShell, agent harness, skills and modes run in the customer's environment; Premium Packages for Java modernisation, IBM i and IBM Z are optional.", src=["bobsh"], tag="new"),
        ],
        "data": [
            C("bo_d_repo", "Customer repositories", "stay in place", "Code remains in the customer's repositories under their controls; people review every change."),
            C("bo_d_model", "Customer-provided models", "self-hosted or private SaaS", "Self-hosted: the customer serves a supported model on its own infrastructure, air-gapped if needed. Hybrid: an approved private connection to a supported model service. Existing licences can be brought (BYOL).", src=["bobsh"], tag="new"),
        ],
        "plat": [
            C("bo_p_ibm", "IBM-operated platform", "SaaS", "Operated by IBM.", src=["bob"]),
            C("bo_p_cust", "Customer-managed environment", "self-hosted", "Runs on the customer's supported infrastructure; IBM's announcement does not name a container platform, so confirm the requirements with IBM.", src=["bobsh"]),
        ],
        "infra": [
            C("bo_i_saas", "IBM SaaS", "multitenant", "IBM-operated service.", src=["bob"]),
            C("bo_i_self", "On premises, private cloud or air-gapped", "self-hosted", "For residency, sovereignty and regulated work.", src=["bobsh", "bobshnr"]),
        ],
        "hw": [SAAS_HW("bo")],
    },
    "deploy": [
        D("bo_saas", "SaaS", "saas", "yes", "IBM runs the service; code stays in the customer's repositories.", own("cust", "shared", "ibm", "ibm", "cust", "ibm", "ibm", "ibm"), src=["bob"]),
        D("bo_self", "Self-hosted", "onprem", "yes", "GA 30 September 2026: customer runs Bob and serves its own supported model, air-gapped if required.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["bobsh"]),
    ],
    "traces": [], "facts": [("SaaS GA", "28 April 2026", "bob"), ("Self-hosted GA", "30 September 2026", "bobsh")], "notes": [], "src": SRC,
}

# ================================================================== IBM Concert
CONCERT = {
    "id": "concert", "name": "IBM Concert", "short": "IBM Concert", "family": "Build, operate and FinOps", "wb": ["op_concert"],
    "version": "Concert platform (Oct 2026)", "versionNote": "Concert platform announced at TechXchange, 27 October 2026: Optimize, Observe, Protect and Operate; SaaS or on premises",
    "summary": "Agentic IT operations platform: one view of applications, infrastructure, network and security signals, with optimisation, observability, exploit validation and incident automation.",
    "layers": {
        "ux": [
            C("co_u_sre", "SRE and operations teams", "incidents, posture", "Prioritised incidents, application risk and resilience in one place.", src=["concertp"]),
            C("co_u_ai", "AI assistants", "MCP", "Assistants connect to Concert through Model Context Protocol.", src=["concertp"]),
        ],
        "app": [
            C("co_a_opt", "Concert Optimize", "powered by Turbonomic", "Matches infrastructure to workload demand across cloud, Kubernetes and on premises with policy-based automation.", src=["concertp"]),
            C("co_a_obs", "Concert Observe", "powered by Instana", "Observability for applications, infrastructure and user experience, extended with network observability from SevOne.", src=["concertp", "concert"]),
            C("co_a_pro", "Concert Protect", "exploitability", "Validates real attack paths to prove exploitability and automates remediation.", src=["concertp"]),
            C("co_a_op", "Concert Operate", "formerly Cloud Pak for AIOps", "Correlates alerts into prioritised incidents with AI-assisted diagnosis and automated remediation.", src=["concertp"]),
            C("co_a_sc", "Concert Secure Coder", "in the IDE", "Shows code risk to developers inside IBM Bob and VS Code.", src=["secoder"]),
        ],
        "svc": [
            C("co_s_ingest", "Signal ingestion", "apps, infra, network, security", "Signals from IBM and third-party monitoring tools, cloud, Kubernetes, on premises and Terraform workflows.", src=["concertp"]),
            C("co_s_mcp", "MCP connectivity", "Optimize MCP planned Q4 2026", "Agents query and act through MCP; Optimize MCP connectivity is planned for Q4 2026.", src=["concertp"], tag="new"),
        ],
        "ops": [C("co_o_mods", "Module services", "per capability", "Each capability runs as its own set of services on the shared platform.")],
        "data": [C("co_d_store", "Inventory and signal stores", "applications, risks, incidents", "Application inventory, SBOMs, certificates, metrics and incident history.")],
        "plat": [C("co_p_ocp", "OpenShift or IBM SaaS", "on premises or SaaS", "On premises on the customer's platform, or IBM-operated SaaS (also on AWS Marketplace).", src=["concertp", "concertaws"])],
        "infra": [
            C("co_i_saas", "IBM SaaS", "IBM Cloud, AWS Marketplace", "Managed by IBM.", src=["concertaws"]),
            C("co_i_onp", "On premises", "customer managed", "Customer data centre or cloud account.", src=["concertp"]),
        ],
        "hw": [C("co_h_x86", "x86-64 servers", "on premises", "General-purpose workers when self-managed.")],
    },
    "deploy": [
        D("co_saas", "SaaS", "saas", "yes", "IBM runs the platform.", own("cust", "shared", "ibm", "ibm", "ibm", "ibm", "cloud", "cloud"), src=["concertp", "concertaws"]),
        D("co_onp", "On premises", "onprem", "yes", "Customer-managed deployment.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["concertp"]),
    ],
    "traces": [{"id": "co_t_inc", "n": "An alert becomes a fixed incident",
                "steps": [("co_s_ingest", "Instana and network monitors raise related alerts."),
                          ("co_a_op", "Operate correlates them into one prioritised incident with a probable cause."),
                          ("co_a_pro", "Protect checks whether a linked vulnerability is really exploitable."),
                          ("co_a_opt", "Optimize resizes the starved workload under policy.")]}],
    "facts": [("Platform announced", "27 Oct 2026", "concertp")], "notes": [], "src": SRC,
}

# ================================================================== Ansible Automation Platform
AAP = {
    "id": "ansible", "name": "Red Hat Ansible Automation Platform", "short": "Ansible Automation Platform", "family": "Build, operate and FinOps", "wb": ["au_it"],
    "version": "2.7", "versionNote": "Ansible Automation Platform 2.7 (GA June 2026; async release 2.7-12.5, 3 December 2026): controller 4.8, hub 4.12, Event-Driven Ansible 1.3",
    "summary": "Automation for configuration, remediation and operations at scale: playbooks run as jobs from a controller, triggered by people, schedules or events, in container execution environments.",
    "layers": {
        "ux": [
            C("an_u_ui", "Automation users", "unified UI and API", "One UI and API through the platform gateway.", src=["aap"]),
            C("an_u_ls", "Automation intelligent assistant", "formerly Lightspeed assistant", "Chat about the platform; bring-your-own-knowledge is in technology preview in 2.7.", src=["aap27"]),
            C("an_u_mcp", "AI tools through MCP", "technology preview", "The 2.7 MCP server lets external AI tools query jobs, gather facts and launch workflows; on operator and container installs.", src=["aap27"], tag="new"),
            C("an_u_portal", "Automation portal", "self-service", "Visual execution environment builder and content catalog from Git and private automation hub; on RHEL installs too in 2.7.", src=["aap27"], tag="new"),
            C("an_u_dev", "Content developers", "content navigator", "Build and test playbooks locally with automation content navigator.", src=["aap"]),
        ],
        "app": [
            C("an_a_ctl", "Automation controller", "4.8", "Runs playbooks against inventories as jobs, with schedules, credentials and RBAC.", src=["aap", "aap27rn"], v="4.8.11"),
            C("an_a_eda", "Event-Driven Ansible", "1.3, rulebooks", "Triggers automation from events such as Instana alerts; 2.7 adds AIOps solution guides for Instana, ServiceNow and Splunk.", src=["aap27", "aap27rn"], v="1.3.12"),
            C("an_a_hub", "Private automation hub", "4.12", "Certified collections and execution environment images.", src=["aap", "aap27rn"], v="4.12.9"),
            C("an_a_vault", "OIDC identity for HashiCorp Vault", "technology preview", "Issues short-lived tokens to jobs so they fetch secrets from Vault.", src=["aap27"], tag="new"),
        ],
        "svc": [C("an_s_gw", "Platform gateway", "central API", "Single entry point, authentication and API access to every service.", src=["aap"])],
        "ops": [
            C("an_o_ee", "Execution environments", "containers", "Container runtimes for automation, built with Ansible Builder.", src=["aap"]),
            C("an_o_mesh", "Automation mesh", "Receptor 1.6", "Hop and execution nodes scale execution across sites and network zones.", src=["aap", "aap27rn"]),
        ],
        "data": [
            C("an_d_pg", "PostgreSQL 15 to 17", "platform database", "Jobs, inventories and configuration.", src=["aap"]),
            C("an_d_redis", "Redis", "cache and queue", "Caching and queueing.", src=["aap"]),
        ],
        "plat": [
            C("an_p_ocp", "OpenShift (operator)", "containerised", "Ansible Automation Platform Operator on OpenShift.", src=["aap"]),
            C("an_p_rhel", "RHEL (containerised installer)", "VMs", "Containerised install on Red Hat Enterprise Linux; 2.7 documents only the container and operator installers.", src=["aap27rn"]),
        ],
        "infra": [C("an_i_any", "Data centre or cloud", "customer managed", "Wherever the customer runs OpenShift or RHEL.")],
        "hw": [C("an_h_x86", "x86-64 and other RHEL hosts", "controllers and execution nodes", "Execution nodes sit close to managed hosts.")],
    },
    "deploy": [
        D("an_ocp", "On OpenShift (operator)", "cust-cloud", "yes", "Customer-managed on any OpenShift.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["aap27rn"]),
        D("an_rhel", "On RHEL (containerised)", "onprem", "yes", "Customer-managed on RHEL VMs.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["aap27rn"]),
    ],
    "traces": [{"id": "an_t_fix", "n": "An alert triggers an automated fix",
                "steps": [("an_a_eda", "A rulebook matches an alert event."),
                          ("an_a_ctl", "The controller launches the remediation job template."),
                          ("an_o_ee", "The playbook runs in an execution environment near the hosts.")]}],
    "facts": [("Version", "2.7", "aap27"), ("Latest async release", "2.7-12.5, 3 Dec 2026", "aap27rn")], "notes": ["PostgreSQL versions for 2.7 are in the 2.7 planning guide; 2.6 supported PostgreSQL 15 to 17."], "src": SRC,
}

# ================================================================== Terraform
TF = {
    "id": "terraform", "name": "HashiCorp Terraform", "short": "Terraform", "family": "Build, operate and FinOps", "wb": ["au_it"],
    "version": "HCP Terraform; Terraform Enterprise 2.1", "versionNote": "HCP Terraform (SaaS) and Terraform Enterprise 2.1.2 (25 November 2026, self-managed)",
    "summary": "Infrastructure as code: plans and applies changes to any cloud or platform through providers, with state, policy, workspaces and agents.",
    "layers": {
        "ux": [
            C("tf_u_eng", "Platform engineers", "CLI, VCS, API", "Write configuration and run plans from VCS, CLI or API."),
            C("tf_u_agent", "AI agents", "lifecycle", "Agents can work on infrastructure lifecycle tasks through Terraform.", src=["tfagent"]),
        ],
        "app": [
            C("tf_a_ws", "Workspaces and stacks", "units of state", "Each workspace or stack holds one state and its runs; 2.1 adds migration of workspaces into Stacks and restore of deleted ones.", src=["tfe21"]),
            C("tf_a_pol", "Policy as code", "Sentinel, OPA, Terraform policy", "Checks plans before apply; 2.1 adds HCL-based Terraform policy and tag-based policy set scoping.", src=["tfe21"]),
            C("tf_a_reg", "Private registry", "modules and providers", "Approved modules for self-service."),
        ],
        "svc": [C("tf_s_app", "Terraform Enterprise application", "stateless container", "Core application; several stateless nodes in active-active mode.", src=["tfearch"])],
        "ops": [C("tf_o_agents", "HCP Terraform agents", "isolated runs", "Run jobs in private networks and give teams dedicated capacity.", src=["tfearch"])],
        "data": [
            C("tf_d_pg", "PostgreSQL", "application data", "Workspace and user settings.", src=["tfearch"]),
            C("tf_d_obj", "Object storage", "state, plans, logs", "S3-compatible, Google Cloud Storage or Azure Blob; each object encrypted with its own key through an internal Vault transit engine.", src=["tfearch"]),
            C("tf_d_redis", "Redis", "cache and coordination", "External Redis is required for active-active.", src=["tfearch"]),
        ],
        "plat": [C("tf_p_k8s", "Kubernetes or Docker", "recommended: managed Kubernetes", "Managed Kubernetes is recommended for private cloud; Docker on VMs also supported.", src=["tfearch"])],
        "infra": [
            C("tf_i_hcp", "HCP Terraform", "SaaS", "Operated by HashiCorp, an IBM company."),
            C("tf_i_modes", "Operational modes", "disk, external, active-active", "Active-active across three availability zones is recommended for production; 2.1.2 adds blue/green upgrades in beta for active-active with two or more instances.", src=["tfearch", "tfe21"]),
        ],
        "hw": [C("tf_h_x86", "x86-64 nodes", "application and agents", "Default machine sizes are in the HashiCorp Validated Design modules.", src=["tfearch"])],
    },
    "deploy": [
        D("tf_hcp", "HCP Terraform", "saas", "yes", "Managed service; agents can run in the customer network.", own("cust", "shared", "ibm", "shared", "ibm", "ibm", "cloud", "cloud"), src=["tfearch"]),
        D("tf_tfe", "Terraform Enterprise", "onprem", "yes", "Self-managed on Kubernetes or Docker.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["tfearch", "tfe21"]),
    ],
    "traces": [], "facts": [("Terraform Enterprise", "2.1.2", "tfe21")], "notes": ["From 2.1, VCS ingress runs in agent jobs, so agents must reach the VCS servers."], "src": SRC,
}

# ================================================================== Instana
INSTANA = {
    "id": "instana", "name": "IBM Instana Observability", "short": "Instana", "family": "Build, operate and FinOps", "wb": ["au_it", "op_concert"],
    "version": "SaaS; self-hosted Standard Edition", "versionNote": "SaaS or self-hosted Standard Edition (single, three or five node); Classic Edition ends support 17 September 2027; powers Concert Observe",
    "summary": "Full-stack observability with automatic discovery, traces for every request, infrastructure metrics, logs, end-user and synthetic monitoring, and Smart Alerts.",
    "layers": {
        "ux": [
            C("in_u_ui", "Instana UI", "ui-client, gateway", "Browser UI behind the gateway, served by ui-backend REST APIs.", src=["insarch"]),
            C("in_u_agents", "Host agents and OpenTelemetry", "data sources", "One agent per host discovers and instruments technologies; OTLP data is accepted too.", src=["insarch", "dvotel"]),
            C("in_u_eum", "End users and synthetic PoPs", "beacons and tests", "Browser and mobile beacons; synthetic tests from Points of Presence.", src=["insarch"]),
        ],
        "app": [
            C("in_a_apm", "Application monitoring", "calls and services", "appdata-processor extracts calls from traces, maps services and groups applications.", src=["insarch"]),
            C("in_a_infra", "Infrastructure monitoring", "entities and metrics", "filler builds entities and metrics; processor builds topology and finds issues.", src=["insarch"]),
            C("in_a_logs", "Logs", "processor, reader, writer", "Unified log processing into ClickHouse.", src=["insarch"]),
            C("in_a_sli", "SLOs and Smart Alerts", "evaluator", "SLI and SLO calculation and alert lifecycles.", src=["insarch"]),
        ],
        "svc": [
            C("in_s_acc", "Acceptors", "agents, OTLP, EUM, serverless", "acceptor, otlp-acceptor, eum-acceptor and serverless-acceptor publish to Kafka.", src=["insarch"]),
            C("in_s_issue", "Issue tracker", "events, notifications", "Generates events and issues and sends notifications.", src=["insarch"]),
            C("in_s_auth", "butler and groundskeeper", "login, licensing, agent access", "Authentication, licensing and agent access management.", src=["insarch"]),
        ],
        "ops": [C("in_o_pods", "Backend services", "40+ components", "Each backend component runs as its own service; Standard Edition installs on Kubernetes.", src=["insarch", "inssh"])],
        "data": [
            C("in_d_kafka", "Kafka", "internal bus", "Topics for spans, calls, metrics, logs and events.", src=["insarch"]),
            C("in_d_ch", "ClickHouse", "calls, logs, SLIs", "Application data and logs.", src=["insarch"]),
            C("in_d_es", "Elasticsearch", "entities, tags", "Infrastructure entities and tags.", src=["insarch"]),
            C("in_d_cass", "Cassandra and BeeInstana", "metrics", "Infrastructure metrics.", src=["insarch"]),
            C("in_d_pg", "PostgreSQL", "usage", "Usage statistics and synthetic alert configuration.", src=["insarch"]),
        ],
        "plat": [C("in_p_k8s", "Kubernetes or OpenShift", "self-hosted", "Standard Edition with single, three or five node layouts.", src=["inssh"])],
        "infra": [C("in_i_saas", "Instana SaaS", "or self-hosted", "IBM-run regions, or customer-run backend.", src=["itops"])],
        "hw": [C("in_h_x86", "x86-64 nodes", "backend", "Sized by monitored hosts and data volume.", src=["inssh"])],
    },
    "deploy": [
        D("in_saas", "SaaS", "saas", "yes", "IBM runs the backend; agents run on customer hosts.", own("shared", "ibm", "ibm", "ibm", "ibm", "ibm", "cloud", "cloud"), src=["itops"]),
        D("in_sh", "Self-hosted Standard Edition", "onprem", "yes", "Customer runs the backend on Kubernetes.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["inssh"]),
    ],
    "traces": [{"id": "in_t_span", "n": "A slow request becomes an alert",
                "steps": [("in_u_agents", "The agent traces a slow call in a Java service."),
                          ("in_s_acc", "The acceptor publishes spans to Kafka."),
                          ("in_a_apm", "appdata-processor turns spans into calls and services."),
                          ("in_d_ch", "Calls are stored in ClickHouse."),
                          ("in_a_sli", "A Smart Alert fires when latency breaks the SLO.")]}],
    "facts": [("Classic Edition end of support", "17 Sep 2027", "insnext")], "notes": ["New self-hosted installs should use Standard Edition."], "src": SRC,
}

# ================================================================== Apptio, Cloudability, Kubecost
APPTIO = {
    "id": "apptio", "name": "Apptio (ApptioOne)", "short": "Apptio", "family": "Build, operate and FinOps", "wb": ["op_apptio"],
    "version": "SaaS", "versionNote": "SaaS, updated continuously",
    "summary": "Technology business management: the full cost of technology modelled by application, service and business unit, using the same numbers as finance.",
    "layers": {
        "ux": [C("ap_u_fin", "CIO, finance and IT leaders", "reports", "Cost and value reports, budgets and showback.")],
        "app": [
            C("ap_a_model", "ApptioOne cost model", "allocation", "Allocates GL cost to towers, applications and services."),
            C("ap_a_tbm", "TBM taxonomy", "common categories", "Standard cost categories for comparison."),
            C("ap_a_plan", "Planning", "budget and forecast", "Budgets and forecasts."),
            C("ap_a_show", "Showback and chargeback", "to business units", "Cost to the consuming units."),
        ],
        "svc": [C("ap_s_conn", "Data connectors", "GL, cloud, CMDB", "Loads ledgers, cloud and Kubernetes cost and inventories.")],
        "ops": [C("ap_o_saas", "Multitenant service", "IBM operated", "Operated by Apptio, an IBM company.", src=["apptio"])],
        "data": [C("ap_d_model", "Cost model data", "per tenant", "Ledger, allocation rules and volumes.")],
        "plat": [C("ap_p_saas", "IBM SaaS platform", "managed", "No customer platform.", src=["apptio"])],
        "infra": [C("ap_i_saas", "SaaS regions", "managed", "IBM-operated regions.", src=["apptio"])],
        "hw": [SAAS_HW("ap")],
    },
    "deploy": [D("ap_saas", "SaaS", "saas", "yes", "IBM runs the service.", own("cust", "shared", "ibm", "ibm", "ibm", "ibm", "ibm", "ibm"), src=["apptio"])],
    "traces": [], "facts": [], "notes": [], "src": SRC,
}

CLOUDABILITY = {
    "id": "cloudability", "name": "IBM Cloudability", "short": "Cloudability", "family": "Build, operate and FinOps", "wb": ["op_cloud"],
    "version": "SaaS", "versionNote": "SaaS; shares an agent with Kubecost 3.0",
    "summary": "Cloud FinOps: allocates, forecasts and optimises public cloud spend across providers and accounts.",
    "layers": {
        "ux": [C("cl_u_finops", "FinOps and engineering teams", "dashboards", "Spend, allocation and savings.")],
        "app": [
            C("cl_a_alloc", "Cost allocation", "tags, accounts, mappings", "Business mappings over billing data."),
            C("cl_a_fc", "Forecasting and budgets", "spend", "Forecasts and alerts."),
            C("cl_a_rs", "Rightsizing", "recommendations", "Resource-level savings."),
            C("cl_a_com", "Commitments", "reservations, savings plans", "Commitment planning."),
        ],
        "svc": [C("cl_s_conn", "Billing connectors", "AWS, Azure, Google Cloud, more", "Read-only ingestion of billing exports.")],
        "ops": [C("cl_o_agent", "Unified container agent", "with Kubecost 3.0", "One agent feeds both Cloudability and Kubecost.", src=["kube3"])],
        "data": [C("cl_d_bill", "Billing data", "per tenant", "Normalised cost and usage data.")],
        "plat": [C("cl_p_saas", "IBM SaaS platform", "managed", "No customer platform.", src=["cloud"])],
        "infra": [C("cl_i_saas", "SaaS regions", "managed", "IBM-operated.", src=["cloud"])],
        "hw": [SAAS_HW("cl")],
    },
    "deploy": [D("cl_saas", "SaaS", "saas", "yes", "IBM runs the service.", own("cust", "shared", "ibm", "ibm", "ibm", "ibm", "ibm", "ibm"), src=["cloud"])],
    "traces": [], "facts": [], "notes": [], "src": SRC,
}

KUBECOST = {
    "id": "kubecost", "name": "IBM Kubecost", "short": "Kubecost", "family": "Build, operate and FinOps", "wb": ["op_kube"],
    "version": "3.3", "versionNote": "Kubecost 3.3.1 (14 October 2026); 3.0 brought the unified agent with Cloudability, no Prometheus dependency and ClickHouse",
    "summary": "Kubernetes and OpenShift cost allocation by namespace, workload and team, with idle capacity and request rightsizing.",
    "layers": {
        "ux": [C("ku_u_teams", "Platform and app teams", "cost views", "Cost per workload and team, budgets and alerts.", src=["kube"])],
        "app": [
            C("ku_a_alloc", "Cost allocation", "namespace, label, workload", "Allocates cluster cost to owners."),
            C("ku_a_idle", "Idle and efficiency", "unused capacity", "Finds waste."),
            C("ku_a_rs", "Request sizing", "requests, limits, quotas", "Container and resource quota rightsizing as Actions with an audit log (3.2); Turbonomic can use the data (preview).", src=["kube31", "kuberel", "dvturbo"]),
            C("ku_a_turn", "Namespace turndown", "rebuilt in 3.3", "Scales idle namespaces down on a schedule.", src=["kuberel"]),
        ],
        "svc": [
            C("ku_s_api", "REST API", "allocation queries", "Programmatic access to cost data."),
            C("ku_s_mcp", "Kubecost MCP server", "beta in 3.3", "Lets AI assistants query cost data; on by default for aggregator installs.", src=["kuberel"], tag="new"),
        ],
        "ops": [C("ku_o_agent", "Unified agent", "single-container pods", "One agent per cluster, shared with Cloudability; no Prometheus dependency in 3.0.", src=["kube3"], tag="new")],
        "data": [C("ku_d_ch", "ClickHouse", "replaces DuckDB", "Cost store from 3.0.", src=["kube3"], tag="new")],
        "plat": [C("ku_p_k8s", "Kubernetes or OpenShift", "every cluster", "Installed into each cluster.", src=["kube3"])],
        "infra": [C("ku_i_any", "Any cloud or on premises", "prices", "Uses cloud or custom on-premises prices.")],
        "hw": [C("ku_h_nodes", "Cluster nodes", "existing", "Runs on the clusters it measures.")],
    },
    "deploy": [D("ku_self", "Self-hosted in each cluster", "cust-cloud", "yes", "Customer installs the agent and backend.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["kube3"])],
    "traces": [], "facts": [("Kubecost", "3.3.1", "kuberel")], "notes": [], "src": SRC,
}

PRODUCTS = [BOB, CONCERT, AAP, TF, INSTANA, APPTIO, CLOUDABILITY, KUBECOST]
