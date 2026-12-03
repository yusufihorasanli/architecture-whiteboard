# Hybrid cloud platform: Red Hat, HashiCorp, Confluent, IBM Cloud

Last reviewed: 2026-12-03. **(verify)** marks lower-confidence items.

## Red Hat

Red Hat operates as a distinct unit; respect its independence and its own account team.

| Product | What it is |
| --- | --- |
| Red Hat Enterprise Linux (RHEL 9, RHEL 10 from 2025) | Enterprise Linux on x86, Arm, Power, Z; image mode (bootc) |
| Red Hat OpenShift (Container Platform, Platform Plus, Kubernetes Engine, Virtualization Engine) | Kubernetes platform on premises, edge and every major cloud; managed as ROSA (AWS), ARO (Azure), Red Hat OpenShift on IBM Cloud, OpenShift Dedicated |
| OpenShift Virtualization | KubeVirt-based VMs on OpenShift: the main VMware alternative play, with the Migration Toolkit for Virtualization |
| Red Hat AI: OpenShift AI, RHEL AI, AI Inference Server | Model training, tuning and serving (vLLM), model registry and catalog, llm-d for distributed inference **(verify GA)** |
| Ansible Automation Platform | Automation for infrastructure, network, security, Z; Event-Driven Ansible; Ansible Lightspeed |
| Advanced Cluster Management and Advanced Cluster Security | Fleet management and Kubernetes security |
| Red Hat Developer Hub, Trusted Software Supply Chain, Quay | Developer portal, supply-chain security, registry |
| Red Hat Device Edge, MicroShift | Edge |
| Red Hat Satellite, Insights | RHEL lifecycle and analytics |

Competitors: SUSE (Rancher, SLES), Canonical (Ubuntu), VMware Tanzu and VCF, Nutanix (NKP, AHV), cloud-native Kubernetes (EKS, AKS, GKE), Mirantis.

### VMware exit play (high demand since Broadcom's 2023 acquisition and licensing changes)

1. Assess: inventory VMs, dependencies and licence renewal dates; classify retain, re-platform, refactor, retire.
2. Target options: OpenShift Virtualization (VMs and containers on one platform), IBM Cloud VPC or Power Virtual Server, hyperscaler native, Nutanix AHV, or stay on VCF for a defined period.
3. Tools: Migration Toolkit for Virtualization, Ansible, Turbonomic for right-sizing, Apptio for cost.
4. Be honest: OpenShift Virtualization needs Kubernetes skills and changes operations; storage and networking design matter; some workloads (vendor-certified appliances) may need to stay.

## HashiCorp (IBM since February 2025)

| Product | Purpose |
| --- | --- |
| Terraform (Community, HCP Terraform, Terraform Enterprise) | Infrastructure as code and lifecycle management |
| Vault (Community, Enterprise, HCP Vault Dedicated), Vault Radar | Secrets, dynamic credentials, PKI, encryption; secret sprawl detection |
| Consul | Service networking and discovery |
| Nomad | Workload orchestration |
| Packer | Golden images |
| Boundary | Identity-based remote access |
| Waypoint **(verify status)** | Developer platform |

Note the 2023 licence change to the Business Source Licence and the OpenTofu and OpenBao forks; clients may ask. Positioning with Red Hat: "Terraform provisions, Ansible configures, Vault secures." IBM integrates Vault with IBM Software Hub connections and Terraform with IBM Cloud.

Competitors: Pulumi, OpenTofu, AWS CloudFormation and CDK, Azure Bicep, Spacelift, env0; for secrets: CyberArk (Conjur), AWS Secrets Manager, Azure Key Vault, Akeyless.

## IBM Confluent (since 17 March 2026)

Confluent Platform (self-managed) and Confluent Cloud (managed on AWS, Azure, GCP): Kafka, Kafka Connect, Schema Registry, Flink, Tableflow (topics to Iceberg and Delta), stream governance, Real-Time Context Engine for agents, WarpStream (BYOC) **(verify)**. Day-one IBM integrations: watsonx.data, IBM MQ, webMethods / IBM Integration, IBM Z (Data Gate for Confluent).

Residency note: Confluent Cloud services such as Tableflow and the Real-Time Context Engine run in Confluent Cloud; sovereign designs keep Kafka self-managed.

Competitors: Amazon MSK and Kinesis, Azure Event Hubs, Google Managed Kafka and Pub/Sub, Redpanda, Aiven, StreamNative (Pulsar), Cloudera, Databricks and Snowflake streaming ingestion.

## IBM Cloud

| Area | Offerings |
| --- | --- |
| Compute | VPC virtual servers, bare metal, Power Virtual Server, IBM Z and LinuxONE (Hyper Protect Virtual Servers), GPUs |
| Containers | Red Hat OpenShift on IBM Cloud, IBM Kubernetes Service, Code Engine (serverless) |
| VMware | IBM Cloud for VMware Solutions **(verify offering after Broadcom changes)** |
| Storage | Cloud Object Storage, block and file, backup |
| Security | Hyper Protect Crypto Services (keep your own key, FIPS 140-2 Level 4 HSM **(verify level)**), Security and Compliance Center, Secrets Manager |
| Distributed | IBM Cloud Satellite (IBM Cloud services on premises, at the edge or in other clouds) |
| Regulated | IBM Cloud Framework for Financial Services; sovereign and regulated-industry positioning |
| AI | watsonx SaaS, GPU infrastructure |

Positioning: IBM Cloud is a specialised cloud for regulated industries, Power and Z workloads, VMware continuity and watsonx, not a breadth competitor to AWS, Azure and Google. IBM software and Red Hat run on all hyperscalers and are sold through their marketplaces; lead with "your choice of cloud."

## Sovereign and regulated patterns

- Self-managed software on OpenShift through IBM Software Hub, including disconnected (air-gapped) installs with mirror registries.
- Keep-your-own-key encryption and HSMs; confidential computing on Z and LinuxONE.
- Remote engines (data integration) and Confluent Platform self-managed to keep data in country.
- IBM Sovereign Core **(verify — announced 2025/2026 as a sovereign cloud software stack)**.
- Map each component and each data class to a residency rule; do not assume a whole product is in or out.
