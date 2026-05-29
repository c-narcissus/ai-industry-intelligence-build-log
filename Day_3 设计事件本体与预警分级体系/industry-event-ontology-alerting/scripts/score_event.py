#!/usr/bin/env python3
"""Score an intelligence event using the Day3 severity formula.

Usage:
  python score_event.py event.json

The input JSON should contain either:
  - scores: dict with all dimension values 0-100, or
  - top-level dimension fields.
"""
import json, sys
from pathlib import Path

WEIGHTS = {
    "market_or_capacity_impact": 0.22,
    "supply_chain_centrality": 0.18,
    "event_type_base_risk": 0.16,
    "entity_importance": 0.12,
    "source_confidence": 0.10,
    "novelty": 0.08,
    "time_urgency": 0.08,
    "public_verifiability": 0.06,
}
CONF_WEIGHTS = {
    "source_confidence": 0.35,
    "source_independence": 0.20,
    "evidence_specificity": 0.15,
    "public_verifiability": 0.15,
    "historical_source_accuracy": 0.10,
    "recency": 0.05,
}

def level(score):
    if score >= 85: return "S0"
    if score >= 70: return "S1"
    if score >= 45: return "S2"
    return "S3"

def confidence_label(score):
    if score >= 80: return "High"
    if score >= 55: return "Medium"
    return "Low"

def weighted(scores, weights):
    missing = [k for k in weights if k not in scores]
    if missing:
        raise SystemExit(f"Missing score fields: {missing}")
    return round(sum(float(scores[k]) * w for k, w in weights.items()), 2)

def apply_caps(event, severity):
    reasons=[]
    source_tier = " ".join(str(x.get("source_tier", "")) for x in event.get("source_refs", []))
    status = event.get("status", "")
    if "social" in source_tier and status not in {"confirmed", "verified"} and severity in {"S0", "S1"}:
        reasons.append("social/unverified cap applied: max S2")
        severity = "S2"
    if "paid" in source_tier and event.get("public_verifiability", "") in {"paid_only", "private"} and severity == "S0":
        reasons.append("paid-only cap applied: max S1")
        severity = "S1"
    return severity, reasons

def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    event = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    scores = event.get("scores", event)
    severity_score = weighted(scores, WEIGHTS)
    sev = level(severity_score)
    sev, cap_reasons = apply_caps(event, sev)
    conf_scores = {
        "source_confidence": scores.get("source_confidence", 50),
        "source_independence": scores.get("source_independence", 50),
        "evidence_specificity": scores.get("evidence_specificity", 50),
        "public_verifiability": scores.get("public_verifiability", 50),
        "historical_source_accuracy": scores.get("historical_source_accuracy", 50),
        "recency": scores.get("recency", 70),
    }
    confidence_score = weighted(conf_scores, CONF_WEIGHTS)
    out = {
        "event_id": event.get("event_id"),
        "severity_score": severity_score,
        "severity": sev,
        "confidence_score": confidence_score,
        "confidence": confidence_label(confidence_score),
        "cap_reasons": cap_reasons,
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
