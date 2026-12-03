# Competitive landscape

Last reviewed: 2026-12-03. Market moves happen weekly: verify acquisitions, product names and pricing before using them with a client. **(verify)** marks lower-confidence items. Rules: compare fairly, never disparage, cite public sources, and say where the competitor is stronger.

## Contents
- How to build a competitive position
- Hyperscalers
- Data platforms and databases
- AI platforms and agents
- Data governance and integration
- Application integration, APIs and events
- Automation, observability, ITSM and FinOps
- Security
- Infrastructure: servers, storage, data protection, virtualization
- Mainframe alternatives
- Quantum
- Industry software ecosystems

## How to build a competitive position

For every competitor, answer five questions:
1. **What is the client actually buying from them?** (platform, outcome, relationship, price)
2. **Where are they genuinely stronger?** Concede it early.
3. **Where is IBM differentiated in this client's context?** (hybrid and on-premises, regulated and sovereign, Z and Power integration, open models with indemnity, governance across vendors, Red Hat portability, consulting depth)
4. **What are the switching costs and lock-in on each side?** (egress, proprietary formats, licence terms, skills)
5. **What proof will change the decision?** (reference, proof of experience, TCO model, benchmark under the client's workload)

Prefer "coexist and govern" plays over "rip and replace": IBM often wins by governing and integrating what the client already has (for example, watsonx.governance over Azure OpenAI models, watsonx.data reading Iceberg tables shared with Snowflake or Databricks, Instana alongside an existing tool, Terraform across all clouds).

## Hyperscalers (AWS, Microsoft Azure, Google Cloud, Oracle Cloud Infrastructure)

| | Strengths | IBM angle |
| --- | --- | --- |
| AWS | Breadth, maturity, Bedrock and AgentCore, SageMaker, Trainium and Graviton silicon, mainframe modernization services | IBM software and Red Hat on AWS (ROSA, marketplace); IBM Consulting is a major AWS partner; governance and hybrid portability |
| Microsoft Azure | Enterprise relationship, Microsoft 365 and Copilot, Azure AI Foundry and Azure OpenAI, Fabric, Entra | watsonx.governance over Azure models; Red Hat on Azure (ARO); Orchestrate works with Microsoft 365; avoid fighting Copilot head-on, integrate |
| Google Cloud | Data and AI (BigQuery, Vertex AI, Gemini, Gemini Enterprise), TPUs, security (Mandiant; Wiz acquisition announced 2025 **(verify closing)**) | Open lakehouse with Iceberg interoperability; hybrid and sovereign deployments |
| Oracle (OCI) | Oracle Database estates, Exadata (X11M), Oracle Database@AWS/Azure/Google, Fusion apps | Power for Oracle licence efficiency; Db2 and PostgreSQL migration; data platform neutrality |

Treat hyperscalers as partners and competitors at once. Co-sell through their marketplaces where clients have committed spend.

## Data platforms and databases

| Competitor | Strengths | Where IBM differs |
| --- | --- | --- |
| Snowflake | Simplicity, data sharing, marketplace, Cortex AI, Snowpark, Polaris/Open Catalog for Iceberg, Postgres (Crunchy Data, 2025) | watsonx.data: multiple engines on open Iceberg, on premises and air-gapped, cost-optimised workload placement; can coexist via shared Iceberg |
| Databricks | Lakehouse leadership, Spark, Unity Catalog, Mosaic AI, Delta and Iceberg (Tabular), Lakebase (Neon, 2025) | Hybrid and on-premises deployment, Z and Db2 integration, governance across platforms with watsonx.data intelligence |
| Microsoft Fabric | Bundled with Microsoft estate, OneLake, Power BI | Open formats, multicloud and on premises, vendor-neutral governance |
| Google BigQuery, Amazon Redshift | Native cloud warehouses | Hybrid, cost control, open formats |
| Teradata, Cloudera, Oracle Autonomous | Incumbents in large enterprises | Modernization path to open lakehouse; Cloudera is closest on hybrid |
| Oracle Database, SQL Server, PostgreSQL (EDB, cloud services), MongoDB, Couchbase, Redis | Operational databases | Db2, Db2 for z/OS, DataStax (Cassandra and vector), managed PostgreSQL on IBM Cloud |
| Vector databases: Pinecone, Weaviate, Qdrant, pgvector, Elastic | AI retrieval | Milvus in watsonx.data, DataStax Astra DB, OpenSearch |

## AI platforms and agents

| Competitor | Strengths | IBM angle |
| --- | --- | --- |
| OpenAI (ChatGPT Enterprise, API, agents), Anthropic (Claude), Google Gemini, Meta Llama, Mistral, Cohere | Frontier models | watsonx is model-agnostic: use them where appropriate, govern them with watsonx.governance, use Granite for cost, openness and indemnity |
| Microsoft Copilot and Copilot Studio | Microsoft 365 integration, adoption | Orchestrate for cross-system agents and governed back-office automation; coexist |
| Salesforce Agentforce | CRM-native agents, Data Cloud | Orchestrate across systems beyond CRM; integrate rather than replace |
| ServiceNow AI Agents and AI Control Tower | ITSM and workflow estate | Orchestrate plus watsonx.governance for cross-platform governance |
| AWS Bedrock and AgentCore, Google Vertex AI and Gemini Enterprise, Azure AI Foundry | Cloud-native agent platforms | Hybrid and on-premises, governance over all of them |
| DataRobot, Dataiku, H2O.ai, Domino | MLOps and data science | watsonx.ai and OpenShift AI, governance, open source base |
| AI governance: Credo AI, Holistic AI, OneTrust, Microsoft Purview AI, ServiceNow AI Control Tower | Governance tooling | watsonx.governance: model and agent inventory, evaluations, regulation mapping (EU AI Act, ISO 42001, NIST AI RMF) |
| Coding assistants: GitHub Copilot, Cursor, Claude Code, Amazon Q Developer and Kiro, Gemini Code Assist, Windsurf **(verify ownership)** | Developer adoption | IBM Bob for enterprise and mainframe contexts, self-hosted option; do not overclaim against market leaders |

## Data governance and integration

| Competitor | Notes |
| --- | --- |
| Informatica (acquired by Salesforce, announced May 2025 **(verify close)**) | IDMC, strongest classic competitor; ownership change creates uncertainty for non-Salesforce clients |
| Collibra, Alation, Atlan, data.world (ServiceNow **(verify)**) | Catalog and governance |
| Microsoft Purview, Google Dataplex, AWS DataZone and SageMaker Unified Studio | Cloud-native governance |
| Fivetran (with dbt Labs merger announced 2025 **(verify)**), Matillion, Airbyte, Qlik (Talend), Oracle GoldenGate, Qlik Replicate, Striim | Integration and CDC |
| Reltio, Profisee, Semarchy, Informatica MDM, Stibo | Master data management |

## Application integration, APIs and events

| Competitor | Notes |
| --- | --- |
| MuleSoft (Salesforce) | API-led integration, strong developer community |
| Boomi, Workato, SnapLogic, Jitterbit | iPaaS |
| SAP Integration Suite | SAP-centric estates |
| Microsoft Azure Integration Services (Logic Apps, API Management, Service Bus) | Microsoft estates |
| TIBCO (Cloud Software Group) | Messaging and integration incumbent |
| Kong, Google Apigee, AWS API Gateway, Azure APIM, Gravitee | API management |
| Solace, RabbitMQ, ActiveMQ / Amazon MQ, Azure Service Bus | Messaging versus IBM MQ |
| Axway, OpenText (GXS), Cleo, GoAnywhere (Fortra), Kiteworks | B2B and MFT |

IBM wins on MQ reliability, mainframe integration, combined API, B2B, MFT and events portfolio, and hybrid control plane.

## Automation, observability, ITSM and FinOps

| Domain | Competitors |
| --- | --- |
| Observability | Datadog, Dynatrace, New Relic, Splunk (Cisco), Elastic, Grafana Labs, Chronosphere |
| AIOps and ITSM | ServiceNow, BMC Helix, PagerDuty, BigPanda |
| FinOps and ITFM | Flexera, CloudZero, Vantage, Broadcom (CloudHealth, Clarity), ServiceNow SPM |
| Process automation | UiPath, Automation Anywhere, Pega, Appian, Camunda, Microsoft Power Automate, Celonis (process mining) |
| Infrastructure automation | See hybrid-cloud-platform.md |
| Asset management | SAP EAM, IFS (Ultimo), Hexagon, Oracle, ServiceNow, Bentley (infrastructure) |

## Security

| Domain | Competitors |
| --- | --- |
| Platforms | Palo Alto Networks (Cortex XSIAM, Prisma; CyberArk acquisition announced 2025 **(verify close)**), Microsoft (Defender, Sentinel, Entra, Purview), CrowdStrike, Cisco (Splunk), Fortinet, Google (Mandiant, SecOps) |
| Data security | Varonis, Imperva (Thales), Cyera, BigID, Securiti (Veeam **(verify)**), Microsoft Purview |
| Identity | Okta, Microsoft Entra, Ping Identity, CyberArk, SailPoint, Saviynt |
| Quantum-safe | Thales, Entrust, Keyfactor, SandboxAQ, PQShield |

IBM positions with Palo Alto for SIEM and SOC, leads with Guardium (data), Verify (identity for complex hybrid estates), Vault (secrets), quantum-safe and X-Force services.

## Infrastructure

| Domain | Competitors | IBM angle |
| --- | --- | --- |
| Servers | Dell PowerEdge, HPE ProLiant and Compute, Lenovo ThinkSystem, Supermicro, Cisco UCS; Intel Xeon 6, AMD EPYC 9005, Arm (Ampere, Graviton, Cobalt) | Power for licence efficiency, reliability and scale-up; Z and LinuxONE for consolidation and security |
| Scale-up and mission critical | HPE Superdome Flex, Oracle Exadata, Fujitsu and Unisys mainframes **(verify status)** | Z and Power |
| AI infrastructure | NVIDIA (Blackwell, Rubin roadmap), AMD Instinct, Intel Gaudi, hyperscaler silicon (TPU, Trainium, Maia) | Spyre for inference on Z and Power; IBM Cloud GPUs; Storage Scale for AI data |
| Primary storage | Dell PowerMax and PowerStore, NetApp AFF and ASA (ONTAP), Pure Storage FlashArray and Evergreen, HPE Alletra Storage MP, Hitachi Vantara VSP One, Huawei OceanStor | FlashCore Module compression and ransomware detection, Safeguarded Copy, Storage Virtualize across heterogeneous arrays, DS8000 for Z |
| File and object for AI | VAST Data, DDN, WEKA, Pure FlashBlade, NetApp, Dell PowerScale, MinIO | Storage Scale, Storage Ceph |
| Data protection | Veeam, Rubrik, Cohesity (with Veritas data protection), Commvault, Dell PowerProtect | Storage Defender and Protect, tape air gap, Cyber Vault |
| Virtualization and HCI | Broadcom VMware VCF, Nutanix, Microsoft Azure Local, Proxmox | OpenShift Virtualization, Power Virtual Server, IBM Cloud |

## Mainframe alternatives

Rehost or emulation: AWS Mainframe Modernization (with Rocket and Blu Age), Microsoft and Google partner tooling, OpenText (Micro Focus) Enterprise Server, LzLabs, Kyndryl, Accenture, Infosys, TCS. Refactoring tools: Blu Age, Mechanical Orchard, Heirloom, Astadia, and generative-AI code conversion from hyperscalers.

IBM stance: total cost includes risk, MIPS migration effort, data consistency and non-functional parity. Offer an honest application-by-application assessment; for many core systems, "modernize on Z" plus hybrid integration costs less and carries less risk; for others, moving off is right.

## Quantum

Google Quantum AI, Quantinuum, IonQ, Rigetti, Pasqal, QuEra, PsiQuantum, Microsoft Azure Quantum, AWS Braket and Ocelot, Alice & Bob. IBM leads on scale of deployed systems, Qiskit adoption, a published fault-tolerance roadmap and the Quantum Network.

## Industry software ecosystems (aviation, airports, transportation)

See industry-aviation.md, industry-airports.md and industry-transportation.md for the industry vendors (Amadeus, Sabre, SITA, Lufthansa Systems, AMOS, Vanderlande, Siemens Mobility, Alstom, Hitachi Rail, Cubic, Navis and others). IBM rarely replaces these systems; it integrates, modernizes the platforms beneath them, governs their data and adds AI.
