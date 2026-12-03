# Licensing and commercial structures

Last reviewed: 2026-12-03. This file explains metrics and levers, not prices. Always confirm entitlement and terms with IBM licensing specialists, the client's contract (Passport Advantage agreement, ELA, transaction documents) and current announcement letters. Never quote prices or discounts.

## IBM software metrics

| Metric | How it counts | Watch for |
| --- | --- | --- |
| PVU (Processor Value Unit) | Per core, weighted by processor type | Sub-capacity requires the IBM License Metric Tool (ILMT) or IBM License Service on containers, with quarterly reports retained |
| VPC (Virtual Processor Core) | Per virtual or physical core available to the software | Common for Cloud Pak and container-era licences |
| RVU (Resource Value Unit) | Per managed resource (for example, terabytes, devices, users), tiered | Product-specific definitions |
| Authorized User, Concurrent User, Install, Client Device | User or install based | Clarify named versus concurrent |
| MSU and MLC (Z) | Monthly Licence Charge for z/OS software based on MSU consumption (rolling four-hour average under traditional models) | Peak management, capping |
| Resource Unit and consumption | SaaS and consumption models (watsonx, Integration, Apptio) | Forecast usage; monitor overage |

**Cloud Paks and entitlement ratios:** Cloud Pak licences were sold in VPCs with conversion ratios between included products, letting clients deploy the mix they need. IBM Integration Software Capacity and Consumption replace Cloud Pak for Integration; confirm conversion rules for existing entitlements **(verify)**.

**Sub-capacity:** clients licensing below full physical capacity on virtualised x86 must use ILMT (or IBM License Service for containers) and meet reporting rules. Non-compliance is the most common audit finding. Raise it early in every account plan.

## IBM Z commercial models

- **Tailored Fit Pricing (TFP):** Enterprise Consumption (pay for MSU consumed, not peaks) and Enterprise Capacity solutions. Removes the incentive to cap and simplifies growth for new workloads.
- **Container Pricing for IBM Z:** separate pricing for qualified new workloads, development and test, or payments solutions.
- **Capacity on Demand:** Capacity Backup, On/Off Capacity on Demand, flexible capacity for cyber resiliency (shift capacity between sites).
- **zIIP offload:** eligible work (Java, Db2 parts, XML, some analytics) runs on specialty engines with lower software cost.

## Power commercial models

- Power Private Cloud with Shared Utility Capacity / Dynamic Capacity: pooled capacity across systems, pay per use above a base **(verify current naming)**.
- Capacity on Demand activations.
- Power Virtual Server: hourly or monthly cloud consumption, with bring-your-own-licence options for some software.
- Oracle and SAP licence effects: per-core software costs often dominate; Power core performance can reduce licensed cores. Confirm the client's Oracle partitioning rules (Oracle recognises PowerVM LPARs as hard partitioning **(verify current Oracle policy document)**).

## Storage commercial models

Storage as a service with committed capacity and burst; IBM Storage Assurance (refresh and upgrade programme) **(verify current terms)**; FlashCore Module compression changes usable versus effective capacity, so always size on the client's data reduction profile.

## Red Hat and HashiCorp

- **Red Hat:** annual or multi-year subscriptions, typically per core pair or socket pair and per node; OpenShift Platform Plus bundles; cloud-provider billing through ROSA and ARO; Red Hat Cloud Access to bring subscriptions to public clouds.
- **HashiCorp:** HCP consumption (resources under management for Terraform, clients and secrets for Vault) and self-managed Enterprise subscriptions **(verify current metrics)**.

## Enterprise agreements and routes to market

- **Enterprise Licence Agreement / Enterprise Software and Services Option (ESSO):** multi-year commitments with defined growth; align with roadmap so the client uses what they buy.
- **Passport Advantage and Passport Advantage Express;** IBM Cloud subscriptions and credits.
- **Hyperscaler marketplaces:** IBM software, watsonx, Red Hat and Confluent on AWS, Azure and Google marketplaces can draw down the client's committed cloud spend. This is often decisive.
- **Business Partners and distributors:** respect the client's procurement route.
- **IBM Global Financing:** leasing, deferred payment and technology refresh options **(verify current scope)**.
- **Technology Lifecycle Services (TLS):** hardware and software support, multivendor maintenance, Expert Care tiers.

## Licensing hygiene checklist for every account

1. Inventory entitlements versus deployments, including containers and cloud.
2. Confirm ILMT or License Service coverage and report retention.
3. Map renewals and end-of-support dates (IBM Product Lifecycle pages).
4. Identify shelfware and redeploy or convert.
5. Model the commercial effect of the target architecture (for example, moving Oracle to Power, z/OS workloads under TFP, VMware exit to OpenShift).
6. Never promise licence outcomes in writing without IBM licensing sign-off.
