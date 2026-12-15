# How watsonx.data intelligence, watsonx.data integration and watsonx.data work together

An interactive architecture page. It shows how data moves through watsonx.data integration, IBM Confluent and IBM Master Data Management into the watsonx.data lakehouse, how watsonx.data intelligence governs it, and how watsonx.governance, watsonx Orchestrate, Red Hat OpenShift AI, IBM Content Cortex, HashiCorp Vault, IBM Bob and IBM Concert Secure Coder fit around it.

Live pages:
- Architecture: https://yusufihorasanli.github.io/architecture-whiteboard/
- Whiteboarding: https://yusufihorasanli.github.io/architecture-whiteboard/whiteboarding.html
- Product Architectures: https://yusufihorasanli.github.io/architecture-whiteboard/products.html
- Design your own: https://yusufihorasanli.github.io/architecture-whiteboard/designer.html
- AI Operating Model: https://yusufihorasanli.github.io/architecture-whiteboard/aiom.html

## Product Architectures

`products.html` draws every product used on the Architecture Whiteboard (35, from Maximo, watsonx and Red Hat to HashiCorp, Concert, Instana and the FinOps tools) as a stack of eight layers, from users and channels down to hardware. Select any component to drill into what it is made of (up to four levels for Maximo Application Suite 9.2, down to operators, pods, server bundles and data stores), follow a request through the stack, and compare deployment options (IBM SaaS, managed, customer-managed on AWS, Azure or IBM Cloud, on premises, IBM Z and Power) with who runs each layer. Rebuild with `python3 src/products/prod_build.py`; the content is in `src/products/prod_maximo.py`, `prod_ai.py`, `prod_platform.py`, `prod_ops.py`, `prod_more.py` and `prod_int.py`; `prod_catalog.py` lists them and maps each whiteboard block to its product.

## Design your own

`designer.html` is a canvas with the Architecture Whiteboard's building blocks. Add blocks, or start from a customer profile's full architecture or one of its use cases, and connect them. Every connection is checked against the connections the use cases make: the guide says what it carries and which use cases rely on it, flags connections to avoid (such as IBM Confluent between equipment and Maximo Monitor) with the route to use instead, and lists what each block relies on. **Where it runs** (managed cloud, self-managed, in-country) marks blocks that are managed cloud only, using the deployment options on Product Architectures. The review tab lists what the design still needs. Designs stay in the browser; export to a decision record (Markdown), draw.io, SVG, PNG or a design file, or share the whole design as a link. Rebuild with `python3 src/designer/dz_build.py`; the extra knowledge (dependencies, connections to avoid, where a block runs) is in `src/designer/dz_rules.py`. The idea follows the "Design your own" page of the upstream project, rebuilt on this site's blocks, use cases and design.

## What you can do on the page

- Hover or tap any part for what it does and what it connects to.
- Hover or tap a connection for an illustrative screen and a sample payload of what flows through it.
- Pick a use case and follow its guided tour step by step.
- Switch the industry reading: aviation, airports or transportation. The architecture stays the same; labels, roles, tours, samples and regulations change.
- Open a regulation card to highlight the parts of the architecture it affects.

## Architecture whiteboarding

`whiteboarding.html` draws the same architecture backwards, starting from the people and systems that use data:

1. **Work back:** eight decisions from consumers to sources, each with options, when to choose them, the IBM product, the mistake to avoid and a question to ask the room.
2. **Add trust:** data intelligence, security, AI governance, build with IBM Bob, and where to run.
3. **Walk forward:** one record crosses the board end to end, in each industry reading: aviation, airports and transportation.
4. **Choose a path:** start small, start big, modernize an existing estate, or sovereign and regulated, each with its first 90 days.

The board uses the same containers as the architecture, with Red Hat OpenShift AI and the OpenShift infrastructure layer added. Numbered pins open a decision guide that compares the options and what each one leads to, and **Present full screen** steps through it with the arrow keys.

It also holds an integration pattern catalogue, a repository chooser and a guide for running it as a live session. Each step links into the matching tour on the architecture page.

## Sources

Product claims link to IBM, Red Hat and Confluent pages. Regulation cards link only to official government and regulator pages for the UAE and Saudi Arabia. Both lists are at the bottom of the page.

The regulation cards are summaries to guide architecture decisions, not legal advice. Screens and payloads on connections are illustrative, drawn for this page, and not captured from a product.

## Rebuild

The page is one self-contained `index.html`, generated with Python 3 and no extra packages:

```
python3 src/build.py
```

| File | Holds |
| --- | --- |
| `src/model.py` | Parts, connections, descriptions, platform tours shared by every industry, and product sources |
| `src/industries.py` | Industry labels, roles and tours |
| `src/regs.py` | Regulation cards and their official sources |
| `src/samples.py` | Sample payloads per connection and industry |
| `src/screens.py` | Illustrative screens per connection |
| `src/tour3.js` | Page behaviour: hover, pan and zoom, tours, industry switch |
| `src/build.py` | Assembles `index.html` |
| `src/whiteboarding/wb_content.py` | Whiteboarding step text, industry walks, paths, patterns, repositories and sources |
| `src/whiteboarding/wb2_model.py` | The whiteboard board: the architecture's containers plus OpenShift AI and the OpenShift infrastructure layer |
| `src/whiteboarding/wb2_content.py` | What each step draws, its decision pin, pointers and decision guide |
| `src/whiteboarding/wb2.css`, `wb2.js` | Whiteboard look and behaviour: drawing, camera, decision guides, present mode |
| `src/whiteboarding/wb2_build.py` | Assembles `whiteboarding.html`: `python3 src/whiteboarding/wb2_build.py index.html "" whiteboarding.html` |

Personal project by Yusuf Horasanli. Not an official IBM publication.

## AI Operating Model

`aiom.html` draws IBM's AI Operating Model around the agents a company already runs. The customer's agent platforms sit in the centre, inside the watsonx Orchestrate agentic control plane; trust, build, models, data and context, action and integration, operations and economics, and the hybrid foundation sit around them. Select any box for the gap it fills, what it does, its interfaces, status and sources; select a platform to see how IBM connects to it; walk a request for aviation, airports or transportation. Rebuild with `python3 src/aiom/aiom_build.py`; content is in `src/aiom/aiom_content.py`.
