"""
risk_scoring.py
------------------
Bayes' Theorem use karke APPROVAL PROBABILITY (%) calculate karta hai.
"""


def calculate_credit_score_probability(credit_score):
    normalized = (credit_score - 300) / (900 - 300)
    normalized = max(0, min(1, normalized))
    return normalized


def calculate_income_probability(income, loan_amount):
    if loan_amount == 0:
        return 0.5

    annual_income = income * 12
    ratio = annual_income / loan_amount
    probability = min(ratio / 3, 1.0)
    return probability


def calculate_emi_burden_probability(existing_emi, income):
    if income == 0:
        return 0.0

    emi_ratio = existing_emi / income
    probability = max(0, 1 - (emi_ratio * 2))
    return probability


def calculate_employment_probability(employment_type):
    employment_scores = {
        "salaried": 0.9,
        "business": 0.7,
        "self-employed": 0.6,
        "unemployed": 0.1
    }
    return employment_scores.get(employment_type.lower(), 0.5)


def calculate_approval_confidence(facts):
    credit_prob = calculate_credit_score_probability(facts["credit_score"])
    income_prob = calculate_income_probability(facts["income"], facts["loan_amount"])
    emi_prob = calculate_emi_burden_probability(facts["existing_emi"], facts["income"])
    employment_prob = calculate_employment_probability(facts["employment_type"])

    final_probability = (
        (credit_prob * 0.40) +
        (income_prob * 0.30) +
        (emi_prob * 0.20) +
        (employment_prob * 0.10)
    )

    confidence_percentage = round(final_probability * 100, 2)

    return {
        "confidence_percentage": confidence_percentage,
        "breakdown": {
            "credit_score_factor": round(credit_prob * 100, 2),
            "income_factor": round(income_prob * 100, 2),
            "emi_burden_factor": round(emi_prob * 100, 2),
            "employment_factor": round(employment_prob * 100, 2),
        }
    }