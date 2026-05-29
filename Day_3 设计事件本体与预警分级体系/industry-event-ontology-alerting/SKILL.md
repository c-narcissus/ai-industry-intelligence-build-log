---
name: industry-event-ontology-alerting
description: Reusable industry intelligence skill for designing event ontologies, S0-S3 alert levels, source accessibility matrices, public-source-first evidence rules, and GraphRAG-ready knowledge graph seeds for any industry. Use for market intelligence, supply chain risk, policy monitoring, competitive intelligence, and analyst report automation.
---

# Industry Event Ontology & Alerting Skill

## When to use

Use this skill for any industry intelligence system where you need to:

- Build an event ontology.
- Classify news, filings, policies, social weak signals, price changes, supply disruptions, financial results, or technology updates.
- Design S0-S3 warning levels.
- Prefer public/open sources and reduce paid-data dependency.
- Create a GraphRAG-ready metadata schema or seed knowledge graph.
- Convert research workflow into repeatable agent instructions.

## Universal model

Every event is a structured object:

```text
Event = Facts + Entities + Source/Evidence + EventType + ImpactPath + Severity + Confidence + VerificationPlan
```

Keep these separate:

- Severity = potential impact and urgency.
- Confidence = evidence quality and verifiability.
- Accessibility = how hard/costly it is to obtain reliable information.

## Universal event taxonomy template

Start with these 12 cross-industry classes and rename as needed:

1. market_demand
2. supply_capacity
3. price_inventory
4. technology_product_roadmap
5. financial_operation
6. policy_legal_regulation
7. geopolitical_trade
8. natural_operational_risk
9. investment_ma_financing
10. sentiment_social_weak_signal
11. talent_organization
12. security_compliance

Add industry-specific subtypes only after mapping core value-chain nodes.

## Universal scoring formula

```text
severity_score =
0.22*market_or_capacity_impact
+ 0.18*value_chain_centrality
+ 0.16*event_type_base_risk
+ 0.12*entity_importance
+ 0.10*source_confidence
+ 0.08*novelty
+ 0.08*time_urgency
+ 0.06*public_verifiability
```

Thresholds:

- S0 >= 85: crisis, systemic risk, hard regulatory change, or critical supply interruption.
- S1 70-84: important event requiring rapid brief.
- S2 45-69: daily intelligence item.
- S3 < 45: background, weak signal, or knowledge base update.

Confidence should be scored separately:

```text
confidence_score =
0.35*source_confidence
+ 0.20*source_independence
+ 0.15*evidence_specificity
+ 0.15*public_verifiability
+ 0.10*historical_source_accuracy
+ 0.05*recency
```

## Source policy

Use this source hierarchy:

1. Official/regulatory/filings.
2. Company primary sources.
3. Industry associations and statistical agencies.
4. Reputable news and professional media.
5. Specialist industry media.
6. Social, hiring, forums, community weak signals.
7. Paid/private sources.

Rules:

- Public official source can confirm facts.
- Paid source can improve depth but should not be the only basis for high-confidence public reporting.
- Social-only events should be capped at S2 unless verified.
- Single low-reliability source should be capped at S3.
- S0/S1 always require human review unless the user explicitly requests draft-only automation.

## Knowledge graph / GraphRAG schema

Minimum node types:

- Organization
- Product/Technology
- ValueChainNode
- Geography
- MarketIndicator
- PolicyInstrument
- Source
- Evidence
- Event
- Alert

Minimum edge types:

- MENTIONS
- ASSERTS
- INVOLVES
- AFFECTS
- DEPENDS_ON
- SUPPLIES_TO / SELLS_TO / COMPETES_WITH
- HAS_SOURCE
- TRIGGERS_ALERT
- VALIDATED_BY
- CONTRADICTS
- NEXT_CHECKPOINT

Build in this order:

1. Value-chain ontology.
2. Core entity watchlist.
3. Source registry.
4. Event taxonomy.
5. Seed graph.
6. Historical event corpus.
7. GraphRAG retrieval and evaluation.

## Output format

Always provide:

- Event JSON.
- Severity rationale.
- Confidence rationale.
- Information accessibility.
- Public verification path.
- Next checkpoints.
- Human-readable analyst summary.

## Quality bar

- Traceable facts.
- Explicit uncertainty.
- No automated trading/investment instructions.
- No unverified rumor escalation.
- Reusable schema over one-off prose.
