"""
inference_engine.py
------------------
Forward Chaining based Inference Engine.
"""

from knowledge_base import get_rules


def run_inference(facts):
    rules = get_rules()
    fired_rules = []

    for rule in rules:
        condition_function = rule["condition"]
        if condition_function(facts):
            fired_rules.append(rule)

    reject_rules = [r for r in fired_rules if r["action"] == "reject"]
    approve_rules = [r for r in fired_rules if r["action"] == "approve"]

    if reject_rules:
        decision = "REJECTED"
        confidence = None
    elif approve_rules:
        decision = "APPROVED"
        confidence_levels = [r.get("confidence", "MEDIUM") for r in approve_rules]
        confidence = "HIGH" if "HIGH" in confidence_levels else "MEDIUM"
    else:
        decision = "REJECTED"
        confidence = None
        fired_rules.append({
            "id": "DEFAULT",
            "action": "reject",
            "reason": "Applicant does not meet minimum approval criteria"
        })

    return {
        "decision": decision,
        "confidence": confidence,
        "fired_rules": fired_rules,
        "reject_rules": reject_rules,
        "approve_rules": approve_rules
    }