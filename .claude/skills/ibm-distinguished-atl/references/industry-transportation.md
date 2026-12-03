# Industry: transportation (rail, public transport, roads, maritime and ports, logistics)

Last reviewed: 2026-12-03. **(verify)** marks lower-confidence items. Regulations and standards differ by country; confirm with the client's regulator.

## Contents
- Cross-cutting realities
- Rail
- Urban public transport (metro, tram, bus, on-demand)
- Roads, tolling and intelligent transport systems
- Maritime and ports
- Freight and logistics
- Cross-modal standards
- Regulation and security
- Trends shaping 2025–2027
- AI and data use cases with value levers
- Reference architecture: real-time network platform
- IBM plays
- Discovery questions
- Glossary

## Cross-cutting realities

- **Asset-intensive and long-lived:** rolling stock, track, signalling, vessels and cranes last decades; IT must integrate with operational technology (OT) that changes slowly and is safety-certified.
- **Safety first:** safety cases and certification (for example CENELEC EN 50126, EN 50128/EN 50716, EN 50129 in rail) limit what can change and how fast. Analytics advises; certified systems act.
- **Public funding and contracts:** many operators work under public service contracts with performance regimes; KPIs drive penalties and bonuses.
- **Multi-party data:** infrastructure managers, operators, authorities, ticketing providers and passengers each own part of the picture.
- **Decarbonisation and electrification** are reshaping fleets, energy demand and depots.

## Rail

**Roles:** infrastructure manager (track, signalling, timetabling, capacity allocation) and railway undertakings (passenger and freight operators); separated in the EU, integrated in many other countries.

**Value chain:** capacity planning and path allocation → timetabling → rolling stock and crew planning → real-time traffic management → passenger information → maintenance of fleet and infrastructure → ticketing and revenue → performance and regulatory reporting.

| KPI | Meaning |
| --- | --- |
| Punctuality (for example, arrivals within 5 minutes; UK Public Performance Measure and successors **(verify)**) | Service quality and contract performance |
| Cancellations and delay minutes, with attribution | Who caused the delay (contract penalties) |
| Mean distance between failures (MDBF) | Rolling stock reliability |
| Asset availability and condition | Infrastructure health |
| Load factor and crowding | Capacity planning |
| Cost per train-kilometre, revenue per passenger-kilometre | Economics |
| Safety: signals passed at danger, precursor indicators | Safety performance |

**Systems and vendors:**

| Domain | Vendors |
| --- | --- |
| Signalling and control (ETCS/ERTMS, CBTC, interlocking, PTC in the US) | Siemens Mobility, Alstom, Hitachi Rail (with the former Thales Ground Transportation Systems, 2024), Wabtec, CAF Signalling, Indra |
| Traffic management systems | Siemens, Hitachi Rail, Indra, Alstom |
| Planning and timetabling | Siemens (Hacon), IVU (IVU.rail), Trapeze, Dassault Systèmes (DELMIA Quintiq), in-house |
| Rolling stock | Alstom, Siemens Mobility, Stadler, CAF, Hitachi Rail, CRRC, Talgo |
| Asset management | IBM Maximo, SAP, Bentley, Trimble, Siemens Railigent X **(verify)** |
| Wayside and on-board monitoring | OEM platforms and specialists |
| Ticketing and retail | See urban public transport; national retail platforms; Distribution via TAP/TSI-based standards |

**Standards and regulation:** EU Fourth Railway Package, Technical Specifications for Interoperability (TSI, including TAP for passengers and TAF for freight telematics), European Union Agency for Railways, national regulators (UK Office of Rail and Road, US Federal Railroad Administration), RAMS standards (EN 50126), software and safety standards (EN 50128 being replaced by EN 50716 **(verify)**, EN 50129), rail cybersecurity CLC/TS 50701 and IEC 62443, ISO 55000 asset management.

## Urban public transport (metro, tram, bus, on-demand)

**Roles:** public transport authority (plans, funds, sets fares, often owns data) and operators (run services under gross-cost or net-cost contracts); ticketing may be run by the authority or a provider.

**Value chain:** network design → scheduling and blocking → driver rostering → daily operations with CAD/AVL (computer-aided dispatch and automatic vehicle location) → passenger information → fare collection and revenue → maintenance and depots → performance reporting.

| KPI | Meaning |
| --- | --- |
| On-time performance or headway adherence; excess wait time for frequent services | Reliability as passengers feel it |
| Ridership (boardings, passenger-km) | Demand |
| Farebox recovery ratio | Share of operating cost covered by fares |
| Cost per vehicle-km and per vehicle-hour | Efficiency |
| Mean distance between failures | Fleet reliability |
| Crowding, accessibility compliance | Service quality |
| Customer satisfaction | Outcome |

**Systems and vendors:**

| Domain | Vendors |
| --- | --- |
| Scheduling and rostering | GIRO (HASTUS), Optibus, IVU, Trapeze (Modaxo) |
| CAD/AVL and real-time information | INIT, Trapeze, Clever Devices, Swiftly, Siemens Mobility, Hitachi Rail **(verify)** |
| Fare collection (account-based, open-loop contactless EMV) | Cubic, Conduent, INIT, Masabi, Littlepay, Flowbird, Vix |
| On-demand and MaaS | Via, Padam (Siemens), Moovit (Mobileye), Transit, Trafi **(verify)** |
| Automatic passenger counting | Specialist sensor vendors |
| Fleet electrification and charging management | Depot charging platforms, OEMs (BYD, Solaris, Volvo, New Flyer) |
| Assets | IBM Maximo, SAP, Trapeze EAM |

**Standards:** GTFS (schedules), GTFS-Realtime, GTFS-Fares v2, SIRI (real-time), NeTEx (network and timetable exchange), Transmodel (reference model), ITxPT (on-board IT architecture), MDS (micromobility data), TOMP-API (MaaS).

**Regulation:** EU Regulation 1370/2007 on public service obligations, EU multimodal travel information rules (Delegated Regulation 2017/1926 and its revision **(verify)**), accessibility laws, US Federal Transit Administration requirements and National Transit Database reporting, data protection for ticketing and travel histories.

## Roads, tolling and intelligent transport systems

- **Traffic management centres:** incident detection, variable message signs, ramp metering, signal control, tunnel safety systems.
- **Tolling and road user charging:** free-flow tolling with ANPR and tags, interoperable electronic tolling (EU EETS), congestion pricing (for example London, Stockholm, Singapore ERP, New York's 2025 programme **(verify status)**).
- **Connected vehicles:** C-ITS and V2X messages, cooperative services.
- **Road asset management:** pavement condition, bridges and structures inspection, winter maintenance.
- **Vendors:** Kapsch TrafficCom, Conduent, TransCore, Q-Free, Cubic, Yunex Traffic, SWARCO, Iteris, Siemens and others.
- **Standards:** DATEX II (EU road data exchange), NTCIP (US), ETSI C-ITS standards.

## Maritime and ports

- **Port operations:** port community systems (for example Portbase, DAKOSY **(verify)**), terminal operating systems (Navis N4 from Kaleris, Tideworks, CyberLogitec, TBA), vessel traffic services, berth and yard planning, gate automation, customs integration.
- **KPIs:** berth productivity (moves per hour), vessel turnaround time, yard utilisation, truck turn time, dwell time, crane availability, emissions per container.
- **Standards:** UN/EDIFACT messages (BAPLIE, COPRAR, CODECO, COARRI), DCSA standards (electronic bill of lading, track and trace), IMO FAL Convention, EU Maritime Single Window environment (applying from August 2025 **(verify)**).
- **Regulation:** IMO energy efficiency measures (EEXI, CII), EU ETS for shipping (phased from 2024), FuelEU Maritime (from 2025), IMO cyber risk guidance and IACS unified requirements E26 and E27 for new ships **(verify)**, ISPS Code for port security, NIS2 for port operators.

## Freight and logistics

- **Systems:** transport management (TMS), warehouse management (WMS), visibility platforms (project44, FourKites), freight forwarding (WiseTech CargoWise), customs (EU ICS2, Union Customs Code), carriers' booking platforms, yard management.
- **Digital documents:** e-CMR, EU electronic freight transport information regulation (eFTI, Regulation 2020/1056, with obligations phasing in from 2026–2027 **(verify)**), electronic bills of lading.
- **Emissions reporting:** GLEC Framework and ISO 14083 for transport chain emissions; CSRD for large companies.
- **Vendors:** SAP, Oracle, Blue Yonder, Manhattan Associates, Descartes, Kinaxis, e2open (WiseTech **(verify)**), Transporeon (Trimble).
- **IBM relevance:** Sterling Order Management and Supply Chain Intelligence Suite, Sterling B2B and IBM Integration for partner messaging, watsonx for forecasting and exception handling, Envizi for emissions, Maximo for fleet and depot assets.

## Cross-modal standards

GTFS and GTFS-Realtime, SIRI, NeTEx and Transmodel (passenger information), DATEX II (roads), TAP and TAF TSI (rail), AIDX (aviation interface), UN/EDIFACT and DCSA (shipping), ISO 14083 (emissions), IEC 62443 (OT security), ISO 55000 (asset management), ISO 39001 (road traffic safety).

## Regulation and security

- **Critical infrastructure:** NIS2 covers air, rail, water and road transport entities in the EU; national critical infrastructure laws elsewhere (for example UAE critical information infrastructure policy, Saudi NCA controls, US TSA security directives for rail and pipelines **(verify current scope)**).
- **OT security:** IEC 62443 zones and conduits; segmentation between corporate IT, operational systems and safety systems.
- **Data:** GDPR and local laws for travel histories, CCTV, ANPR and biometrics; open-data obligations for timetables and real-time information.
- **AI:** EU AI Act treats AI used as a safety component in critical infrastructure management, including road traffic, as high-risk **(verify scope for the use case)**.

## Trends shaping 2025–2027

- Electrification of buses, depots and rail lines; energy management becomes an operations problem.
- Account-based and open-loop ticketing, MaaS and on-demand services.
- Predictive maintenance using on-board and wayside data, and digital twins of networks and depots.
- Rail capacity programmes and ETCS rollout; CBTC upgrades in metros.
- Funding pressure after pandemic ridership shifts **(verify by region)**; efficiency and revenue protection matter.
- Cyber incidents against transport operators driving regulatory pressure.
- Generative AI for control room support, customer information and engineering documentation.

## AI and data use cases with value levers

| Use case | Value lever | IBM building blocks |
| --- | --- | --- |
| Real-time disruption management and passenger information | Faster recovery, fewer complaints, contract performance | IBM Confluent and Flink, Orchestrate agents with operating rules from Content Cortex |
| Demand and ridership forecasting | Right-sized timetables and fleet | watsonx.ai, watsonx.data |
| Predictive maintenance for fleet and infrastructure | Higher availability, lower cost per km | Maximo Application Suite, time-series models |
| Crew and vehicle scheduling optimisation | Cost per vehicle-hour | Decision Optimization alongside scheduling vendors |
| Revenue protection and fare analytics | Less fare evasion, better pricing | Governed ticketing data, masking |
| Energy and charging optimisation | Energy cost, grid limits | Maximo, Envizi, optimisation models |
| Open data products for authorities and app developers | Transparency, compliance | Data Product Hub, watsonx.data intelligence |
| Engineering document intelligence | Faster fault diagnosis, compliance | Content Cortex, retrieval with access controls |
| Port berth and yard optimisation | Productivity, emissions | Decision Optimization, streaming data |

## Reference architecture: real-time network platform

- **Sources:** vehicle location, signalling and SCADA (read-only through OT gateways), fare taps, passenger counters, timetables, maintenance systems, weather, partner operators.
- **Integration:** IBM Confluent for events; remote engines inside the OT network so analytics never connects to safety systems directly; MQ and APIs for business systems; GTFS-RT and SIRI publication.
- **Data:** watsonx.data lakehouse; MDM for stops, vehicles and traveller accounts; governed, masked data products for authorities and open data.
- **AI and decisions:** forecasting, anomaly detection and optimisation, governed in watsonx.governance; Orchestrate agents for controllers with human approval.
- **Assets:** Maximo for fleet and infrastructure, fed by condition data.
- **Security:** IEC 62443 segmentation, Vault, Guardium, Safeguarded Copy.
- See the Transportation reading in this repository's interactive pages.

## IBM plays

1. Real-time network and disruption platform.
2. Maximo-led asset management with predictive maintenance for fleets and infrastructure.
3. Ticketing and ridership data platform with privacy controls and data products.
4. Integration with authorities, partners and suppliers (APIs, events, B2B).
5. OT and IT security and cyber resilience for critical infrastructure.
6. Electrification and sustainability data (Envizi, Maximo, optimisation).
7. Supply chain and logistics with Sterling and IBM Integration.

## Discovery questions

- Which KPIs drive your contract payments or penalties, and how are delays attributed?
- Where is the line between safety-certified systems and systems you can change freely?
- Who owns ticketing, passenger counting and real-time data: you, the authority or a vendor?
- How do you plan maintenance today: time-based, condition-based or predictive?
- What does electrification change in your depots, energy contracts and timetables?
- What open-data obligations do you have, and how are they met?
- Which incident last exposed a data or cyber weakness?

## Glossary

ABT (account-based ticketing), APC, AVL/CAD, CBTC, EEXI/CII, ERTMS/ETCS, GTFS, MDBF, NeTEx, PCS, PSO, PTC, SIRI, TAF/TAP TSI, TMS (traffic management system in rail; transport management system in logistics), TOS, Transmodel.
