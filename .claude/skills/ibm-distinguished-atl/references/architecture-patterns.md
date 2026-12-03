# Reference architecture patterns

Each pattern lists the problem, the IBM building blocks, key decisions and common traps. Adapt to the client; never present a pattern as a product bundle.

## 1. Hybrid cloud platform

- **Problem:** applications spread across data centres, clouds and edge with inconsistent operations and cost.
- **Building blocks:** OpenShift everywhere (including ROSA, ARO, OpenShift on IBM Cloud), Advanced Cluster Management, Terraform for provisioning, Ansible for configuration, Vault for secrets, Instana and Turbonomic for operations, Apptio for cost.
- **Decisions:** placement policy per workload (data gravity, latency, regulation, cost); landing-zone standards; platform engineering model (internal developer platform with Developer Hub).
- **Traps:** building a platform without consuming teams; copying VMware operating models into Kubernetes.

## 2. Data and AI platform

- **Problem:** data copies, unclear lineage, AI that cannot be explained.
- **Building blocks:** sources → watsonx.data integration (batch, CDC, streaming, documents) and IBM Confluent (events) and IBM MDM → watsonx.data (Iceberg, multiple engines, Milvus) → serving (SQL, APIs, data products, MCP tools) → consumers (BI, data science, agents, apps); watsonx.data intelligence governs from above; watsonx.governance governs models and agents.
- **Decisions:** freshness budget per consumer; zero-copy versus replicate; raw, refined and curated zones; who owns each data product; where embeddings live and how deletion propagates.
- **Traps:** registering lakehouse tables through a plain Presto connector so rules never reach the engine; two copies of the same stream table (Tableflow and pipeline) drifting.
- **Demo asset:** the interactive architecture and whiteboard pages in this repository (index.html and whiteboarding.html).

## 3. Agentic AI in the enterprise

- **Problem:** agents need tools, data and permissions without becoming a security hole.
- **Building blocks:** watsonx Orchestrate (agents, multi-agent flows, agentic control plane, guardrails), MCP servers (watsonx.data intelligence, Content Cortex, Confluent Real-Time Context Engine, custom), models via watsonx.ai, OpenShift AI or third parties, watsonx.governance inventory and evaluations, Vault-issued credentials, Verify for identity, Guardium AI Security.
- **Decisions:** human-in-the-loop thresholds; agent identity (its own service identity versus delegated user identity); tool scopes; evaluation and red-teaming before production; kill switch.
- **Traps:** agents with database credentials; ungoverned shadow agents; no evaluation after model updates.

## 4. Mainframe modernization (hybrid)

- **Problem:** core systems on Z with skills risk, slow change and integration friction.
- **Building blocks:** z/OS Connect (APIs), MQ and Data Gate for Confluent (events), CDC to the lakehouse, Wazi and Git-based DevOps, Ansible for z/OS, AI-assisted code understanding and transformation (Bob, watsonx Code Assistant for Z, ADDI), OpenShift on Z or LinuxONE for new cloud-native workloads, Tailored Fit Pricing.
- **Decisions:** per application, choose retain and integrate, refactor on Z, or move off; data consistency strategy; skills plan.
- **Traps:** big-bang rewrites; ignoring batch and operational dependencies; comparing hardware cost alone.

## 5. Cyber resilience and operational resilience

- **Problem:** ransomware and regulators (DORA, NIS2, sector rules) demand proven recovery.
- **Building blocks:** Safeguarded Copy on FlashSystem and DS8000, FlashCore Module anomaly detection, Storage Defender, Cyber Vault clean-room on Power or Z, GDPS for Z, tape air gap, Guardium, Vault, Instana, Concert for resilience posture, IBM X-Force incident response.
- **Decisions:** minimum viable company services; recovery time and point per service; isolation design; test cadence.
- **Traps:** backups that share credentials with production; never rehearsed recovery.

## 6. Quantum-safe transition

- **Problem:** harvest-now-decrypt-later risk to long-lived data; regulators setting migration timelines.
- **Building blocks:** cryptography discovery and inventory (Guardium Quantum Safe, Quantum Safe Explorer), cryptographic bill of materials, prioritisation, crypto-agility through central services (Vault, HSMs, Crypto Express), quantum-safe protocols on z16, z17 and LinuxONE, remediation tooling.
- **Decisions:** order of migration (long-lived sensitive data and external interfaces first); hybrid classical plus post-quantum during transition.
- **Traps:** treating it as a one-off project instead of building crypto-agility.

## 7. Sovereign and regulated deployment

- **Problem:** data and operations must stay in a jurisdiction or inside the organisation.
- **Building blocks:** self-managed software on OpenShift through IBM Software Hub, disconnected installs, keep-your-own-key, confidential computing on Z and LinuxONE, data integration remote engines, self-managed Confluent Platform, in-country model serving on OpenShift AI, IBM Cloud Satellite **(verify)**, sovereign offerings **(verify)**.
- **Decisions:** classify data and map each class to permitted locations; per-component residency (not per product); operator nationality and support access.
- **Traps:** assuming a SaaS feature is available in-region; overlooking telemetry and support data flows.

## 8. Event-driven integration

- **Problem:** point-to-point integrations, batch latency, brittle APIs.
- **Building blocks:** IBM MQ for assured delivery, IBM Confluent for event streaming, Event Endpoint Management for self-service topics, API Connect and webMethods for APIs, App Connect and webMethods Integration for flows, B2B and MFT for partners, the hybrid control plane for operations.
- **Decisions:** message versus event versus API per interaction; schema governance; ownership of topics; replay and retention.
- **Traps:** using Kafka as a database; no schema registry; no consumer ownership.

## Non-functional checklist for any architecture

Availability and recovery, performance and scale, security (identity, secrets, encryption, network), data protection and residency, observability, cost and FinOps, sustainability (energy, carbon reporting via Envizi), operability and skills, licence model, exit strategy and portability.
