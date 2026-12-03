# Industry: airports

Last reviewed: 2026-12-03. **(verify)** marks lower-confidence items. Regulations differ by state; confirm with the airport's regulator and compliance team.

## Contents
- How airports make money
- Ownership and governance models
- Stakeholders
- Operations domains
- Airport collaborative decision making (A-CDM) and total airport management
- Passenger journey
- Baggage
- Security and border
- Airside and airfield
- Assets, facilities, energy and sustainability
- Data and messaging standards
- Systems landscape and vendors
- Regulation
- Trends shaping 2025–2027
- AI and data use cases with value levers
- Reference architecture: airport operational data platform
- IBM plays
- Discovery questions
- Glossary

## How airports make money

| Revenue stream | Examples | Notes |
| --- | --- | --- |
| Aeronautical | Landing, parking and passenger charges, security charges, PRM charges | Often regulated (price caps, consultation under the EU Airport Charges Directive 2009/12/EC, UK CAA economic regulation at designated airports) |
| Non-aeronautical | Retail, duty free, food and beverage, car parking, car rental, advertising, property, utilities resale | A large share of revenue at many airports and usually higher margin; driven by dwell time and passenger mood |

Key performance measures:

| KPI | Meaning |
| --- | --- |
| Passengers and movements per hour | Throughput against declared capacity |
| Security queue time (for example, share of passengers under 5 or 10 minutes) | Service level and retail dwell time |
| On-time departures and turnaround adherence | Airline satisfaction |
| Stand, gate and check-in utilisation | Asset productivity |
| Baggage mishandling rate, first and last bag delivery | Service quality |
| Minimum connecting time (MCT) and connection success | Hub competitiveness |
| ACI Airport Service Quality (ASQ) score | Passenger satisfaction benchmark |
| Retail spend per departing passenger | Commercial performance |
| Asset availability (baggage system, passenger boarding bridges, lifts and escalators) | Reliability |
| Airport Carbon Accreditation level, energy per passenger | Sustainability |

## Ownership and governance models

Public (state or municipal), corporatised public, public-private partnerships and concessions, and privatised operators. Major groups include VINCI Airports, ADP Group, Aena, Fraport, AviAlliance, Avi and sovereign-owned operators in the Gulf **(verify portfolio details)**. Concession terms shape investment horizons and who owns which systems and data.

## Stakeholders

Airport operator, airlines and alliances, ground handlers, air navigation service provider and tower, border and customs agencies, security screening provider (operator or state), police, fuel suppliers, retail and F&B concessionaires, cargo operators, regulators, and passengers. Most airport data problems are multi-party: the airport rarely owns all the data it needs.

## Operations domains

- **Airport Operations Centre (APOC):** shared situational awareness and coordinated decisions across airport, airlines, handlers, ANSP and border agencies.
- **Resource management:** stand and gate allocation, check-in counters, baggage reclaim belts, buses, staff rostering.
- **Terminal operations:** queues, wayfinding, flight information displays, PRM assistance, cleaning, retail.
- **Landside:** car parks, forecourts, public transport links, rideshare.
- **Ground handling:** turnaround tasks, ground support equipment, SLAs with airlines.
- **Cargo terminals and logistics.**

## A-CDM and total airport management

Airport Collaborative Decision Making (EUROCONTROL, ACI and IATA concept) shares milestone data among partners to improve predictability. Core concepts: 16 milestones from flight plan to take-off, target off-block time (TOBT, owned by the airline or handler), target start-up approval time (TSAT, from the pre-departure sequencer), target take-off time (TTOT), variable taxi times, and departure planning information (DPI) messages exchanged with the EUROCONTROL Network Manager. Total Airport Management extends this to landside and terminal processes through the APOC.

## Passenger journey

Book → travel to airport (landside) → check-in and bag drop (common-use CUPPS and CUSS kiosks, self bag drop, mobile) → security screening → border exit (where applicable) → retail and lounges → boarding (gates, biometrics) → arrival, border entry, reclaim, landside exit. Each step has a queue, a capacity and a data source.

## Baggage

Baggage handling systems (sortation, early bag storage), hold baggage screening (EDS standard 3 in the EU), reconciliation, transfer bags, RFID and bar-code tracking, IATA Resolution 753 (track at key points), baggage messages per IATA Recommended Practice 1745 (BSM, BPM and others). Mishandled baggage drivers: short connections, transfer handling, ticketing errors, loading failures.

## Security and border

- **Screening:** ICAO Annex 17; EU Regulation 2015/1998 detailed measures; CT cabin baggage scanners enabling liquids and laptops to stay in bags (C3 standard), with regulatory changes over time **(verify current rules)**; US TSA programmes.
- **Border:** EU Entry/Exit System (biometric registration of non-EU travellers, started October 2025 with phased rollout) and ETIAS (travel authorisation, planned after EES **(verify start date)**), national e-gates, advance passenger information.
- **Biometrics and digital identity:** IATA One ID, digital travel credentials, biometric boarding; privacy and consent under GDPR and local laws.
- **Cyber and OT security:** airports operate large OT estates (baggage, airfield lighting, building management, fuel). NIS2 covers airports in the EU; US TSA directives; GCAA (UAE) CAR Part VII requires airport operators to protect critical ICT systems and data; Saudi GACA and NCA controls.

## Airside and airfield

Runways and taxiways, airfield ground lighting, advanced surface movement guidance and control (A-SMGCS), stand guidance, apron management, passenger boarding bridges, de-icing, wildlife and foreign-object-debris control, runway condition reporting (ICAO Global Reporting Format), NOTAMs, aerodrome certification (ICAO Annex 14, EASA aerodrome rules). Remote and digital towers are growing at smaller airports.

## Assets, facilities, energy and sustainability

Airports are asset-intensive: baggage systems, bridges, lifts and escalators, HVAC, power and water networks, fire systems, airfield lighting. Typical tools: enterprise asset management (IBM Maximo is widely used in airports), building management systems, digital twins. Sustainability: ACI's net zero 2050 commitment, Airport Carbon Accreditation, electrified ground support equipment, on-site renewables, Scope 3 engagement with airlines and tenants, CSRD reporting for large EU operators.

## Data and messaging standards

| Standard | Use |
| --- | --- |
| AIDX (IATA and ACI) | Flight data exchange between airlines and airports |
| ACRIS (ACI) | Airport semantic model and APIs |
| A-CDM DPI messages | Airport to EUROCONTROL Network Manager |
| IATA RP 1745 | Baggage messages |
| CUPPS (RP 1797) and CUSS | Common-use terminals and kiosks |
| IATA Type B | MVT, LDM and other airline messages received by the airport |
| AIXM, digital NOTAM | Aeronautical information |
| BACnet, Modbus, OPC UA | Building and OT systems |

## Systems landscape and vendors

| Domain | Vendors |
| --- | --- |
| AODB and resource management | SITA, Amadeus (Airport IT), ADB SAFEGATE, INFORM (GroundStar), Ikusi, TAV Technologies **(verify)** |
| Common use and self-service | SITA, Amadeus, Collins Aerospace (ARINC), Materna |
| Biometrics and identity | Idemia, NEC, SITA Smart Path, Vision-Box (Amadeus) **(verify)** |
| Baggage handling | Vanderlande (Toyota Industries), Siemens Logistics, Beumer, Daifuku **(verify)** |
| Security screening | Smiths Detection, Rapiscan, Leidos, Nuctech |
| Airfield and A-SMGCS | ADB SAFEGATE, Saab, Indra, Frequentis, Thales |
| Queue measurement and passenger flow | Xovis, Veovo, others |
| Turnaround monitoring (computer vision) | Assaia, others **(verify)** |
| Parking and access | Skidata, Flowbird, others |
| Assets and facilities | IBM Maximo, SAP, IFS, building management vendors (Siemens, Johnson Controls, Honeywell, Schneider Electric) |
| ERP and commercial | SAP, Oracle |

## Regulation

ICAO Annex 14 (aerodromes), Annex 17 (security), Annex 9 (facilitation); EASA aerodrome rules and Part-IS **(verify)**; EU Regulation 2015/1998; EU Airport Charges Directive; NIS2; GDPR for biometrics and CCTV; accessibility (EU Regulation 1107/2006 places PRM assistance duties on airports); environmental permits and noise rules; national economic regulation; UAE GCAA CAR Part VII; Saudi GACA and NCA ECC; US TSA and FAA Part 139.

## Trends shaping 2025–2027

- Capacity constraints: traffic above 2019 levels in many regions **(verify)** without matching infrastructure.
- APOCs and digital twins for predictive, collaborative operations.
- Biometric end-to-end journeys and border changes (EES, ETIAS).
- CT screening and new detection standards changing security flow.
- Electrification and net zero programmes.
- Computer vision for turnaround and apron safety.
- Commercial digitalisation: pre-order, personalised offers, dwell-time optimisation.
- Cyber resilience as critical infrastructure under NIS2 and national rules.

## AI and data use cases with value levers

| Use case | Value lever | IBM building blocks |
| --- | --- | --- |
| Passenger flow and queue forecasting | Staff the right lanes and counters, protect retail dwell time | watsonx.ai forecasting, watsonx.data |
| Stand and gate allocation optimisation | Fewer remote stands and bus operations, faster recovery | Decision Optimization, Confluent for live state |
| Disruption and weather recovery | Faster coordinated recovery across partners | Confluent, Orchestrate agents for duty managers, Content Cortex for procedures |
| Baggage misconnect prediction | Fewer mishandled bags | Streaming analytics on bag messages |
| Predictive maintenance of baggage systems, bridges, lifts | Higher availability, lower maintenance cost | Maximo Application Suite (Monitor, Health, Predict) |
| Energy optimisation | Cost and carbon reduction | Maximo, Envizi, building data |
| Retail personalisation | Spend per passenger | Governed customer data, consent |
| SOP and regulation assistants | Faster, compliant decisions | Content Cortex, retrieval with access control |
| Turnaround monitoring | Better TOBT accuracy and on-time departures | Vision models plus A-CDM data |

## Reference architecture: airport operational data platform

- **Sources:** AODB, A-CDM, resource management, baggage, queue sensors, CUPPS, security lanes, parking, retail, Maximo, BMS, weather, airline Type B messages.
- **Integration:** IBM MQ and APIs for AODB and partners; IBM Confluent for operational events; watsonx.data integration with remote engines inside the OT network.
- **Data:** watsonx.data lakehouse; MDM for flights, stands and partners; data products shared with airlines and authorities through Data Product Hub; masking of passenger data.
- **AI and decisions:** forecasting and optimisation models; Orchestrate agents for APOC staff; watsonx.governance.
- **Security and resilience:** OT segmentation, Vault, Guardium, Safeguarded Copy, quantum-safe planning.
- See the Airports reading in this repository's interactive pages.

## IBM plays

1. APOC data platform and AI-assisted decision support.
2. Maximo for airport asset and facility management, with predictive maintenance.
3. Passenger flow forecasting and resource optimisation.
4. Integration and data sharing with airlines and authorities (APIs, events, data products).
5. Cyber and OT resilience for critical infrastructure.
6. Sustainability data (Envizi) and energy optimisation.

## Discovery questions

- Which decisions does the APOC make, and which data does it lack in real time?
- What is the declared capacity, and where is the binding constraint (runway, stands, security, border, baggage)?
- Which systems belong to airlines, handlers or the state, and what data can you get from them?
- What are your baggage mishandling and asset availability figures, and their main causes?
- How do you staff security lanes today, and how far ahead?
- How are OT systems segmented from IT, and how are they monitored?
- What do biometric and border changes require of your data and privacy controls?

## Glossary

A-CDM, ACRIS, AIDX, AODB, APOC, ASQ, BHS, CUPPS, CUSS, DPI, EDS, EES, ETIAS, MCT, PBB (passenger boarding bridge), PRM, TOBT, TSAT, TTOT, Total Airport Management.
