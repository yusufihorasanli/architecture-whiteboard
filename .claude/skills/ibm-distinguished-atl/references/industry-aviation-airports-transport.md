# Industry: aviation, airports and transportation

Last reviewed: 2026-12-03. Vendor ownership and product names in these markets change; **(verify)** marks lower-confidence items. Regulations vary by country: confirm with the client's compliance team.

## Airlines

**Core systems and typical vendors**

| Domain | Typical systems | Vendors |
| --- | --- | --- |
| Passenger service (reservations, inventory, departure control) | PSS, DCS | Amadeus Altéa, Sabre SabreSonic, Navitaire (Amadeus) for low-cost carriers |
| Distribution and retailing | NDC, offers and orders, revenue management | IATA NDC and ONE Order standards; Amadeus, Sabre, PROS, Accelya, Datalex, OpenJaw (IBS) |
| Loyalty | Frequent flyer | Comarch, IBS, Collinson, in-house |
| Flight operations and ops control | Scheduling, flight planning, crew management, movement control | Lufthansa Systems (NetLine, Lido), Jeppesen (sold by Boeing to Thoma Bravo, 2025 **(verify)**), Sabre, IBS iFlight, CAE (crew) |
| Maintenance, repair and overhaul | Aircraft maintenance and engineering | Swiss AviationSoftware AMOS, TRAX, IFS (Maintenix), Ramco, Boeing and Airbus digital services, IBM Maximo for aviation **(verify)** |
| Aircraft data | ACARS, aircraft health monitoring, flight data monitoring | SITA, Collins Aerospace (ARINC), Airbus Skywise, Boeing AnalytX **(verify)** |
| Cargo | Cargo management | IBS iCargo, CHAMP, Accelya |
| Finance | Revenue accounting, ERP | Accelya, SAP, Oracle |

**IBM plays**
- Disruption management: events from aircraft and operations into IBM Confluent, Flink detection, agents in Orchestrate proposing swaps and rebookings with human approval.
- Customer data: MDM for one passenger across PSS, loyalty and DCS; watsonx.data for a governed passenger and operations lakehouse.
- Maintenance: Maximo with predictive maintenance on aircraft health data; Content Cortex for manuals, MEL and tech logs read by agents.
- Integration: MQ (heavily used in airline messaging and DCS integration), API Connect and webMethods for NDC APIs, B2B for partners.
- Platform: Z and Power where core systems or ERP run on them; OpenShift for modern services; cyber resilience.
- AI governance for customer-facing assistants and pricing models.

## Airports

| Domain | Systems | Vendors |
| --- | --- | --- |
| Operations | Airport Operational Database (AODB), resource management (stands, gates, belts), A-CDM | SITA, Amadeus Airport IT, ADB SAFEGATE, INFORM, Ikusi **(verify)** |
| Passenger processing | Common use (CUPPS), self-service, biometrics, flight information displays | SITA, Amadeus, Collins Aerospace (ARINC), Materna, Idemia, NEC, Vision-Box |
| Baggage | Baggage handling and reconciliation | Vanderlande, Siemens Logistics, Beumer, SITA BagJourney |
| Security | Screening, access control, video | Smiths Detection, Rapiscan, Genetec, Milestone |
| Commercial | Retail, parking, property | |
| Assets and facilities | Maintenance, building management | IBM Maximo, SAP, IFS |

Standards: A-CDM (EUROCONTROL), AIDX (IATA flight data), ACRIS (ACI data standard), IATA Resolution 753 (baggage tracking), One ID (biometric journey).

**IBM plays:** operational data platform (events from AODB, A-CDM, baggage, queues), predictive passenger flow, stand and gate optimisation (Decision Optimization), Maximo for assets, agents for duty managers, sustainability reporting (Envizi), cyber resilience for critical infrastructure.

## Transportation (rail, public transport, roads, logistics)

| Domain | Systems | Vendors |
| --- | --- | --- |
| Rail traffic management and signalling | TMS, ETCS/ERTMS, CBTC, interlocking | Siemens Mobility, Alstom, Hitachi Rail (with Thales GTS, 2024), Wabtec, Indra |
| Public transport operations | CAD/AVL, scheduling, passenger information | Trapeze (Modaxo), INIT, GIRO (HASTUS), Optibus, Swiftly |
| Ticketing and fare collection | Account-based ticketing, open payments | Cubic, Conduent, Masabi, Littlepay, Vix |
| Assets | Fleet and infrastructure maintenance | IBM Maximo, SAP, IFS, Bentley, Trimble |
| Logistics | TMS and WMS | SAP, Oracle, Blue Yonder, Manhattan, Descartes |

Standards: GTFS and GTFS-Realtime, SIRI, NeTEx, TAP/TSI and TAF/TSI (EU rail), DATEX II (roads).

**IBM plays:** real-time network state with IBM Confluent; ridership and demand forecasting on watsonx; Maximo for rolling stock and infrastructure with condition monitoring; open data products with masking (watsonx.data intelligence); operational technology integration through remote engines without touching signalling directly; OT and IT security.

## Regulation and standards to know (confirm locally)

- **Aviation safety and security:** ICAO Annexes (Annex 17 security), EASA (including Part-IS information security), FAA, GCAA (UAE) civil aviation cybersecurity guidelines and CAR Part VII, GACA (Saudi Arabia), TSA security directives (United States).
- **Passenger data:** API and PNR transfer rules (for example UAE NAIC requirements under Federal Decree-Law No. 1 of 2013), GDPR and local privacy laws.
- **Critical infrastructure and resilience:** NIS2 (EU transport sectors), UAE critical information infrastructure policy, Saudi NCA Essential Cybersecurity Controls.
- **AI:** EU AI Act obligations for high-risk uses (for example certain biometric and critical infrastructure uses), national AI authorities and guidelines.
- **Accessibility and passenger rights** where digital channels are involved.

## Questions to ask an aviation or transport client

- What does a disruption cost per hour, and how fast is recovery decided today?
- Which systems are vendor-hosted (SaaS) and which do you run? Where do you hold data rights?
- Where do events originate (aircraft, AODB, vehicles, signalling) and who owns them?
- What operational technology must stay isolated?
- Which regulator would ask about an AI-assisted decision, and what evidence would they need?
