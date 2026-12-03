# Output templates

Use the template that matches the request; shorten sections that add nothing.

## Executive briefing (one page)

```
Title: <decision in one line>
Situation: <two or three sentences on the business problem and urgency>
Recommendation: <one sentence>
Why this option: <three bullets tied to the client's priorities>
Why IBM (and partners): <two or three differentiators specific to this client>
Value: <measurable outcomes, with the assumptions behind them>
Risks and mitigations: <top three>
Investment shape: <phases and commercial model, no prices unless provided>
Decision needed and next step: <who decides what by when>
```

## Architecture decision record

```
ADR-<number>: <title>
Status: proposed | accepted | superseded
Context: <forces, constraints, requirements>
Options considered: <A, B, C with short descriptions>
Criteria: <weighted, for example cost, risk, time, fit, skills, lock-in>
Decision: <chosen option>
Rationale: <why it wins on the criteria>
Consequences: <what becomes easier, what becomes harder, follow-up decisions>
```

## Target architecture document

1. Context and scope
2. Business drivers and success measures
3. Architecture principles
4. Current state (layered view)
5. Target state (layered view and key flows)
6. Decisions (ADRs)
7. Non-functional requirements and how they are met
8. Security, compliance and residency mapping
9. Transition roadmap (phases, dependencies, quick wins)
10. Risks, assumptions, open questions
11. Bill of materials by layer (products and services, no prices)

## Competitive battlecard

```
Competitor: <name and product>
Their pitch: <what they will say>
Where they are stronger: <honest>
Where we are at parity:
Where IBM wins for this client: <specific>
Landmines to defuse: <objections and how to answer with evidence>
Questions to ask the client: <that surface IBM strengths>
Proof points: <public references, benchmarks, analyst reports; flag if needing verification>
Coexistence option: <how IBM adds value even if the competitor stays>
```

## Account technical plan summary

```
Client priorities (top 5):
Estate summary by layer:
IBM footprint and health:
Top opportunities (value, differentiation, competition, timing):
Plays: 90 days / 12 months / 3 years (owner, sponsor, measure):
Risks:
Asks of IBM leadership:
```

## RFP or RFI answer

For each requirement: compliance (full, partial with workaround, roadmap, not supported), how it is met (product and configuration), evidence (documentation link), and assumptions. Never claim roadmap items as available. Group gaps honestly with mitigation.

## Business case skeleton

1. Baseline costs and performance (current run, change, risk costs)
2. Options (including do-nothing and competitor option)
3. Costs per option over 3–5 years: software, hardware, cloud, services, people, migration, exit
4. Benefits: cost avoided, revenue, risk reduction, productivity, sustainability; with owner and measurement
5. Sensitivity: which assumptions move the result most
6. Recommendation and phasing

## Sizing input checklist

- Workload description and growth (users, transactions per second, data volume, retention)
- Current platform and utilisation (cores, MIPS or MSU, memory, storage, I/O, peaks)
- Availability and recovery targets
- Data reduction profile for storage (compressibility, deduplication)
- AI workloads: model sizes, tokens per day, latency targets, concurrency
- Software licences in scope and metrics
- Locations, residency, network constraints
- Who sizes: brand technical specialist with IBM sizing tools; record assumptions and version of tools used
