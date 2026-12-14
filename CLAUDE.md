# architecture-whiteboard

Owner: Yusuf Horasanli. Personal project, not an official IBM publication. Write everything (code, content, commits, documentation) in English, even when the owner writes in Turkish.

## Standing instruction

Use the `ibm-distinguished-atl` skill (in `.claude/skills/ibm-distinguished-atl/`) for all content, architecture, IBM, competitive and industry work in this repository. Answer as a Distinguished IBM Account Technical Leader and Architect with deep aviation, airports and transportation expertise.

## What this repository is

The site has three tabs in the masthead: **Architecture Whiteboard** (the landing page), **Product Architectures** (`products.html`) and **Design your own** (`designer.html`). It is published with GitHub Pages from `main` (root folder). The whiteboard is built as `index.html` and written again as `customers.html` so older links keep working. Two earlier pages are still built but no longer linked from the site:

- `reference.html`: interactive IBM data and AI reference architecture (unlinked).
- `whiteboarding.html`: the same architecture drawn backwards as a guided whiteboard session (unlinked).
- `products.html` (Product Architectures): every product on the whiteboard, 34 in all (Maximo Application Suite as flagship; watsonx Orchestrate, watsonx.governance, Red Hat OpenShift AI; Business Automation Workflow, ODM, Decision Optimization; IBM Bob, IBM Concert, Ansible Automation Platform, Terraform, Instana, Apptio, Cloudability, Kubecost; IBM Confluent, IBM Cloud Pak for Integration (IBM Integration Software, including API Connect and DataPower), webMethods Hybrid Integration, IBM MQ; watsonx.data, watsonx.data integration, watsonx.data intelligence, Master Data Management, Content Cortex, Envizi; Red Hat OpenShift, IBM Fusion, IBM Storage Scale; HashiCorp Vault, Guardium, Sovereign Core, IBM Verify; IBM z17 and LinuxONE 5, IBM Power11) drawn in eight layers from users and channels down to hardware; every component drills down into its parts, request paths walk through the stack, and a deployment matrix shows who runs each layer per deployment option. Versions follow the latest IBM release catalogs and documentation, each linked as a source. Every whiteboard block's deep dive links to its product architecture, and each product links back to its blocks; the build asserts that every block maps to a product.
- `designer.html` (Design your own): a canvas with the whiteboard's building blocks plus generic customer systems, channels, own parts and notes. Start from a blank canvas (the first choice on the start card, the **Blank canvas** toolbar button, or `designer.html#blank`) or from a customer profile (full architecture or one use case). Every connection is checked against the use case connections (data hops and `ctl` links, built from `cust_content.py`), with the use cases that rely on it; `dz_rules.py` adds what each block relies on (`DEPS`), connections to avoid with the route or connection to draw instead (`AVOID`) and where a block runs when it differs from its products' deployment options (`RUNS`; otherwise derived from Product Architectures). Where it runs (managed cloud, self-managed, in-country), smooth zoom (wheel or pinch at the pointer, Shift + wheel pans, buttons with a zoom level that resets to 100%, keys + − 0 1), full screen (button or F), a guide panel that can be hidden, a review tab, undo, local save, share link and exports (decision record, draw.io, SVG, PNG, design file). Whiteboard use case cards and the board toolbar link into it (`designer.html#uc=<id>`, `#c=<customer>`). Flow tools (start or end, step, decision, loop, merge, parallel split or join, wait, data store, document, group frame) draw process logic: lines out of a decision are labelled Yes and No, and a line back to an earlier step is drawn as a loop back under the steps. Adding a product block (or a product from the end of the list) lays out that product's reference architecture from Product Architectures in a frame on the grid: its boxes in lanes with the numbered links, planes and design decisions; double-clicking a box breaks it down into its parts from the architecture stack (two levels are carried, the rest links to `products.html#<product>/<component>`). The designer reads all of this from `prod_catalog.PRODUCTS`; nothing is copied.
- `index.html` and `customers.html` (Architecture Whiteboard): IBM automation, data and AI architecture aligned to the strategies of four generic customer profiles (Global Port Operator, Network Hub Airline, Growth Hub Airline, Hub Airport Operator), drawn as a step-by-step whiteboard session (strategy sticky notes, then each layer, then pillar traces and use case routes) and styled with the IBM Carbon Design System (White theme tokens, IBM Plex, Carbon buttons, tabs, tiles, tags and progress indicator). Seven IBM layers: AI and agents; automation and decisions; asset operations (Maximo: Manage, Monitor, Health and Predict, Visual Inspection, Maximo AI); integration and events; data and governance; build, operate and FinOps; hybrid platform, storage and security. The AI layer has watsonx Orchestrate, the customer's own AI platform (any model; Red Hat AI optional for in-country serving) and watsonx.governance. Do not add watsonx.ai or name a model family such as Granite on this page: every customer chooses its own models. Selecting any block opens its deep dive; the board has a full-screen mode. **Present** opens a presenter mode for any use case or strategy pillar: a dark full-screen stage where the camera follows each step, data flows along the active link, and large plain captions tell the story (intro card, one frame per step, outcome card; arrow keys, Space, T for technical detail, P for auto-play, Esc to close). A profile's `lead` layer is drawn as its main platform (Maximo for the port operator) and `inuse` marks blocks it runs today. Live: https://yusufihorasanli.github.io/architecture-whiteboard/

The architecture and whiteboard pages offer exactly three industry readings: **Aviation** (an airline; the default), **Airports** and **Transportation** (a public transport operator). Do not reintroduce banking, telecom, government, energy, healthcare or cross-industry readings unless the owner asks.

## Build

Python 3, no extra packages. The HTML files are generated; edit the sources in `src/`, then rebuild the pages and commit the generated HTML with the sources:

```bash
python3 src/build.py
python3 src/whiteboarding/wb2_build.py reference.html "" whiteboarding.html
python3 src/customers/cust_build.py
python3 src/products/prod_build.py
python3 src/designer/dz_build.py
```

The build scripts assert that every node, edge, tour step and regulation reference exists; a failing assert names the bad id.

## Where things live

| File | Holds |
| --- | --- |
| `src/model.py` | Nodes, edges, descriptions, the platform tours shared by every industry (governed agents, model governance, ship a pipeline) and product sources |
| `src/industries.py` | Industry readings: labels, roles and tours (aviation `avdisrupt`, `avpassenger`, `avreliability`; airport `airdisrupt`, `airflow`, `airdocs`; transportation `trdisrupt`, `trdemand`, `trshare`) |
| `src/regs.py` | Regulation cards per industry, linked only to official government or regulator pages |
| `src/samples.py`, `src/screens.py` | Sample payloads and illustrative screens per connection and industry |
| `src/build.py`, `src/tour3.js` | Reference architecture page (`reference.html`) assembly and behaviour |
| `src/whiteboarding/wb_content.py` | Whiteboard steps, industry walks (`aviation`, `airport`, `transportation`), paths, patterns, repositories |
| `src/whiteboarding/wb2_content.py` | Board drawing per step and walk paths (`WALK`) |
| `src/whiteboarding/wb2.js`, `wb2.css`, `wb2_build.py` | Whiteboard behaviour, look and assembly |
| `src/customers/cust_model.py` | Shared layers, IBM building blocks, hero products (`HEROES`) and the whiteboard session stages, with product sources |
| `src/customers/cust_content.py` | Per generic customer profile: strategy pillars, systems (typical), lead layer, blocks in use, use cases, roadmap, coexistence notes. A use case's steps carry only the blocks its data passes through; `fr` maps a step index to the step indices its data comes from (default: the previous step; `[]` starts a second source; used for fan-in and for an agent calling several tools); `svc` lists always-on platform services shown beside the flow, never as steps; `ctl` maps a step index to parallel control links `(from, to, label, story)` such as governance guardrails, approvals or findings sent back, drawn as dashed purple lines from that step on and shown as "In parallel" in the step bar, route list and presenter |
| `src/customers/cust_links.py` | Per use case step: data source, data needed and interface (one entry per step; the build checks the counts) |
| `src/customers/cust_story.py` | Plain-language story per use case for a non-technical audience: an intro and one line per step (the build checks the counts). Shown first; technical detail sits behind a "Technical detail" disclosure. `LABELS` holds a short board label per step (28 characters at most), drawn on the whiteboard line into that step and placed where it overlaps least. `PLABELS` holds a short label per strategy pillar and block (26 characters at most), drawn on the pillar's dotted trace line |
| `src/customers/cust_deep.py` | Technical deep dive per IBM building block: inputs, internal components, outputs, deployment, interfaces, security, sizing notes; drawn as a drill-down diagram; `news` (New in 2026) and `dev` (From IBM Developer and Community: short technical notes, each linked to its developer.ibm.com, community.ibm.com or product documentation page in `PSRC`) |
| `src/customers/cust_build.py`, `cust.js`, `cust.css` | Architecture Whiteboard page assembly, behaviour and look (writes `index.html` and `customers.html`) |
| `src/products/prod_common.py` | The eight layers, layer owners for deployment options, and the `C` (component) and `D` (deployment option) helpers |
| `src/products/prod_maximo.py` | Maximo Application Suite 9.2: every layer, deeper levels (`EXTRA`), deployment options, request paths, sources |
| `src/products/prod_ai.py`, `prod_platform.py`, `prod_ops.py`, `prod_more.py`, `prod_int.py` (Cloud Pak for Integration and Content Cortex) | The other products, each with layers, deployment options, request paths, facts, sources and `wb` (the whiteboard blocks it draws) |
| `src/products/deep_*.py`, `deep_more.py` | Reference-architecture depth per product: `ref` (diagram boxes `N` in six lanes and numbered links `L`), `planes`, `dec` (design decisions), `topo` (deployment topologies with RTO, RPO and sites, `T`), `ha`, `sec` (by security domain), `ints`, `ops`, extra components and traces; `deep_more.py` adds further drill-down levels. Merged in `prod_catalog.py`; `prod_build.py` asserts layout and links |
| `src/products/prod_catalog.py` | All products in page order, product families, `wb` for the first eleven products, and `node_products()` used by both page builds |
| `src/products/prod_build.py`, `prod.js`, `prod.css` | Product Architectures page assembly (asserts unique ids, known sources, an owner per layer, valid trace steps), behaviour and look; reuses the Carbon base of `cust.css` |
| `src/designer/dz_rules.py` | Designer knowledge the use cases do not carry: `DEPS` (need or want), `AVOID` (with route or the connection to draw instead), `RUNS` overrides |
| `src/designer/dz_build.py`, `dz.js`, `dz.css` | Design your own page assembly (asserts every rule names a known block, and that an "instead" connection exists in a use case), behaviour and look; reuses the Carbon base of `cust.css` |
| `.claude/skills/ibm-distinguished-atl/` | The IBM Distinguished ATL skill (also uploaded to the owner's claude.ai account; keep both copies in sync) |

Links between the unlinked pages: whiteboard steps link to `reference.html#trace-<tour>-<step>` and `#reading-<industry>`. When renaming a tour or industry id, update both sides and re-run the browser check below.

## Checking changes

After rebuilding, open both pages in headless Chromium (Playwright is preinstalled in cloud sessions): switch each industry, open each tour, hover a few connections, follow every whiteboard link into the architecture page, and confirm there are no console errors. Check that long labels fit inside their boxes.

## Content rules

- Product claims link to IBM, Red Hat or Confluent sources; regulation cards link only to official government or regulator pages, and are summaries, not legal advice.
- Sample payloads and screens are illustrative and must not look like real client data.
- Keep wording plain and specific; avoid marketing language.
- Never name a real customer anywhere in the repository: pages, sources, comments, sample data, commit messages, branch names, PR titles and descriptions. `customers.html` uses generic profiles; do not add their places, partners, figures or links to their own pages that would identify them. Customer systems are `typical`, to confirm in discovery.
- Use case steps are an end-to-end data flow: only blocks the use case's data passes through. Supporting services (governance, security, identity, secrets, storage, backup, sovereignty, observability, cost) are not steps: draw them as `ctl` parallel links into the block they support, labelled with the capability they add to that use case. Every use case has at least one. `svc` remains for a service with no block to attach to.
- Work that Maximo does natively runs in the Maximo blocks, never in the business automation layer: work order creation and approval (Manage workflow), scheduling maintenance windows (Maximo Scheduler), inspections, stock levels (MRO Inventory Optimization) and purchasing. Business automation (`au_flow`, `au_opt`, `au_odm`) is only for work outside Maximo, such as operations decisions, tail swaps, berth and stand plans, customer cases and readiness gates.
- Equipment data goes straight into Maximo Monitor through its own connectors (Edge Data Collector for OPC UA, MQTT gateways, OSIsoft PI, REST); at container terminals the equipment data follows the TIC 4.0 standard. Do not put IBM Confluent between equipment and Maximo; Confluent is for operational events shared across many systems (vessel, gate, flight, passenger, cargo).
- IBM hero products must appear for every customer profile: watsonx Orchestrate, watsonx.governance, IBM Bob, IBM Concert, Apptio, Cloudability, Kubecost, IBM Fusion and IBM Storage Scale. The build asserts it (`HEROES` in `cust_model.py`).

## Git

- Commit as Yusuf Horasanli. The owner has approved working directly on `main` for this repository when asked; otherwise use a branch.
- Cloud sessions cannot delete remote branches; ask the owner to do it on GitHub.
- The `gh-pages` branch exists from the original project; do not delete it without checking which branch GitHub Pages publishes from.

## History (short)

- Forked from Samet Kilictas's IBM data and AI architecture project; all authorship moved to Yusuf Horasanli.
- Whiteboard and architecture page narrowed to aviation, airports and transportation; the hero story follows an aircraft swap.
- `customers.html` added: one IBM automation, data and AI architecture read through four customer strategies, as a Carbon-styled whiteboard session.
- Recent IBM announcements added to the customer page (Maximo 9.2, agent identity and control, Sovereign Core, Concert and Bob, agent security in watsonx.governance), with a "New in 2026" list in each deep dive.
- Customer page deepened: 26 use cases, link details on every step, a deep dive with drill-down diagram per block, full-screen mode; watsonx.ai removed from that page.
- Maximo became its own layer and the port operator's main platform; the hero products were added for every profile; all customer names were replaced with generic profiles.
- Every use case step got a plain-language story line, shown first in the step bar, route list and line tooltips, with the technical detail secondary; each line on the board also carries a short numbered label saying what it does, and each strategy trace line says what the block does for that pillar.
- The site was reduced to one page, Architecture Whiteboard (the former customer page), at the root URL; the reference architecture moved to `reference.html` and both older pages were unlinked.
- Presenter mode added (camera follows each step, intro and outcome cards, strategy pillars block by block); the active block pulses and three data packets flow along the active link on the normal board.
- Maximo-native steps (work order approval, maintenance scheduling, stock levels and purchase approval, reliability actions) moved from business automation into Maximo Manage, with Maximo Scheduler and MRO Inventory Optimization named.
- Confluent removed from the Maximo paths (crane, engine and baggage system condition): equipment data reaches Maximo Monitor through its own connectors, with TIC 4.0 for terminal equipment.
- IBM integration portfolio reviewed (IBM Integration SaaS and Software, IBM Confluent replacing Event Streams, watsonx.data integration); not yet added to the pages as an application integration layer.
- Deep dives enriched from IBM Developer and Community (Orchestrate ADK, MCP gateway, A2A, Verify and Vault for agents, Maximo integration and the crane digital twin, Iceberg REST, Tableflow, content-aware storage); fixed claims on Maximo Monitor ingestion (MQTT details, the suite's own internal Kafka), Manage interfaces, Maximo AI (no model named) and the real-time context engine.
- Every use case audited as a clean data flow: cross-cutting steps (Kubecost, Apptio, Fusion, Concert, Sovereign Core, Guardium, audit records) moved to an "always on in the background" list, agent tool calls drawn as a star from the agent, and several sources drawn as fan-in.
- API Connect removed as a separate block and product: Cloud Pak for Integration (`in_cp4i`) carries every API step on the whiteboard, and API Connect is a capability inside the Cloud Pak for Integration product architecture.
- Parallel links added: use cases branch and join where components really interact, and governance, approval and feedback links (watsonx.governance guardrails on agents, model fairness and accuracy checks, Concert findings back to Bob) run beside the data flow; "Build an AI agent safely" redesigned around them.
- Every use case shows its supporting services as purple parallel links into the block they support (for example Fusion backing up Maximo history, Storage Scale holding inspection images, Verify signing in customers, Vault keys for agents, Kubecost on an agent's cost); the background list was folded into these links.
- Skill `ibm-distinguished-atl` created with nine IBM, competitive and method references plus three deep industry references.
- Product Architectures tab added (`products.html`): eleven products drawn from the user down to the hardware with drill-down, request paths and deployment ownership; Maximo Application Suite 9.2 is the flagship, with versions from the November 2026 operator catalog.
- Product Architectures extended to every product on the whiteboard (34), including HashiCorp Vault and Terraform, IBM Concert, Bob, Instana, Ansible, the FinOps tools, MQ, API Connect, the data services, Guardium, Verify and Sovereign Core; whiteboard deep dives and product pages link to each other.
- All 34 products checked against official documentation on 4 December 2026: OpenShift AI 3.4, BAW and CP4BA 26.0, ODM 9.6, Ansible Automation Platform 2.7, Bob self-hosted (GA 30 September 2026), Confluent Platform 8.4 (Kafka 4.4), Kubecost 3.3, MQ 10.0.1, API Connect 12.1.1.3, Terraform Enterprise 2.1.2, Sovereign Core 1.2 on Fusion, Verify Identity Access 11.0.2, Power S1112 and others.
- Visual refresh: a Blue 100 shell (masthead, heroes, portfolio band, presenter) with the seven IBM layer colours as one spectrum stripe, layer-tinted bands on the board, sticky-note numbers on strategy pillars, product tiles grouped by family. Repeated content removed: the pillar text under the board on stage 1 (it is in Their strategy), the per-card Strategy theme and Judgement labels (now column headings), the product dropdown (the tiles do the same), the family name on every product tile and a component's version shown twice.
- Cloud Pak for Integration added (16.2.0 LTS and IBM Integration Software 16.2.1: Platform UI, App Connect, API Connect, DataPower, MQ, Event Endpoint Management, Aspera, webMethods) as a product and as a whiteboard block (`in_cp4i`) in the integration layer; Content Cortex rebuilt as a full drill-down (Navigator and Core Agent, Premium agents, engine, MCP and reasoning services, Model Gateway, operators, stores); API Connect 12.1.1.4.
- Upstream project reviewed on 13 December 2026 (its designer, facts and sources page, where-it-runs view, journeys, versions and country rules). Its "Design your own" experience was rebuilt here as the Design your own tab on our blocks and use cases; verified facts brought in: Content Cortex SaaS (GA 15 September 2026) and Tableflow being Confluent Cloud only. Its Middle East and EU country rules were not brought in.
- Product Architectures taken to reference-architecture depth for all 34 products: a lane diagram with numbered data, control, replication and telemetry links, control and data planes, design decisions, deployment topologies with RTO and RPO, HA and DR, security by domain, interfaces and operations, each sourced; about 1,370 components in the drill-down.
- Design your own gained flow tools (decisions, loops, merges, parallel paths, waits, groups) and lays out a product's detailed reference architecture on the grid when its block is added, with drill-down into parts.
