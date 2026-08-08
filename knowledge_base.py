"""
knowledge_base.py
------------------
Ye file bank ke saare RULES store karti hai (Expert System ka "Knowledge Base").
Har rule ek dictionary hai jisme:
- id: rule ka naam
- condition: ek function jo True/False return karta hai (fact-base check karke)
- action: "approve" ya "reject"
- reason: agar reject/approve hua to kya reason dikhana hai
- priority: agar multiple rules fire ho, konsa pehle chalega (reject rules ko high priority)
"""

# ---------------------------------------------------
# RULE DEFINITIONS
# ---------------------------------------------------
# Har rule ek function hai jo 'facts' dictionary leta hai
# aur True/False return karta hai (condition match hui ya nahi)

def rule_1(facts):
    """Excellent credit score + good income -> High confidence approval"""
    return facts["credit_score"] >= 750 and facts["income"] >= 50000

def rule_2(facts):
    """Poor credit score -> Reject"""
    return facts["credit_score"] < 600

def rule_3(facts):
    """High existing debt burden -> Reject"""
    if facts["income"] == 0:
        return False
    emi_ratio = facts["existing_emi"] / facts["income"]
    return emi_ratio > 0.5

def rule_4(facts):
    """Unemployed -> Reject"""
    return facts["employment_type"].lower() == "unemployed"

def rule_5(facts):
    """Age not in eligible range -> Reject"""
    return facts["age"] < 21 or facts["age"] > 60

def rule_6(facts):
    """Medium credit score + decent income -> Medium confidence approval"""
    return 600 <= facts["credit_score"] < 750 and facts["income"] >= 30000

def rule_7(facts):
    """Loan amount too high relative to annual income -> Reject"""
    annual_income = facts["income"] * 12
    if annual_income == 0:
        return False
    return facts["loan_amount"] > 5 * annual_income


# ---------------------------------------------------
# KNOWLEDGE BASE (Rule List)
# ---------------------------------------------------
# priority: 1 = highest (reject rules pehle check honge)
#           2 = lower (approve rules baad mein check honge)

RULES = [
    {
        "id": "R2",
        "condition": rule_2,
        "action": "reject",
        "reason": "Poor credit history (credit score is below 600)",
        "priority": 1
    },
    {
        "id": "R3",
        "condition": rule_3,
        "action": "reject",
        "reason": "High existing debt burden (EMI exceeds 50% of income)",
        "priority": 1
    },
    {
        "id": "R4",
        "condition": rule_4,
        "action": "reject",
        "reason": "Applicant is unemployed (no stable income)",
        "priority": 1
    },
    {
        "id": "R5",
        "condition": rule_5,
        "action": "reject",
        "reason": "Age not in eligible range (must be between 21 and 60)",
        "priority": 1
    },
    {
        "id": "R7",
        "condition": rule_7,
        "action": "reject",
        "reason": "Loan amount too high relative to annual income",
        "priority": 1
    },
    {
        "id": "R1",
        "condition": rule_1,
        "action": "approve",
        "reason": "Excellent credit score and sufficient income",
        "confidence": "HIGH",
        "priority": 2
    },
    {
        "id": "R6",
        "condition": rule_6,
        "action": "approve",
        "reason": "Decent credit score and acceptable income level",
        "confidence": "MEDIUM",
        "priority": 2
    },
]


def get_rules():
    # Saari rules return karta hai (sorted by priority - reject rules pehle)
    return sorted(RULES, key=lambda r: r["priority"])