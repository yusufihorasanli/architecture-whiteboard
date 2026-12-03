# IBM infrastructure: Z, LinuxONE, Power, Storage, accelerators, quantum

Last reviewed: 2026-12-03. Machine type models, maximum core counts, memory limits and performance figures change by generation and configuration: always confirm in the IBM Sales Manual and Redbooks before quoting. Items marked **(verify)** are lower confidence.

## Contents
- IBM Z
- LinuxONE
- Power
- AI acceleration (Telum, Spyre)
- Storage and data resilience
- Quantum
- How to position infrastructure

## IBM Z

| Generation | Announced | Processor | Notes |
| --- | --- | --- | --- |
| z15 | 2019 | z15 chip | Data privacy passports, instant recovery |
| z16 | April 2022 | Telum (on-chip AI accelerator) | Quantum-safe system; in-transaction AI inference |
| z17 | April 2025 (GA mid-2025) | Telum II (higher on-chip AI capacity, integrated DPU for I/O) | Paired with the IBM Spyre Accelerator (PCIe card) for generative and larger AI models; agentic operations; enhanced quantum-safe and data protection |

Strengths to articulate:
- **Transactional integrity and scale:** very high utilisation, mixed workloads, Parallel Sysplex for continuous availability, GDPS for multi-site disaster recovery.
- **Security:** pervasive encryption, Secure Execution, Crypto Express HSMs (FIPS 140-3 **(verify level)**), quantum-safe algorithms in hardware and firmware.
- **AI in the transaction:** fraud scoring and similar inference at transaction time on Telum, larger models on Spyre.
- **Cost model:** Tailored Fit Pricing and container pricing can change the software economics (see licensing).
- **Sustainability:** consolidation ratios versus distributed x86 for the right workloads.

Modernization stance: "modernize in place, integrate, and move only what benefits." Options are API enablement (z/OS Connect), event enablement (MQ, Data Gate for Confluent, CDC), DevOps (Wazi, Git, Jenkins and GitLab pipelines, Ansible for z/OS), code transformation (COBOL to Java on Z with AI assistance), hybrid data (Db2 for z/OS with watsonx.data via federation or Data Gate), and selective rehost or refactor off-platform where it really pays.

## LinuxONE

Linux-only mainframe for consolidation, confidential computing and digital assets. LinuxONE 4 (2022–2023) and **LinuxONE Emperor 5** on Telum II (2025). Positioned for open-source databases (PostgreSQL, MongoDB and others; check Oracle Database certification on Linux on IBM Z for the client's version before proposing it **(verify)**), Hyper Protect workloads, digital asset custody, and consolidation of hundreds of x86 cores. Lead with core consolidation (software licence savings), security, and energy and floor space.

## Power

| Generation | Year | Notes |
| --- | --- | --- |
| Power10 | 2021 | E1080, E1050, S1022, S1024 and others; transparent memory encryption; matrix math accelerators (MMA) for AI inference |
| Power11 | Announced July 2025 | E1180, E1150, S1124, S1122 and others **(verify model list)**; designed for zero planned downtime for maintenance, autonomous operations, Power Cyber Vault, Spyre Accelerator support |

Operating systems: IBM AIX, IBM i, Linux (RHEL, SUSE). Workloads: SAP HANA (large scale-up), Oracle Database on AIX, core banking and ERP on IBM i, Epic and other healthcare systems on AIX.

Offerings: Power Virtual Server (IBM Cloud, also in partner clouds **(verify)**), Power Private Cloud with Dynamic Capacity / Shared Utility Capacity, PowerVM, PowerVC, PowerHA, IBM i Merlin modernization tools **(verify)**.

Competitive frame: Power versus x86 (Intel Xeon 6, AMD EPYC 9005) for SAP HANA and Oracle. Win on per-core performance affecting Oracle and SAP licence cost, reliability, virtualization efficiency, memory scale and security. Be honest that x86 wins on ecosystem breadth, skills availability and public-cloud-native options.

## AI acceleration

- **Telum / Telum II:** on-chip inference accelerator in each Z processor, for low-latency inference inside transactions.
- **IBM Spyre Accelerator:** PCIe accelerator card (32 AI cores per card **(verify)**) for generative AI and larger models on z17, LinuxONE 5 and Power11. GA from late 2025 **(verify per platform)**.
- **IBM Cloud GPUs:** NVIDIA (H100, H200, L40S and newer), AMD Instinct MI300X, Intel Gaudi 3 **(verify current catalogue)**.
- **IBM Research AIU / NorthPole:** research chips, not products unless announced.

## Storage and data resilience

| Family | Purpose | Notes |
| --- | --- | --- |
| IBM FlashSystem (5000, 7000 and 9000 families; 2025 refresh with FlashCore Module generation 5 and agentic "FlashSystem.ai" features **(verify model names 5600, 7600, 9600)**) | Block storage, built on Storage Virtualize | FlashCore Modules with in-drive compression and ransomware detection, Safeguarded Copy, policy-based HA and DR |
| IBM DS8000 (G10, DS8A00 series) | Mainframe-class block storage | GDPS, Metro and Global Mirror, Safeguarded Copy |
| IBM Storage Scale and Storage Scale System 6000 | High-performance parallel file and object for AI and HPC | Content-aware storage for RAG, global data platform |
| IBM Storage Ceph | Software-defined object, block and file | Competes with MinIO, Dell ECS, NetApp StorageGRID |
| IBM Storage Fusion | Data services for OpenShift (backup, DR, storage) | |
| IBM Storage Defender, Storage Protect | Data resilience and backup across primary and secondary storage | Competes with Veeam, Rubrik, Cohesity-Veritas, Commvault |
| IBM Tape (TS4500, Diamondback, TS7700 virtual tape) | Archive, air-gapped cyber vault, mainframe virtual tape | Low cost per TB, physical air gap |
| IBM Storage Assurance and storage as a service | Consumption and refresh models | See licensing |

Cyber resilience narrative: immutable snapshots (Safeguarded Copy), anomaly detection in the drive, clean-room recovery (Cyber Vault on FlashSystem, DS8000 and Power), and an orchestrated recovery tested regularly. Map to DORA (EU), NIS2, and local critical infrastructure rules.

## Quantum

- **Hardware:** Eagle (127 qubits), Heron (133 and 156 qubits; tunable couplers, lower error), Nighthawk (2025, 120 qubits on a square lattice for more complex circuits **(verify)**), Loon (2025, experimental components for fault tolerance).
- **Roadmap:** quantum advantage demonstrations targeted by end of 2026; Kookaburra and Cockatoo as fault-tolerance milestones; **Starling** (around 2029, about 200 logical qubits and 100 million gates) built in Poughkeepsie; Blue Jay (2033+) **(roadmap, subject to change)**.
- **Software:** Qiskit SDK, Qiskit Functions, Qiskit Serverless, quantum-centric supercomputing with classical HPC.
- **Access:** IBM Quantum Platform (cloud), IBM Quantum System One and System Two on premises, Quantum Network membership.
- **Competitors:** Google Quantum AI (Willow, 2024), Quantinuum (H2, Helios), IonQ, Rigetti, Pasqal, QuEra, Microsoft (Majorana 1 topological claim, Azure Quantum), AWS (Ocelot, Braket), PsiQuantum.
- **Enterprise advice:** most clients should start with quantum-safe cryptography (a present risk: harvest now, decrypt later) and a small quantum readiness programme on use cases in optimisation, chemistry and simulation.

## How to position infrastructure

1. Start from workload fit, not platform loyalty: transaction profile, data gravity, latency, regulation, licence cost drivers, skills and resilience targets.
2. Quantify software licence impact (Oracle, SAP, IBM, Microsoft licences often outweigh hardware cost).
3. Show the hybrid picture: Z and Power integrated with OpenShift, cloud and SaaS, not isolated.
4. Bring resilience and security evidence (Safeguarded Copy, Cyber Vault drills, quantum-safe).
5. Offer consumption and flexible capacity models to remove the "big capex" objection.
