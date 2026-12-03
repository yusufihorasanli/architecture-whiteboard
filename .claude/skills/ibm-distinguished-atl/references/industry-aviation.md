# Industry: aviation (airlines, cargo, MRO)

Last reviewed: 2026-12-03. Numbers, thresholds and vendor ownership change; **(verify)** marks lower-confidence items. Confirm regulations with the client's compliance team and the regulator's own text.

## Contents
- How airlines make and lose money
- Business models and partnerships
- Commercial value chain
- Operations value chain
- Maintenance and engineering
- Safety, security and compliance
- Messaging and data standards
- Systems landscape and vendors
- Regulation
- Trends shaping 2025–2027
- AI and data use cases with value levers
- Reference architecture: airline operations and customer data platform
- IBM plays
- Discovery questions
- Glossary

## How airlines make and lose money

Airlines run on thin margins with high fixed costs and volatile inputs. Speak in their unit economics:

| Metric | Meaning | Why it matters |
| --- | --- | --- |
| ASK / ASM | Available seat kilometres (miles): capacity | Denominator for unit cost and revenue |
| RPK / RPM | Revenue passenger kilometres (miles): traffic | Demand actually carried |
| Load factor | RPK ÷ ASK | Utilisation of capacity |
| Yield | Passenger revenue ÷ RPK | Price level |
| RASK / PRASK / TRASK | Revenue per ASK (passenger or total) | Unit revenue |
| CASK and CASK ex-fuel | Cost per ASK, with and without fuel | Unit cost; ex-fuel shows controllable cost |
| Stage-length adjustment | Unit metrics fall as average sector length rises | Compare airlines fairly |
| Aircraft utilisation | Block hours per aircraft per day | Asset productivity |
| Ancillary revenue | Bags, seats, upgrades, loyalty, co-brand cards | Increasingly material; loyalty co-brand card revenue is a major profit pool for many carriers |
| On-time performance (OTP) | Share of flights within 15 minutes (A15 arrival, D15 departure) | Customer and cost driver |
| Completion factor | Flights operated ÷ scheduled | Reliability |
| Net Promoter Score, mishandled bags per 1,000 passengers | Customer outcomes | |

Cost structure (typical shares vary widely by model and year **(verify for the client)**): fuel, labour, aircraft ownership (leases and depreciation), maintenance, airport and air navigation charges, distribution, and passenger service. Disruption is a major hidden cost: compensation, rebooking, hotels, crew overtime and lost goodwill.

## Business models and partnerships

- **Network or full-service carriers:** hub-and-spoke, premium cabins, alliances, loyalty-centric.
- **Low-cost and ultra-low-cost carriers:** point-to-point, high utilisation, single fleet type, unbundled fares, direct distribution.
- **Hybrid, regional, leisure and charter, cargo-only (integrators and all-cargo carriers).**
- **Alliances:** Star Alliance, oneworld, SkyTeam. Commercial forms: codeshare, interline, special prorate agreements, metal-neutral joint ventures (revenue sharing on routes, needing antitrust immunity).

## Commercial value chain

1. **Network planning and scheduling:** route economics, fleet assignment, slot portfolio (IATA Worldwide Airport Slot Guidelines; slots at coordinated airports), schedule exchange in SSIM format.
2. **Pricing:** fare filing through ATPCO; dynamic and continuous pricing replacing fixed fare classes.
3. **Revenue management:** origin-and-destination (O&D) forecasting and optimisation, overbooking, group and corporate deals.
4. **Distribution:** global distribution systems (Amadeus, Sabre, Travelport), direct channels, IATA NDC (New Distribution Capability) APIs, aggregators.
5. **Retailing (Offers and Orders):** IATA's move from PNRs, e-tickets and EMDs to a single order record (ONE Order), enabling true retailing, bundles and third-party content.
6. **Merchandising and ancillaries:** seats, bags, lounges, upgrades, partner products; EMDs today.
7. **Loyalty:** accrual and redemption, tiers, partner earn, co-brand cards; often a separately valued business.
8. **Customer service and disruption:** rebooking, refunds, compensation, contact centres.
9. **Revenue accounting:** proration, interline billing through the IATA Clearing House, agency settlement through BSP (IATA) and ARC (United States), revenue integrity (duplicate and fictitious bookings, no-show abuse).
10. **Cargo:** capacity sales, pricing, booking, handling; e-AWB, IATA ONE Record, Cargo iQ milestones, dangerous goods.

## Operations value chain

- **Operations control centre (OCC/IOCC):** the nerve centre combining flight dispatch, movement control, crew control, maintenance control, customer recovery and the hub control centre.
- **Flight planning and dispatch:** routes, fuel (including tankering decisions and cost index), weather, NOTAMs, performance, EDTO/ETOPS, overflight charges.
- **Crew management:** pairing and rostering optimisation, qualifications and recency, flight time limitations (EASA ORO.FTL, FAA Part 117, local equivalents), fatigue risk management.
- **Aircraft routing (tail assignment):** maintenance windows and constraints.
- **Day of operations and disruption recovery:** aircraft swaps, delays and cancellations, crew recovery, passenger re-accommodation; air traffic flow restrictions (EUROCONTROL Network Manager slots/CTOT, FAA ground delay programmes).
- **Ground operations:** turnaround management, ground handling SLAs, load control and weight and balance, de-icing, station operations.
- **Aircraft communications:** ACARS (OOOI: out, off, on, in), electronic flight bags, connected aircraft data.

## Maintenance and engineering

- **Organisations:** continuing airworthiness management (CAMO), approved maintenance organisations (EASA Part-145, FAA Part 145), aircraft maintenance programme derived from the manufacturer's Maintenance Planning Document.
- **Work:** line checks, A-checks, C-checks and heavy checks; component and engine shop visits; life-limited parts tracking.
- **Compliance:** airworthiness directives, service bulletins, deferred defects under the Minimum Equipment List (MEL) and Configuration Deviation List.
- **Reliability programme:** component removal rates, technical dispatch reliability, repeat defects.
- **Data:** aircraft health monitoring, engine health monitoring (often contracted to engine OEM programmes), digital tech logs, ATA iSpec 2200 and Spec 2000 data standards, S1000D documentation.
- **Value levers:** fewer AOG (aircraft on ground) events, fewer unscheduled removals, lower spares inventory, shorter checks.

## Safety, security and compliance

- Safety Management Systems (ICAO Annex 19), Flight Data Monitoring (FDM/FOQA), air safety reports, line operations safety audits.
- Aviation security (ICAO Annex 17), passenger data obligations (API and PNR), sanctions and no-fly checks.
- Information security: EASA Part-IS for approved organisations **(verify applicability dates)**, US TSA cybersecurity requirements for airlines and airports **(verify current directives)**, GCAA (UAE) civil aviation cybersecurity guidelines, NIS2 where airlines are in scope as transport entities.

## Messaging and data standards

| Standard | Use |
| --- | --- |
| IATA Type B messages (over SITA and ARINC networks) | MVT (movement), LDM (load), PTM, PSM, CPM, ASM and SSM (schedule changes), PNL and ADL (passenger lists), PFS |
| SSIM | Standard schedules format |
| EDIFACT PAXLST and PNRGOV | API and PNR transmission to governments |
| AIDX | Flight data exchange between airlines and airports |
| NDC (XML and JSON APIs) | Offers and orders with sellers |
| ONE Order | Single customer order record |
| ONE Record | JSON-LD data sharing for cargo |
| ATA Spec 2000, iSpec 2200 | Maintenance and spares data |
| AIXM, FIXM, IWXXM | Aeronautical, flight and weather data in air traffic management |
| ARINC 424 | Navigation databases |

Integration reality: much airline traffic still runs over Type B messaging and IBM MQ; modernization adds events and APIs beside them rather than switching overnight.

## Systems landscape and vendors

| Domain | Vendors |
| --- | --- |
| PSS (reservations, inventory, departure control) | Amadeus Altéa, Sabre SabreSonic **(verify current branding)**, Navitaire (Amadeus) for LCCs, Hitit, IBS |
| Retailing and offers | Amadeus, Sabre, Accelya, Datalex, OpenJaw (IBS), PROS, FLYR |
| Revenue management and pricing | PROS, Sabre, Amadeus, FLYR, Accelya, in-house data science |
| Loyalty | Comarch, IBS, Collinson, Loyalty Prime, in-house |
| Operations control and crew | Lufthansa Systems (NetLine, Lido), Jeppesen (sold by Boeing to Thoma Bravo, 2025 **(verify)**), Sabre, IBS iFlight, CAE, Kronos (UKG) for ground staff |
| Maintenance and engineering | Swiss AviationSoftware AMOS, TRAX, IFS Maintenix, Ramco, Rusada, OEM platforms (Airbus Skywise, Boeing Global Services), IBM Maximo for asset-heavy operations **(verify aviation fit)** |
| Cargo | IBS iCargo, CHAMP, Accelya, Unisys Cargo Portal **(verify)** |
| Revenue accounting | Accelya, Sabre, SAP |
| Connectivity and messaging | SITA, Collins Aerospace (ARINC) |
| ERP and HR | SAP, Oracle, Workday |
| Customer engagement | Salesforce, Microsoft Dynamics, Genesys, NICE |

IBM rarely replaces these; it integrates, modernizes the platforms beneath them, governs the data across them and adds AI on top.

## Regulation

- **Passenger rights:** EU Regulation 261/2004 (with reform discussions **(verify status)**), UK261, US DOT automatic refunds rule (2024) **(verify current enforcement)**, Canada APPR, other national regimes.
- **Accessibility:** EU Regulation 1107/2006 (persons with reduced mobility), US Air Carrier Access Act.
- **Passenger data:** EU PNR Directive 2016/681, US APIS and Secure Flight, UAE NAIC under Federal Decree-Law No. 1 of 2013, GDPR and local privacy laws.
- **Sustainability:** ICAO CORSIA, EU ETS for aviation, ReFuelEU Aviation sustainable aviation fuel mandate (2% in 2025 rising to 6% in 2030 and 70% in 2050), UK SAF mandate, emissions reporting under CSRD for large EU companies.
- **Competition:** slot rules, joint venture antitrust immunity, state aid.
- **AI:** EU AI Act; EASA's AI roadmap and concept papers for AI in aviation **(verify current version)**.

## Trends shaping 2025–2027

- Offers and Orders and NDC adoption moving airlines toward retailing.
- PSS modernization and cloud migration by the major PSS vendors **(verify specific programmes)**.
- Aircraft and engine supply constraints (delivery delays, engine inspections) raising utilisation pressure and maintenance complexity.
- Workforce shortages (pilots, technicians, ground staff).
- AI agents in customer service and disruption management; generative AI for contact centres, ops documentation and revenue management analysis.
- Sustainability: SAF procurement, fuel efficiency, emissions reporting.
- Biometrics and digital identity: IATA One ID, digital travel credentials.

## AI and data use cases with value levers

| Use case | Value lever | Data needed | IBM building blocks |
| --- | --- | --- | --- |
| Disruption recovery (aircraft, crew, passengers) | Lower delay and compensation cost, higher NPS | ACARS and movements, schedules, crew legality, bookings | Confluent and Flink, Decision Optimization, Orchestrate agents with human approval |
| Predictive maintenance | Fewer AOG events and unscheduled removals | Aircraft health, tech logs, component history | watsonx.ai time-series models (Granite TS), Maximo, Content Cortex for manuals |
| Fuel efficiency (cost index, tankering, single-engine taxi) | Fuel and emissions savings | Flight plans, actual burn, weather | watsonx.data, watsonx.ai |
| Dynamic offers and continuous pricing | Revenue per passenger | Shopping, bookings, competitor fares | Data platform, model governance |
| Customer service agents | Contact centre cost, faster refunds | Orders, policies, disruption state | Orchestrate, Granite or third-party models, watsonx.governance |
| Revenue integrity and fraud (payment, loyalty) | Revenue leakage | Bookings, payments, loyalty activity | Streaming detection, Z if payments run there |
| Safety report analysis | Earlier risk signals | Air safety reports, FDM | NLP on watsonx, governed access |
| Crew pairing and rostering optimisation | Crew cost and robustness | Schedules, rules, preferences | Decision Optimization (CPLEX) alongside crew vendors |
| Document intelligence (MEL, manuals, contracts) | Faster, compliant answers | Technical library | Content Cortex, MCP, retrieval with access control |

## Reference architecture: airline operations and customer data platform

- **Sources:** PSS and DCS, loyalty, ops control, crew, MRO, ACARS and aircraft health, Type B messages, weather, ATC flow data.
- **Integration:** IBM MQ and Type B gateways for legacy messaging; IBM Confluent for events (movements, bookings changes, aircraft health); watsonx.data integration for batch and CDC; API Connect or webMethods for NDC and partner APIs.
- **Data:** IBM MDM for passenger and aircraft entities; watsonx.data lakehouse with raw, refined and curated zones; governed data products (on-time performance, reliability, passenger 360).
- **AI:** forecasting and optimisation models governed in watsonx.governance; Orchestrate agents for controllers and customer service with human approval.
- **Platform:** OpenShift across data centre and cloud; Z or Power where core systems run; cyber resilience with Safeguarded Copy.
- The interactive pages in this repository show this pattern for an aviation reading.

## IBM plays

1. Disruption management platform (events, optimisation, agents).
2. Passenger 360 and loyalty data foundation (MDM, lakehouse, governance, privacy).
3. Predictive maintenance and technical document intelligence (Maximo, watsonx, Content Cortex).
4. Integration modernization (MQ, APIs for NDC, B2B, events) with the hybrid control plane.
5. AI governance for customer-facing and pricing models (EU AI Act readiness).
6. Infrastructure resilience and quantum-safe programme for critical systems.
7. IBM Consulting for airline transformation programmes; Client Engineering for proofs on client data.

## Discovery questions

- What does one hour of hub disruption cost, and how is recovery decided today?
- Which systems are vendor-hosted, and what data rights and API access do you have?
- Where do you still rely on Type B and teletype, and what breaks when it fails?
- How many passenger IDs exist across PSS, loyalty, web and DCS?
- How are fuel decisions made and measured?
- What is your NDC and Offers and Orders roadmap, and who owns retailing data?
- Which AI decisions touch customers or safety, and who approves them?
- What are your SAF and emissions reporting obligations and data gaps?

## Glossary

ACARS (aircraft communications), AOG (aircraft on ground), ASK/RPK, ATPCO (fare filing), BSP/ARC (settlement), CAMO, CASK/RASK, CTOT (calculated take-off time), DCS (departure control), EDTO/ETOPS, EFB, EMD, FDM/FOQA, GDS, IOCC, MEL, MRO, NDC, OOOI, OTP, PNR, PSS, SAF, SSIM, Type B.
