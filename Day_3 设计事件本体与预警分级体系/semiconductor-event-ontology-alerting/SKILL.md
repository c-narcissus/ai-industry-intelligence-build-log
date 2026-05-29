---
name: semiconductor-event-ontology-alerting
description: Build and operate a semiconductor industry intelligence event ontology, S0-S3 alert grading system, public-source-first evidence workflow, and GraphRAG-ready seed knowledge graph. Use when classifying semiconductor news, policy, company filings, prices, capacity, technology roadmap, supply chain, or social weak-signal events.
---

# Semiconductor Event Ontology & Alerting Skill

## When to use

Use this skill when the task involves semiconductor/chip industry intelligence, including:

- Designing or updating event ontology for semiconductor intelligence.
- Classifying raw articles, filings, policies, earnings transcripts, social posts, or source registry entries.
- Assigning S0/S1/S2/S3 alert levels.
- Explaining impact paths across AI chips, HBM, DRAM/NAND, CoWoS, foundry, equipment, materials, EDA/IP, policy and China localization.
- Building or extending a local knowledge graph / GraphRAG dataset for semiconductor monitoring.

Do not use this skill to produce direct investment advice or trading instructions.

## Required inputs

At minimum, ask for or infer:

- Raw item: title, text, URL, source, timestamp, language.
- Source registry record: source_type, reliability_score, latency_score, cost, access_method.
- Target output: alert JSON, brief, daily note, ontology update, or graph update.

## Core workflow

1. Normalize the source.
   - Map to source tier: official_regulatory, company_ir_exchange, industry_association, tier1_news, professional_media, chinese_industry_media, social_weak_signal, paid_research.
   - Mark access: Easy, Medium, Hard, PaidOnly, or Private.
   - Prefer public official sources. Use paid sources only as enhancement or cross-check.

2. Extract facts and claims separately.
   - Facts must have evidence_id and citation.
   - Claims must be tagged as inference, market_interpretation, scenario, or rumor.

3. Classify event.
   - Use `references/event_ontology.yaml` if present.
   - Event types: market_demand, supply_capacity, price_inventory, technology_roadmap, financial_operation, policy_legal, geopolitical_trade, natural_operational_risk, investment_ma_financing, sentiment_social, talent_org, security_compliance.

4. Map entities and segments.
   - Entities: companies, government agencies, products, technologies, market indicators, regions.
   - Segments: AI accelerator, EDA/IP, foundry, memory/HBM, advanced packaging/CoWoS, substrate, equipment, lithography, materials, OSAT, policy overlay.

5. Score severity and confidence separately.
   - Severity formula:
     `0.22*market_or_capacity_impact + 0.18*supply_chain_centrality + 0.16*event_type_base_risk + 0.12*entity_importance + 0.10*source_confidence + 0.08*novelty + 0.08*time_urgency + 0.06*public_verifiability`
   - S0 >= 85, S1 70-84, S2 45-69, S3 < 45.
   - Confidence formula:
     `0.35*source_confidence + 0.20*source_independence + 0.15*evidence_specificity + 0.15*public_verifiability + 0.10*historical_source_accuracy + 0.05*recency`.

6. Apply hard gates and caps.
   - Official final export controls/entity lists/sanctions affecting AI chips, advanced equipment, critical materials, or core companies: minimum S1; immediate shipment/market access change can be S0.
   - Confirmed production interruption at core fab/memory/advanced packaging/material facility: minimum S1; global bottleneck impact can be S0.
   - Social/anonymous/unverified source: maximum S2 until official or at least two reliable sources verify.
   - Paid-only source without public cross-check: maximum S1 and mark “needs public verification”.
   - Single low-reliability source: maximum S3.

7. Generate impact paths.
   - Always include direct impact.
   - For S0/S1, include at least one second-order impact and two next checkpoints.
   - Use the pattern: fact -> mechanism -> affected nodes -> beneficiaries/losers -> time horizon -> verification signal.

8. Output strict JSON and a human-readable summary.

## Output JSON schema

```json
{
  "event_id": "",
  "timestamp_utc": "",
  "title": "",
  "event_type": "",
  "subtype": "",
  "entities": [],
  "segments": [],
  "facts": [],
  "claims": [],
  "source_refs": [],
  "impact_paths": [],
  "scores": {},
  "severity_score": 0,
  "severity": "S0/S1/S2/S3",
  "confidence_score": 0,
  "confidence": "High/Medium/Low",
  "information_access": "Easy/Medium/Hard/PaidOnly/Private",
  "public_verifiability": "",
  "next_checkpoints": [],
  "citations": [],
  "status": "confirmed/preliminary/weak_signal/needs_crosscheck"
}
```

## Quality bar

- No fact without citation.
- No S0/S1 without impact path and verification checkpoints.
- No social-only S0.
- No paid-only unqualified conclusion.
- Separate what happened from what it means.
- Mark uncertainty clearly.
