"""Integration, platform, storage and systems products: IBM Confluent, webMethods Hybrid
Integration, Red Hat OpenShift, IBM Fusion, IBM Storage Scale, IBM Z and LinuxONE, IBM Power."""
from prod_common import C, D, own

SRC = {
    "cfacq": ("IBM completes acquisition of Confluent, IBM Newsroom, 17 March 2026", "https://newsroom.ibm.com/2026-03-17-ibm-completes-acquisition-of-confluent,-making-real-time-data-the-engine-of-enterprise-ai-and-agents"),
    "cp83": ("Introducing Confluent Platform 8.3, Confluent blog, 29 July 2026", "https://www.confluent.io/ja-jp/blog/introducing-confluent-platform-8-3/"),
    "cp84": ("Release notes for Confluent Platform 8.4, Confluent documentation", "https://docs.confluent.io/platform/8.4/release-notes/index.html"),
    "kafka44": ("Apache Kafka 4.4.0 release announcement, Apache Kafka, 22 October 2026", "https://kafka.apache.org/blog/2026/10/22/apache-kafka-4.4.0-release-announcement/"),
    "fus214": ("What's new in IBM Fusion 2.14, IBM Community, September 2026", "https://community.ibm.com/community/user/blogs/michael-kieran/2026/09/02/ibm-fusion-214"),
    "sovfus": ("IBM Sovereign Core on IBM Fusion simplifies sovereign AI deployment, IBM, 22 October 2026", "https://www.ibm.com/new/announcements/ibm-sovereign-core-on-ibm-fusion-simplifies-sovereign-ai-deployment"),
    "scalecn": ("IBM Storage Scale container native releases, GitHub (IBM)", "https://github.com/IBM/ibm-spectrum-scale-container-native/releases"),
    "p1112": ("IBM launches new Power systems and software, IBM Newsroom, 15 July 2026", "https://newsroom.ibm.com/2026-07-15-ibm-launches-new-power-systems-and-software-built-for-enterprises-to-address-risk,-productivity,-and-flexibility"),
    "s1112": ("IBM Power S1112", "https://www.ibm.com/products/power-s1112"),
    "cp82": ("Release notes for Confluent Platform 8.2, Confluent documentation", "https://docs.confluent.io/platform/8.2/release-notes/index.html"),
    "cpint": ("Supported versions and interoperability for Confluent Platform 8.1, Confluent documentation", "https://docs.confluent.io/platform/8.1/installation/versions-interoperability.html"),
    "cftf": ("Tableflow in Confluent Cloud, Confluent documentation", "https://docs.confluent.io/cloud/current/topics/tableflow/overview.html"),
    "dvrtce": ("Real-Time Context Engine, Confluent", "https://www.confluent.io/product/real-time-context-engine/"),
    "dvtable": ("AI-ready data with open standards: Confluent Tableflow and IBM watsonx.data, IBM Community", "https://community.ibm.com/community/user/blogs/william-accetta/2026/03/17/aiready-data-with-open-standards-using-confluent"),
    "wmcp": ("webMethods Hybrid Integration control plane, IBM", "https://www.ibm.com/products/webmethods-hybrid-integration/webmethods-hybrid-control-plane"),
    "intelhub": ("IBM Integration Intelligence Hub gives AI the context to act, not just access, IBM, 26 October 2026", "https://www.ibm.com/new/announcements/ibm-integration-intelligence-hub-gives-ai-the-context-to-act-not-just-access"),
    "wmhi": ("IBM webMethods Hybrid Integration: integration for the agentic AI era, IBM", "https://www.ibm.com/new/announcements/introducing-webmethods-hybrid-integration"),
    "ocp422": ("What's new for developers in Red Hat OpenShift 4.22, Red Hat Developer, 14 July 2026", "https://developers.redhat.com/articles/2026/07/14/whats-new-developers-red-hat-openshift-4-22"),
    "ocp50": ("Red Hat OpenShift 5 transforms hybrid cloud operations with real-time intelligence and zero trust security, Red Hat, 9 November 2026", "https://redhat.com/en/about/press-releases/red-hat-openshift-5-transforms-hybrid-cloud-operations-real-time-intelligence-and-zero-trust-security"),
    "ocp50rn": ("OpenShift Container Platform 5.0 release notes, Red Hat", "https://docs.redhat.com/en/documentation/openshift_container_platform/5.0/html/release_notes/ocp-5-0-release-notes"),
    "ocp422rn": ("OpenShift Container Platform 4.22 release notes, Red Hat", "https://docs.redhat.com/en/documentation/openshift_container_platform/4.22/html/release_notes/ocp-4-22-release-notes"),
    "fusmx": ("Support matrix for IBM Fusion SDS versions, IBM Support", "https://www.ibm.com/support/pages/support-matrix-ibm-fusion-sds-versions"),
    "fusion": ("IBM Fusion", "https://www.ibm.com/products/storage-fusion"),
    "dvcas": ("IBM Fusion Content Aware Storage, IBM Community", "https://community.ibm.com/community/user/blogs/shu-mookerjee/2025/04/09/ibm-fusion-content-aware-storage"),
    "scale": ("IBM Storage Scale", "https://www.ibm.com/products/storage-scale"),
    "scale601": ("IBM Storage Scale 6.0.1 accelerates AI outcomes, IBM Community, 10 June 2026", "https://community.ibm.com/community/user/blogs/ulf-troppens/2026/06/10/ibm-storage-scale-601-accelerates-ai-outcomes"),
    "dvcas6": ("IBM Storage Scale System 6000 with content-aware storage hardware, IBM Community", "https://community.ibm.com/community/user/blogs/christopher-maestas/2026/05/30/cas-for-scale-system-6000"),
    "z17": ("IBM z17 announcement, IBM Newsroom, 8 April 2025", "https://newsroom.ibm.com/z17"),
    "z17sf": ("IBM z17 and LinuxONE single frame and rack mount, IBM Newsroom, 7 July 2026", "https://newsroom.ibm.com/z17-linuxone-single-frame-and-rack-mount"),
    "spyre": ("IBM introduces the Spyre Accelerator for commercial availability, IBM Newsroom, 7 October 2025", "https://newsroom.ibm.com/2025-10-07-ibm-introduces-the-spyre-accelerator-for-commercial-availability"),
    "p11": ("IBM Power11 raises the bar for enterprise IT, IBM Newsroom, 8 July 2025", "https://newsroom.ibm.com/2025-07-08-ibm-power11-raises-the-bar-for-enterprise-it"),
}

# ================================================================== IBM Confluent
CONFLUENT = {
    "id": "confluent", "name": "IBM Confluent", "short": "Confluent", "family": "Integration and events",
    "version": "Confluent Platform 8.4; Confluent Cloud", "versionNote": "Confluent Platform 8.4 (Apache Kafka 4.4), latest patch 8.4.1; Flink is versioned separately; IBM completed the acquisition on 17 March 2026",
    "summary": "Data streaming platform built on Apache Kafka and Apache Flink: operational events shared across many systems, processed in flight and written to open tables, as a cloud service or self-managed.",
    "layers": {
        "ux": [
            C("cf_u_apps", "Producer and consumer applications", "Java, Go, Python, .NET clients", "Operational systems publish and subscribe to events: flight, gate, vessel, passenger, cargo.", src=["cp82"]),
            C("cf_u_ops", "Platform operators", "Control Center, USM", "Control Center (released separately; 2.7 adds multi-tenancy) and Unified Stream Manager show clusters, clients and Kafka Streams apps.", src=["cp82", "cp83", "cp84"]),
            C("cf_u_ai", "AI agents", "MCP, context", "Agents read live state through the Real-Time Context Engine and inspect Flink through its MCP server.", src=["dvrtce", "cp83"]),
        ],
        "app": [
            C("cf_a_kafka", "Apache Kafka brokers", "Kafka 4.4, KRaft only", "Durable, partitioned, replicated topics. Metadata is held by KRaft controllers; ZooKeeper is gone in the 8.x line.",
              C("cf_a_kraft", "KRaft controllers", "metadata quorum", "Controller quorum can be scaled up without restarting brokers (CFK 3.3); Kafka 4.4 can unregister controllers from cluster metadata.", src=["cp83", "kafka44"]),
              C("cf_a_queues", "Queues for Kafka", "share groups, GA in 8.2", "Native queue semantics with share consumers; Kafka 4.4 adds dead-letter queues for share groups.", src=["cp82", "cp84", "kafka44"]),
              C("cf_a_tier", "Tiered storage", "object storage", "Older log segments moved to object storage."),
              src=["cp84", "cp83"], v="Kafka 4.4"),
            C("cf_a_flink", "Apache Flink", "CP Flink 2.4, CMF", "Stream processing with Flink SQL (GA in 8.2) and Java UDFs, managed by Confluent Manager for Apache Flink with its own UI and RBAC.",
              C("cf_a_cmf", "Confluent Manager for Apache Flink", "CMF", "Lifecycle, savepoints, artifacts and MCP server for Flink.", src=["cp83"], tag="new"),
              src=["cp83", "cp82"], v="Flink 2.4"),
            C("cf_a_connect", "Kafka Connect", "connectors", "Source and sink connectors for databases (CDC), files, SaaS and messaging.", src=["cp82"]),
            C("cf_a_streams", "Kafka Streams", "in-app processing", "Library for stateful processing inside applications.", src=["cp82"]),
        ],
        "svc": [
            C("cf_s_sr", "Schema Registry", "Avro, Protobuf, JSON", "Contracts for every topic; from 8.3 schema IDs can travel in Kafka headers; 8.4 adds logical types, inline data quality rules and explicit topic-subject links.", src=["cp83", "cp84"]),
            C("cf_s_sec", "Security and governance", "RBAC, MDS, audit", "Metadata Service (MDS) for RBAC, now embedded for Flink; audit logs; gateway-level governance in early access.", src=["cp83"]),
            C("cf_s_link", "Cluster Linking", "replication", "Topic mirroring across clusters, regions and clouds for DR and hybrid."),
            C("cf_s_tf", "Tableflow", "topics as Iceberg tables", "Writes topics as Apache Iceberg or Delta tables for lakehouses such as watsonx.data. Confluent Cloud only: not available for Confluent Platform, where a Kafka Connect Iceberg sink connector is the self-managed route.", src=["dvtable", "cftf"]),
            C("cf_s_rtce", "Real-Time Context Engine", "live state for agents", "Serves fresh context from streams to AI agents over MCP. A managed Confluent Cloud service; self-managed, a Flink job keeps the latest state behind an MCP server.", src=["dvrtce"]),
        ],
        "ops": [
            C("cf_o_cfk", "Confluent for Kubernetes", "CFK 3.3", "Operator that deploys brokers, controllers, Connect, Schema Registry and Flink on Kubernetes and OpenShift; adds ZooKeeper-to-KRaft migration paths.", src=["cp83"], v="3.3"),
            C("cf_o_ansible", "Ansible playbooks", "VMs and bare metal", "Self-managed install on Linux hosts.", src=["cp83"]),
            C("cf_o_usm", "USM agent", "1.2", "Connects self-managed clusters to Confluent Cloud for unified monitoring.", src=["cp83"], v="1.2"),
        ],
        "data": [
            C("cf_d_logs", "Partition logs", "local disks", "Each broker stores partitions on local block storage; replication factor 3 is usual."),
            C("cf_d_obj", "Object storage", "tiered storage, Tableflow", "S3-compatible buckets for tiered segments and Iceberg tables.", src=["dvtable"]),
        ],
        "plat": [
            C("cf_p_k8s", "Kubernetes or OpenShift", "CFK", "Containerised deployment; Flink is OpenShift-certified from 8.2.", src=["cp82"]),
            C("cf_p_linux", "Linux hosts", "RHEL and others", "Packages on supported Linux distributions.", src=["cpint"]),
        ],
        "infra": [
            C("cf_i_cc", "Confluent Cloud", "AWS, Azure, Google Cloud", "Fully managed Kafka, Flink, connectors, Schema Registry and Tableflow."),
            C("cf_i_wsb", "WarpStream", "bring your own cloud", "Kafka-compatible streaming with data in the customer's object storage.", src=["cp83"]),
            C("cf_i_cp", "Self-managed", "data centre or cloud IaaS", "Confluent Platform on VMs, bare metal or Kubernetes.", src=["cpint"]),
        ],
        "hw": [C("cf_h_x86", "x86-64 and Arm servers", "brokers", "Brokers favour fast local NVMe and high network bandwidth.")],
    },
    "deploy": [
        D("cf_cc", "Confluent Cloud", "saas", "yes", "Fully managed on AWS, Azure and Google Cloud.", own("cust", "shared", "ibm", "ibm", "ibm", "ibm", "cloud", "cloud"), src=["cfacq"]),
        D("cf_ws", "WarpStream (BYOC)", "managed", "yes", "Agents run in the customer's cloud account; the control plane is managed.", own("cust", "cust", "ibm", "shared", "cust", "cust", "cloud", "cloud"), src=["cp83"]),
        D("cf_k8s", "Confluent Platform on OpenShift (CFK)", "cust-cloud", "yes", "Customer-managed on any OpenShift, on premises or in a cloud.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["cp83", "cp82"]),
        D("cf_vm", "Confluent Platform on VMs or bare metal", "onprem", "yes", "Customer-managed with Ansible playbooks.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["cp83"]),
    ],
    "traces": [
        {"id": "cf_t_flight", "n": "A flight delay event reaches every system that needs it",
         "steps": [("cf_u_apps", "The operations control system publishes a delay event."),
                   ("cf_s_sr", "The event is validated against its schema."),
                   ("cf_a_kafka", "Brokers store it durably on the flight events topic."),
                   ("cf_a_flink", "Flink joins it with connections and crew data in flight."),
                   ("cf_s_tf", "Tableflow lands it as an Iceberg table for analytics."),
                   ("cf_s_rtce", "Agents read the live state for rebooking decisions.")]},
    ],
    "facts": [("Confluent Platform", "8.4.1", "cp84"), ("Apache Kafka", "4.4", "cp84"), ("CP Flink (from 8.3)", "2.4", "cp83"), ("CFK", "3.3", "cp83")],
    "notes": ["Confluent carries operational events shared across many systems. Equipment data for Maximo goes straight into Maximo Monitor through its own connectors."],
    "src": SRC,
}

# ================================================================== webMethods Hybrid Integration
WM = {
    "id": "webmethods", "name": "IBM webMethods Hybrid Integration", "short": "webMethods Hybrid Integration", "family": "Integration and events",
    "version": "SaaS control plane", "versionNote": "SaaS control plane with hybrid runtimes; runtimes keep their own versions. The brand is now IBM Integration, which also covers Cloud Pak for Integration",
    "summary": "One control plane for integration runtimes wherever they run: APIs, application integration, B2B, messaging and file transfer.",
    "layers": {
        "ux": [
            C("wm_u_dev", "Integration developers", "low code and pro code", "Build flows, APIs and B2B maps.", src=["wmhi"]),
            C("wm_u_ops", "Integration operations", "one console", "Runtime health, transaction tracing, alerts and usage in one place.", src=["wmcp"]),
            C("wm_u_part", "Partners and API consumers", "portals, EDI", "Partners call APIs and exchange EDI documents.", src=["wmhi"]),
            C("wm_u_ai", "AI coding assistants", "Intelligence Hub, SaaS first", "Integration Intelligence Hub gives assistants context on existing integration assets, skills and governed tools, with DataPower Interact Gateway enforcing policy.", src=["intelhub"], tag="new"),
        ],
        "app": [
            C("wm_a_api", "API management", "API Connect, webMethods API Gateway", "Publish, secure and meter APIs.", src=["wmcp"]),
            C("wm_a_app", "Application integration", "App Connect, webMethods Integration", "Flows between applications, SaaS and data.", src=["wmcp"]),
            C("wm_a_mq", "Messaging", "IBM MQ", "Assured once-only delivery.", src=["wmcp"]),
            C("wm_a_b2b", "B2B and file transfer", "EDI, MFT", "Partner onboarding, EDI and managed file transfer.", src=["wmhi"]),
        ],
        "svc": [
            C("wm_s_cp", "Hybrid control plane", "IBM Integration SaaS", "Runtime registry, RBAC, MFA, audit, policies, end-to-end monitoring, environments and metering in resource units.",
              C("wm_s_reg", "Runtime management", "registry, health", "View, filter and manage every runtime.", src=["wmcp"]),
              C("wm_s_gov", "Central governance", "policies", "Security and compliance policies applied wherever a runtime runs.", src=["wmcp"]),
              C("wm_s_meter", "Usage and entitlement", "resource units", "Near real-time metering for chargeback.", src=["wmcp"]),
              src=["wmcp"]),
        ],
        "ops": [C("wm_o_rt", "Hybrid runtimes", "containers, VMs, appliances", "Runtimes run as containers on OpenShift or Kubernetes, on VMs or as appliances, and register with the control plane.", src=["wmcp"])],
        "data": [C("wm_d_q", "Queues and stores", "MQ queue managers, gateway analytics", "Each runtime keeps its own persistence.")],
        "plat": [C("wm_p_ocp", "OpenShift, Kubernetes or VMs", "runtime hosts", "Where hybrid runtimes are deployed.", src=["wmcp"])],
        "infra": [
            C("wm_i_saas", "IBM-managed SaaS", "control plane", "Operated by IBM.", src=["wmcp"]),
            C("wm_i_any", "Any location", "on premises, cloud, edge", "Runtimes run where the data and systems are.", src=["wmcp"]),
        ],
        "hw": [C("wm_h_any", "x86, Power, Z", "runtime dependent", "IBM MQ also runs on z/OS; check each runtime's platform list.")],
    },
    "deploy": [
        D("wm_saas", "SaaS control plane with SaaS runtimes", "saas", "yes", "IBM runs the control plane and runtimes.", own("cust", "shared", "ibm", "ibm", "ibm", "ibm", "cloud", "cloud"), src=["wmcp"]),
        D("wm_hyb", "SaaS control plane with self-managed runtimes", "managed", "yes", "Runtimes run on premises or in any cloud and register with the IBM control plane.", own("cust", "cust", "ibm", "cust", "cust", "cust", "cust", "cust"), src=["wmcp"]),
        D("wm_sm", "Self-managed software", "onprem", "yes", "Products installed and operated by the customer.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["wmcp"]),
    ],
    "traces": [], "facts": [], "notes": ["Confluent carries events; webMethods and API Connect carry requests, APIs, B2B and assured messages."], "src": SRC,
}

# ================================================================== Red Hat OpenShift
OCP = {
    "id": "openshift", "name": "Red Hat OpenShift", "short": "OpenShift", "family": "Platform",
    "version": "5.0", "versionNote": "OpenShift 5.0 (generally available 9 November 2026; latest update 5.0.3); 4.22 (Kubernetes 1.35, CRI-O 1.35) remains the extended update support release",
    "summary": "Enterprise Kubernetes platform that every IBM software product on this page runs on: same platform on premises, on every major cloud and on x86, Arm, Power and Z.",
    "layers": {
        "ux": [
            C("oc_u_con", "Web console", "admin and developer", "Dynamic plug-ins move to React 18 and PatternFly 6 in 4.22.", src=["ocp422"]),
            C("oc_u_ls", "OpenShift Lightspeed", "agent, new in 5", "In OpenShift 5, Lightspeed moves from a conversational assistant to an agent that troubleshoots on its own and assesses update risk; OpenShift 5 also supports MCP servers.", src=["ocp50"], tag="new"),
            C("oc_u_cli", "oc CLI and APIs", "automation", "Kubernetes and OpenShift APIs for GitOps and pipelines."),
        ],
        "app": [
            C("oc_a_virt", "OpenShift Virtualization", "VMs beside containers", "KubeVirt-based VMs; cross-cluster live migration is GA in 4.22, plus NVIDIA MIG vGPUs.", src=["ocp422"]),
            C("oc_a_mesh", "Service Mesh 3.4", "Istio 1.30", "mTLS, traffic policy and FIPS 140-3.", src=["ocp422"]),
            C("oc_a_pipe", "Pipelines and GitOps", "Tekton, Argo CD", "CI and declarative delivery."),
            C("oc_a_ai", "OpenShift AI", "model serving", "Serving, pipelines and notebooks for AI workloads."),
        ],
        "svc": [
            C("oc_s_ing", "Ingress", "routes, Gateway API", "HAProxy routers and Gateway API."),
            C("oc_s_olm", "Operator Lifecycle Manager", "operators", "Installs and upgrades operators from catalogs."),
            C("oc_s_obs", "Monitoring and logging", "Prometheus, Loki", "Cluster and user workload monitoring."),
        ],
        "ops": [
            C("oc_o_cp", "Control plane", "API server, etcd, controllers", "Three control-plane nodes, or hosted control planes. OpenShift 5 adds post-quantum cryptography for control plane communications and hardened multi-tenancy for sovereign deployments.", src=["ocp50"]),
            C("oc_o_job", "JobSet and DRA", "batch and AI", "JobSet GA; dynamic resource allocation for partitionable devices in tech preview.", src=["ocp422"]),
            C("oc_o_crio", "CRI-O 1.35", "container runtime", "Lazy image pulling speeds start-up of large AI images.", src=["ocp422"]),
        ],
        "data": [C("oc_d_csi", "CSI storage", "ODF, Fusion, cloud", "Persistent volumes for stateful workloads.")],
        "plat": [
            C("oc_p_rhcos", "Red Hat Enterprise Linux CoreOS", "immutable OS", "Node OS managed by the Machine Config Operator."),
            C("oc_p_net", "OVN-Kubernetes", "SDN", "Default network plug-in."),
        ],
        "infra": [
            C("oc_i_self", "Self-managed", "installer or agent-based", "Bare metal, vSphere, OpenStack, AWS, Azure, Google Cloud, IBM Cloud; Google Cloud bare metal added for Virtualization in 4.22.", src=["ocp422"]),
            C("oc_i_managed", "Managed", "ROSA, ARO, IBM Cloud, Dedicated", "Provider-run control plane."),
            C("oc_i_topo", "Topologies", "single node, compact, HA", "Single-node, three-node compact and full HA clusters."),
        ],
        "hw": [C("oc_h_arch", "x86-64, Arm64, Power, Z", "four architectures", "The same platform on every IBM and industry-standard architecture.")],
    },
    "deploy": [
        D("oc_rosa", "ROSA, ARO, Red Hat OpenShift on IBM Cloud", "managed", "yes", "Provider and Red Hat operate the cluster.", own("cust", "cust", "cust", "rh", "cust", "rh", "cloud", "cloud"), src=["ocp422rn"]),
        D("oc_self", "Self-managed on premises or IaaS", "onprem", "yes", "Customer installs and operates.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["ocp422rn"]),
        D("oc_z", "IBM Z and LinuxONE", "z", "yes", "OpenShift on s390x in LPARs or z/VM and KVM guests.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["ocp422rn"]),
        D("oc_p", "IBM Power", "power", "yes", "OpenShift on ppc64le in PowerVM LPARs.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["ocp422rn"]),
    ],
    "traces": [], "facts": [("OpenShift", "5.0", "ocp50"), ("Extended update support", "4.22 (Kubernetes 1.35)", "ocp422"), ("Service Mesh", "3.4 (Istio 1.30)", "ocp422")],
    "notes": [], "src": SRC,
}

# ================================================================== IBM Fusion
FUSION = {
    "id": "fusion", "name": "IBM Fusion", "short": "Fusion", "family": "Storage",
    "version": "2.14.1", "versionNote": "IBM Fusion 2.14.1 supports OpenShift 4.16 to 4.22; 2.14 adds FIPS 140-3 and NVIDIA AI Blueprints from the catalog",
    "summary": "Data services for OpenShift as software or as an appliance: block, file and object storage, a global data platform, backup and restore, data cataloguing and content-aware storage for AI.",
    "layers": {
        "ux": [C("fu_u_con", "Fusion console", "in OpenShift", "Storage, backup and catalog managed from OpenShift; Fusion Native Console on 4.22.", src=["fusmx"])],
        "app": [
            C("fu_a_fdf", "Fusion Data Foundation", "block, file, object", "Ceph-based storage for OpenShift.", src=["fusmx"]),
            C("fu_a_gdp", "Global Data Platform", "Storage Scale 6.0.1", "Container-native Storage Scale for shared high-performance file and remote file caching.", src=["fusmx"], v="6.0.1.x"),
            C("fu_a_br", "Backup and Restore", "applications and data", "Policy-based backup of namespaces, volumes and metadata.", src=["fusmx"]),
            C("fu_a_dc", "Data Cataloging", "metadata", "Indexes and finds unstructured data.", src=["fusmx"]),
            C("fu_a_cas", "Content-Aware Storage", "vectors on ingest", "Turns documents into vectors as they land, for RAG.", src=["dvcas", "fusmx"]),
            C("fu_a_bp", "NVIDIA AI Blueprints", "from the Fusion catalog", "AI-Q for intelligent agents and Metropolis video search and summarisation, deployed from the catalog in 2.14.", src=["fus214"], tag="new"),
            C("fu_a_sov", "IBM Sovereign Core", "validated on Fusion", "Validated architecture for sovereign AI on premises, and a multi-tenant pattern for service providers.", src=["sovfus"], tag="new"),
        ],
        "svc": [C("fu_s_csi", "CSI drivers and storage classes", "RWO, RWX, S3", "What applications such as Maximo consume.")],
        "ops": [
            C("fu_o_op", "Fusion operators", "isf-operator", "Installs and manages each Fusion service.", src=["fusmx"]),
            C("fu_o_fips", "FIPS 140-3", "cryptographic modules", "Supported from 2.14.", src=["fus214"], tag="new"),
        ],
        "data": [C("fu_d_disk", "Local and SAN disks", "NVMe, SSD", "Raw capacity pooled by Data Foundation or Global Data Platform.")],
        "plat": [C("fu_p_ocp", "Red Hat OpenShift 4.16 to 4.22", "required", "Fusion runs inside the OpenShift cluster.", src=["fusmx"])],
        "infra": [
            C("fu_i_sds", "Fusion software", "any OpenShift", "On customer OpenShift on premises or in a cloud.", src=["fusion"]),
            C("fu_i_hci", "Fusion HCI", "appliance", "Integrated racks of compute, storage and networking with OpenShift pre-installed.", src=["fusion"]),
        ],
        "hw": [C("fu_h_hci", "Fusion HCI servers", "x86 and GPU nodes", "Storage and GPU servers with top-of-rack switches.", src=["fusion"])],
    },
    "deploy": [
        D("fu_sds", "Fusion software on customer OpenShift", "onprem", "yes", "Customer-managed.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["fusion"]),
        D("fu_hci", "Fusion HCI appliance", "onprem", "yes", "IBM-engineered system, run by the customer with IBM support.", own("cust", "cust", "cust", "cust", "cust", "shared", "cust", "ibm"), src=["fusion"]),
        D("fu_cloud", "Fusion software on cloud OpenShift", "cust-cloud", "yes", "On ROSA, ARO or self-managed OpenShift in a cloud.", own("cust", "cust", "cust", "cust", "cust", "rh", "cloud", "cloud"), src=["fusion"]),
    ],
    "traces": [], "facts": [("Fusion", "2.14.1", "fusmx"), ("OpenShift", "4.16 to 4.22", "fusmx"), ("Global Data Platform", "6.0.1.1 on 4.22", "fusmx")],
    "notes": [], "src": SRC,
}

# ================================================================== IBM Storage Scale
SCALE = {
    "id": "scale", "name": "IBM Storage Scale", "short": "Storage Scale", "family": "Storage",
    "version": "6.0.1", "versionNote": "Storage Scale 6.0.1 (June 2026; container native 6.0.1.1 in August 2026): AI Data Platform with Content Aware Storage",
    "summary": "Parallel file and object storage for AI, analytics and HPC: one global namespace across sites and tiers, with POSIX, NFS, SMB and S3 access and GPU-direct data paths.",
    "layers": {
        "ux": [
            C("sc_u_ai", "AI and HPC workloads", "GPUs", "Training and inference read data with GPUDirect Storage and S3 over RDMA.", src=["scale601"]),
            C("sc_u_admin", "Storage administrators", "GUI and REST", "New tenant management GUI and an API-driven control plane.", src=["scale601"]),
        ],
        "app": [
            C("sc_a_fs", "Parallel file system", "GPFS", "Striped, shared POSIX file system across many nodes.", src=["scale"]),
            C("sc_a_cas", "Content Aware Storage", "vectorise on ingest", "Vectorises unstructured data as it is created or updated, for inference without copies.", src=["scale601", "dvcas6"]),
            C("sc_a_afm", "Active File Management", "caching across sites", "Caches remote NFS or object data; AFM watch folders for NFS targets in 6.0.1.", src=["scale601"]),
            C("sc_a_mt", "Multitenancy", "up to 3,000 tenants", "Each tenant with its own encryption keys.", src=["scale601"]),
        ],
        "svc": [
            C("sc_s_proto", "Protocol services", "NFS, SMB, S3", "SMB Multichannel, S3 versioning and IAM users in 6.0.1; cuObject reaches up to 90% of POSIX performance.", src=["scale601"]),
            C("sc_s_gds", "GPUDirect Storage", "NVIDIA", "Direct data path to GPU memory; certified for DGX BasePOD and SuperPOD.", src=["scale601"]),
        ],
        "ops": [
            C("sc_o_nodes", "Cluster roles", "NSD, quorum, protocol, client", "NSD servers serve disks; quorum and manager nodes coordinate; protocol nodes serve NFS, SMB and S3."),
            C("sc_o_cnsa", "Container Native Storage Access", "on OpenShift", "Runs as Fusion Global Data Platform with a CSI driver.", src=["fusmx"]),
        ],
        "data": [C("sc_d_pools", "Storage pools and tiers", "NVMe to tape", "Policy-driven placement across flash, disk, object and tape.")],
        "plat": [C("sc_p_os", "Linux, AIX, Windows clients", "and OpenShift", "Server and client nodes on Linux; clients on AIX and Windows.")],
        "infra": [
            C("sc_i_sys", "Storage Scale System", "appliance", "Storage Scale System 6000 NVMe appliances, with CAS hardware options.", src=["dvcas6"]),
            C("sc_i_sw", "Software-defined", "customer servers or cloud", "On customer servers or cloud instances.", src=["scale"]),
        ],
        "hw": [C("sc_h_6000", "Storage Scale System 6000", "NVMe, high bandwidth", "All-flash building block for AI and HPC.", src=["dvcas6"])],
    },
    "deploy": [
        D("sc_sys", "Storage Scale System appliance", "onprem", "yes", "IBM-engineered appliance run by the customer.", own("cust", "cust", "cust", "cust", "cust", "shared", "cust", "ibm"), src=["dvcas6"]),
        D("sc_sw", "Software on customer servers", "onprem", "yes", "Customer-managed.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["scale"]),
        D("sc_ocp", "On OpenShift through IBM Fusion", "cust-cloud", "yes", "Container-native Storage Scale as Fusion Global Data Platform.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "cust"), src=["fusmx"]),
    ],
    "traces": [], "facts": [("Storage Scale", "6.0.1", "scale601"), ("Container native", "6.0.1.1", "scalecn"), ("Tenants", "up to 3,000", "scale601")],
    "notes": [], "src": SRC,
}

# ================================================================== IBM Z and LinuxONE
ZSYS = {
    "id": "z", "name": "IBM z17 and LinuxONE 5", "short": "IBM Z and LinuxONE", "family": "Systems",
    "version": "z17, LinuxONE 5", "versionNote": "z17 GA 18 June 2025; single frame, rack mount, Rockhopper 5 and LinuxONE 5 Express GA 12 August 2026; Spyre GA 28 October 2025",
    "summary": "Mainframe systems for transaction processing with on-chip AI: z/OS, z/VM and Linux side by side, with OpenShift on s390x and the Spyre accelerator for generative AI on the system.",
    "layers": {
        "ux": [C("z_u_ops", "Operations and developers", "z/OSMF, Linux tools, OpenShift", "Same tools as any Linux or OpenShift estate for Linux workloads.")],
        "app": [
            C("z_a_tx", "Transaction systems", "CICS, IMS, Db2 for z/OS", "Core systems of record."),
            C("z_a_linux", "Linux and OpenShift workloads", "s390x", "Containers, databases and Maximo core and Manage on OpenShift.", src=["z17sf"]),
            C("z_a_ai", "AI in the transaction", "Telum II, Spyre", "Predictive and generative AI next to the data.", src=["z17", "spyre"]),
        ],
        "svc": [
            C("z_s_sec", "Security services", "Vault, threat detection", "IBM Vault on z17 for secrets; IBM Threat Detection for z/OS.", src=["z17"]),
            C("z_s_crypto", "Quantum-safe cryptography", "on chip and in cards", "Hardware crypto for data in flight and at rest."),
        ],
        "ops": [C("z_o_os", "Operating systems", "z/OS 3.2, z/VM, Linux, KVM", "z/OS 3.2 adds hardware-accelerated AI and operational AI insights.", src=["z17"])],
        "data": [C("z_d_db", "Data on the system", "Db2, IMS, VSAM, Linux databases", "Data stays on the platform that processes it.")],
        "plat": [C("z_p_prsm", "PR/SM and LPARs", "hardware partitioning", "Logical partitions isolate z/OS, z/VM and Linux.")],
        "infra": [C("z_i_dc", "Customer data centre", "frame or rack", "z17 single frame and rack mount; LinuxONE Rockhopper 5 and 5 Express (18U) fit standard racks.", src=["z17sf"])],
        "hw": [
            C("z_h_telum", "Telum II processor", "on-chip AI accelerator", "Second-generation on-chip AI accelerator and 40% more cache than Telum.", src=["z17"]),
            C("z_h_spyre", "Spyre Accelerator", "32 cores, 75 W PCIe", "5 nm system-on-chip, 25.6 billion transistors; up to 48 cards per system.", src=["spyre"]),
            C("z_h_rack", "Rack mount and single frame", "up to 82 cores, 18 TB", "Two processor drawers; LinuxONE 5 Express is 18U.", src=["z17sf"]),
        ],
    },
    "deploy": [
        D("z_own", "On premises", "onprem", "yes", "Customer data centre, IBM hardware maintenance.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "ibm"), src=["z17"]),
    ],
    "traces": [], "facts": [("z17 GA", "18 June 2025", "z17"), ("Spyre", "32 cores, up to 48 cards", "spyre"), ("Rack mount and LinuxONE 5 Express", "GA 12 Aug 2026", "z17sf")],
    "notes": [], "src": SRC,
}

# ================================================================== IBM Power11
POWER = {
    "id": "power", "name": "IBM Power11", "short": "IBM Power", "family": "Systems",
    "version": "Power11", "versionNote": "Power11 GA 25 July 2025; Spyre for Power from December 2025; S1112 one-socket server and Power Autonomous Operations announced 15 July 2026",
    "summary": "Servers for AIX, IBM i and Linux with OpenShift on ppc64le, built for availability, with Spyre for on-premises AI.",
    "layers": {
        "ux": [
            C("p_u_ops", "Operations", "HMC, PowerVC", "Partition and virtualisation management."),
            C("p_u_auto", "Power Autonomous Operations", "AI agent, GA 23 Sep 2026", "Monitors Power systems and fixes issues such as capacity constraints, with human approval where required.", src=["p1112"], tag="new"),
        ],
        "app": [
            C("p_a_core", "Core business systems", "AIX, IBM i", "ERP, banking, airline and logistics systems on AIX and IBM i."),
            C("p_a_linux", "Linux and OpenShift", "ppc64le", "Containers and Maximo core and Manage on OpenShift on Power.", src=["p11"]),
            C("p_a_ai", "AI services", "Spyre catalog", "One-click AI services on Power with Spyre.", src=["spyre"]),
        ],
        "svc": [C("p_s_qs", "Quantum-safe security", "firmware and data", "NIST-approved quantum-safe cryptography built in.", src=["p11"])],
        "ops": [C("p_o_vm", "PowerVM", "LPARs", "Hypervisor with logical partitions.")],
        "data": [C("p_d_db", "Databases", "Db2, Oracle, SAP HANA", "Common data platforms on Power.")],
        "plat": [C("p_p_os", "AIX, IBM i, Linux", "three OS families", "With Red Hat OpenShift on Linux partitions.")],
        "infra": [C("p_i_dc", "Data centre or IBM Power Virtual Server", "on premises or cloud", "On premises or as IBM Power Virtual Server.")],
        "hw": [
            C("p_h_models", "E1180, E1150, S1124, S1122", "Power11 family", "High-end, mid-range and scale-out servers with 99.9999% availability for a single E1180.", src=["p11"]),
            C("p_h_s1112", "Power S1112", "one socket, GA 24 Jul 2026", "Compact rack or deskside server for AIX, IBM i and Linux at branch and edge sites; up to 512 GB DDR5 and 12.8 TB NVMe; local AI inference.", src=["p1112", "s1112"], tag="new"),
            C("p_h_spyre", "Spyre Accelerator", "up to 16 cards", "PCIe AI accelerator for Power.", src=["spyre"]),
        ],
    },
    "deploy": [
        D("p_own", "On premises", "onprem", "yes", "Customer data centre.", own("cust", "cust", "cust", "cust", "cust", "cust", "cust", "ibm"), src=["p11"]),
        D("p_pvs", "IBM Power Virtual Server", "managed", "yes", "Power infrastructure as a service on IBM Cloud.", own("cust", "cust", "cust", "cust", "cust", "cust", "ibm", "ibm")),
    ],
    "traces": [], "facts": [("Power11 GA", "25 July 2025", "p11"), ("Availability", "99.9999% (E1180)", "p11"), ("Spyre on Power", "up to 16 cards", "spyre")],
    "notes": [], "src": SRC,
}

PRODUCTS = [CONFLUENT, WM, OCP, FUSION, SCALE, ZSYS, POWER]
