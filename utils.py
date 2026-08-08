"""
utils.py
------------------
Input validation ke helper functions.
User se jo bhi data aayega (income, age, credit score, etc.), 
ye functions check karenge ki wo VALID hai ya nahi.
"""


def validate_age(age):
    """Age valid hai ya nahi check karta hai"""
    if age is None:
        return False, "Age is required"
    if age <= 0 or age > 100:
        return False, "Age must be between 1 and 100"
    return True, ""


def validate_income(income):
    """Monthly income valid hai ya nahi check karta hai"""
    if income is None:
        return False, "Income is required"
    if income < 0:
        return False, "Income cannot be negative"
    return True, ""


def validate_credit_score(credit_score):
    """Credit score valid range mein hai ya nahi (typically 300-900)"""
    if credit_score is None:
        return False, "Credit score is required"
    if credit_score < 300 or credit_score > 900:
        return False, "Credit score must be between 300 and 900"
    return True, ""


def validate_existing_emi(existing_emi):
    """Existing EMI negative na ho"""
    if existing_emi is None:
        return False, "Existing EMI is required (enter 0 if none)"
    if existing_emi < 0:
        return False, "Existing EMI cannot be negative"
    return True, ""


def validate_loan_amount(loan_amount):
    """Requested loan amount valid ho"""
    if loan_amount is None:
        return False, "Loan amount is required"
    if loan_amount <= 0:
        return False, "Loan amount must be greater than 0"
    return True, ""


def validate_employment_type(employment_type):
    """Employment type ek valid category ho"""
    valid_types = ["salaried", "self-employed", "unemployed", "business"]
    if employment_type is None or employment_type.strip() == "":
        return False, "Employment type is required"
    if employment_type.lower() not in valid_types:
        return False, f"Employment type must be one of: {', '.join(valid_types)}"
    return True, ""


def validate_all_inputs(age, income, credit_score, existing_emi, loan_amount, employment_type):
    """
    Sabhi inputs ko ek saath validate karta hai.
    Returns: (is_valid: bool, error_messages: list)
    """
    errors = []

    checks = [
        validate_age(age),
        validate_income(income),
        validate_credit_score(credit_score),
        validate_existing_emi(existing_emi),
        validate_loan_amount(loan_amount),
        validate_employment_type(employment_type),
    ]

    for is_valid, message in checks:
        if not is_valid:
            errors.append(message)

    return (len(errors) == 0), errors