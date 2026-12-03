# IBM software portfolio

Last reviewed: 2026-12-03. Items marked **(verify)** are lower confidence or change often. Confirm versions, status and names on IBM Docs and announcement letters before quoting them to a client.

## Contents
- Portfolio structure and recent moves
- AI: watsonx and Granite
- Data: lakehouse, databases, governance, integration
- Application integration and events
- Automation, observability and FinOps
- Business automation and content
- Asset, supply chain and sustainability applications
- Security
- IBM Z and mainframe software
- Developer tools

## Portfolio structure and recent moves

IBM Software is organised around hybrid cloud (Red Hat), automation, data, AI, transaction processing (Z software) and security. Recent acquisitions that changed the portfolio:

| Year | Acquisition | Where it landed |
| --- | --- | --- |
| 2019 | Red Hat | Hybrid cloud platform (operates with independence) |
| 2020 | Instana | Observability |
| 2021 | Turbonomic | Application resource management |
| 2023 | Apptio (with Cloudability, Targetprocess) | IT financial management, FinOps |
| 2023 | NS1 | DNS and network automation (IBM NS1 Connect) |
| 2024 | StreamSets, webMethods (from Software AG) | Data integration, application integration |
| 2024 | Kubecost | Kubernetes cost management (Apptio) |
| 2025 | HashiCorp (Terraform, Vault and others) | Infrastructure and security lifecycle automation |
| 2025 | DataStax **(verify close date)** | Cassandra and vector database, Astra DB |
| 2025 | Hakkoda | Data consulting (IBM Consulting) |
| 2026 | Confluent (closed 17 March 2026) | Event streaming: Kafka, Flink, Tableflow |

Divestitures to remember: QRadar SaaS to Palo Alto Networks (2024), The Weather Company (2024), Kyndryl infrastructure services spin-off (2021), Watson Health to Merative (2022).

## AI: watsonx and Granite

| Product | What it is | Notes |
| --- | --- | --- |
| watsonx.ai | Studio to build, tune, evaluate and deploy models and AI apps | SaaS and self-managed on OpenShift; IBM, open and third-party models |
| watsonx.governance | AI inventory, factsheets, evaluations, risk and compliance for models and agents | Governs third-party models too, including ones on AWS and Azure; integrates with Orchestrate |
| watsonx Orchestrate | Builds and runs AI agents and multi-agent flows; agent catalog; agentic control plane; guardrails | Positions against Copilot Studio, Agentforce, ServiceNow AI Agents, Gemini Enterprise |
| Granite models | IBM open (Apache 2.0) model family: language, code, time series, embedding, guardian (safety), vision | Granite 4.0 (2025) introduced a hybrid Mamba-transformer architecture for lower memory use **(verify current generation)** |
| IBM Bob | AI development partner: Agent, Plan and Ask modes, MCP support, self-hosted option | GA 28 April 2026; successor positioning to watsonx Code Assistant **(verify)** |
| watsonx Code Assistant for Z | Explains, refactors and converts COBOL and PL/I toward Java on Z | Part of mainframe modernization plays **(verify branding under Bob)** |
| Red Hat AI (OpenShift AI, RHEL AI, AI Inference Server with vLLM) | Model platform | See hybrid-cloud-platform.md |

Differentiators to lead with: open models with IP indemnity, governance across any model, deployment anywhere (including air-gapped and on IBM Z/Power with Spyre), and enterprise integration through Orchestrate.

## Data

**Lakehouse and analytics**
- **watsonx.data:** open hybrid lakehouse on Apache Iceberg with Presto (Java and C++ / Velox), Spark (with Gluten acceleration), Milvus vector database, OpenSearch and Cassandra integration, external catalogs, and Db2 and Netezza engines reading the same tables. Release 2.4.2 queries Confluent Tableflow tables in place.
- **Db2 Warehouse** and **Netezza Performance Server:** warehouses that can read and write Iceberg.
- **Cognos Analytics** (BI with AI assistant), **Planning Analytics** (TM1-based planning), **SPSS Statistics and Modeler**, **Decision Optimization** (CPLEX).

**Operational databases**
- **Db2** (LUW 12.1 in 2024; Db2 13 for z/OS), **Informix**, **IMS**, **Cloudant**.
- **DataStax:** Astra DB and Hyper-Converged Database (Apache Cassandra plus vector search), Langflow **(verify packaging after acquisition)**.
- IBM Cloud Databases for PostgreSQL, MongoDB, Redis, Elasticsearch and others (managed).

**Data governance and quality: watsonx.data intelligence**
Catalog and glossary, data classes, data quality, lineage (OpenLineage plus scanners), data protection rules (masking, row filtering), Data Product Hub, and an MCP server that gives agents context. It replaced and absorbed IBM Knowledge Catalog, Manta lineage and Data Product Hub branding **(verify naming in client's release)**.

**Master data:** IBM Master Data Management (renamed from Match 360 at version 2.3, February 2026); profiling and quality workflows require watsonx.data intelligence.

**Data integration: watsonx.data integration**
One control plane over DataStage (batch ETL and ELT), StreamSets (streaming pipelines), IBM Data Replication (log-based CDC), Databand (data observability), Unstructured Data Integration (documents to embeddings) and remote engines that run near the data. IBM Data Gate for Confluent streams Db2 for z/OS changes into Kafka.

## Application integration and events

Packaged since August 2026 as **IBM Integration**:
- **IBM Integration SaaS** (formerly webMethods Hybrid Integration).
- **IBM Integration Software, Capacity** (formerly Cloud Pak for Integration; release 16.2.1) and **Consumption** models.

Capabilities: IBM MQ and MQ Advanced (including native HA and cross-region replication), App Connect, API Connect (with developer portal), DataPower Gateway, webMethods Integration (12.1), webMethods API management, webMethods B2B (with Sterling B2B Integration VAN), webMethods Managed File Transfer, Aspera High-Speed Transfer, Event Endpoint Management, and the webMethods Hybrid Control Plane.

Events: IBM Confluent is now the strategic Kafka and Flink platform. Event Streams and Event Processing are deprecated with a transition path to Confluent Platform; Event Endpoint Management continues and works with Confluent and other Kafka platforms.

Sterling B2B Integrator, Sterling File Gateway, Connect:Direct and Sterling Partner Engagement Manager remain the classic B2B and MFT estate **(verify positioning alongside webMethods B2B)**.

## Automation, observability and FinOps

| Product | Purpose | Main competitors |
| --- | --- | --- |
| Instana | Full-stack observability, APM, real-time tracing | Datadog, Dynatrace, New Relic, Splunk Observability |
| Turbonomic | Automated resource optimisation for VMs, containers and cloud | Native cloud optimisers, VMware Aria |
| Apptio (ApptioOne, Cloudability, Targetprocess, Kubecost) | Technology business management, FinOps, strategic portfolio management | Flexera, ServiceNow SPM, Broadcom Clarity and CloudHealth |
| IBM Concert | AI-driven application operations: risk, resilience, compliance; Concert Secure Coder in preview since May 2026 | ServiceNow, Dynatrace, Snyk (for secure coding) |
| Cloud Pak for AIOps | Event correlation and incident automation | ServiceNow ITOM, BigPanda, Moogsoft (Dell) |
| SevOne / Network Performance Management, IBM NS1 Connect, Hybrid Cloud Mesh **(verify current names)** | Network observability, DNS, multicloud networking | Kentik, Cisco ThousandEyes, Infoblox |
| HashiCorp Terraform, Vault, others | See hybrid-cloud-platform.md | |
| Red Hat Ansible Automation Platform | See hybrid-cloud-platform.md | |

## Business automation and content

Cloud Pak for Business Automation brings together Business Automation Workflow (BPM and case), Operational Decision Manager (rules), Automation Decision Services, FileNet Content Manager, Datacap (capture), Robotic Process Automation and Process Mining. **IBM Content Cortex** (GA 26 June 2026) is the AI-era content platform with MCP servers so agents act on documents in place under retention and access rules.

Competitors: Pega, Appian, Camunda, UiPath, Automation Anywhere, Microsoft Power Platform; OpenText, Hyland, Box, Microsoft SharePoint and Purview for content.

## Asset, supply chain and sustainability applications

- **Maximo Application Suite:** enterprise asset management, monitoring, health and predict, visual inspection, mobile, and industry solutions including aviation, transportation, utilities, oil and gas, nuclear and civil infrastructure. Competes with SAP EAM, IFS, Hexagon EAM, ServiceNow and Oracle.
- **Maximo Real Estate and Facilities** (formerly TRIRIGA) **(verify)**.
- **Sterling Order Management, Sterling Intelligent Promising, Supply Chain Intelligence Suite.**
- **Envizi:** ESG data and emissions reporting.
- **Environmental Intelligence Suite** (geospatial and weather analytics) **(verify after Weather Company sale)**.

## Security

| Area | IBM offering | Notes |
| --- | --- | --- |
| Data security | Guardium Data Protection, Guardium Data Security Center, Guardium AI Security, Guardium Quantum Safe | Discovery, activity monitoring, DSPM, AI security posture, cryptography inventory |
| Identity | IBM Verify (workforce and customer IAM, identity threat detection and response) | Competes with Okta, Microsoft Entra, Ping, CyberArk |
| Endpoint and mobile | MaaS360 | Competes with Intune, Workspace ONE (Omnissa) |
| SIEM and SOAR | QRadar SaaS sold to Palo Alto Networks (2024), with migration to Cortex XSIAM; QRadar on-premises supported **(verify current status)** | Do not lead with SIEM; partner with Palo Alto |
| Secrets and PKI | HashiCorp Vault | Dynamic secrets, PKI, encryption as a service |
| Quantum-safe | Guardium Quantum Safe, Quantum Safe Explorer and Remediator, z17 and LinuxONE quantum-safe crypto | NIST standards ML-KEM (FIPS 203), ML-DSA (FIPS 204) and SLH-DSA (FIPS 205), published August 2024; IBM co-developed the algorithms |
| Confidential computing | Hyper Protect Services and Secure Execution on Z and LinuxONE, Crypto Express HSMs, Hyper Protect Crypto Services (keep your own key) | |
| Services | IBM X-Force (threat intelligence, red team, incident response), IBM Consulting Cybersecurity Services | |

## IBM Z and mainframe software

z/OS (3.1, 3.2 in 2025 **(verify)**), z/VM, Linux on Z, CICS Transaction Server, IMS, Db2 for z/OS, IBM MQ for z/OS, z/OS Connect (APIs), Z Development and Test Environment, Wazi (cloud-native development for Z), IBM Developer for z/OS, Z Anomaly Analytics, OMEGAMON, Z Operational Log and Data Analytics, Data Gate, Tailored Fit Pricing (see licensing), z/OS Container Extensions, Red Hat OpenShift on Z. Modernization tooling: watsonx Code Assistant for Z or Bob, Application Discovery and Delivery Intelligence (ADDI), z/OS Connect.

## Developer tools

IBM Bob, Red Hat Developer Hub (Backstage), OpenShift Dev Spaces, Red Hat Trusted Software Supply Chain, Concert Secure Coder, Ansible Lightspeed, Terraform. Competitors: GitHub Copilot, Cursor, Claude Code, Amazon Q Developer and Kiro, Gemini Code Assist, Snyk, GitLab.
