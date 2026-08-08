"""
explanation.py
------------------
Ye Expert System ki EXPLANATION FACILITY hai.
Inference engine ka raw output leta hai aur user-friendly,
readable reasoning message banata hai.

Real banks bhi customer ko sirf "approved/rejected" nahi batate,
saath mein REASON bhi dete hain - yehi cheez isse "Expert System" banati hai.
"""


def generate_explanation(inference_result):
    """
    Input: inference_engine.py ka output (dictionary)
    Output: dictionary with:
        - summary: ek line mein decision
        - detailed_reasons: list of reasons (bullet points)
        - rule_trace: konsa rule kis order mein fire hua (technical detail)
    """

    decision = inference_result["decision"]
    fired_rules = inference_result["fired_rules"]
    confidence = inference_result["confidence"]

    detailed_reasons = []
    rule_trace = []

    for rule in fired_rules:
        detailed_reasons.append(rule["reason"])
        rule_trace.append(f"{rule['id']} fired → {rule['action'].upper()} ({rule['reason']})")

    # ---------------------------------------------------
    # Summary message banate hain decision ke hisaab se
    # ---------------------------------------------------
    if decision == "APPROVED":
        summary = f"✅ Loan APPROVED with {confidence} confidence."
    else:
        summary = "❌ Loan REJECTED."

    return {
        "summary": summary,
        "detailed_reasons": detailed_reasons,
        "rule_trace": rule_trace,
        "decision": decision,
        "confidence": confidence
    }


def format_explanation_text(explanation):
    """
    Explanation ko ek readable multi-line string mein convert karta hai.
    Ye direct print karne ya UI mein dikhane ke liye use hoga.
    """
    lines = []
    lines.append(explanation["summary"])
    lines.append("")
    lines.append("Reasons:")

    for i, reason in enumerate(explanation["detailed_reasons"], start=1):
        lines.append(f"  {i}. {reason}")

    lines.append("")
    lines.append("Rule Trace (for technical reference):")
    for trace in explanation["rule_trace"]:
        lines.append(f"  → {trace}")

    return "\n".join(lines)