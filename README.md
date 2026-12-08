# 🏦 Loan Approval Expert System

A rule-based AI system that automates loan approval decisions and explains every decision in plain language. Built with Python and Streamlit as an AI course project.

🔗 **Live Demo:** [Open the app](https://loanapprovalexpertsystem-v5mkpzwybbacnqywx5ukrh.streamlit.app/)

## Overview

The system takes an applicant's financial details, runs them through a knowledge base of bank rules using forward chaining, and returns an **Approved** or **Rejected** decision along with the reasons behind it. A risk-scoring module adds an approval confidence percentage, so the result is not just a yes/no but also shows how strong the decision is.

## Features

- **Rule-based decision engine** using forward chaining over a knowledge base of lending rules
- **Explainable output**: key deciding factors, a rule trace, and a risk score breakdown
- **Approval confidence / rejection probability** with a progress bar
- **Input validation** for all applicant fields
- **Interactive Streamlit UI** for real-time eligibility checks

## Inputs

| Field | Description |
|---|---|
| Age | Applicant's age in years |
| Monthly Income (₹) | Total monthly income |
| Credit Score | 300 to 900 |
| Existing Monthly EMI (₹) | Current EMI obligations |
| Loan Amount Requested (₹) | Desired loan amount |
| Employment Type | Salaried / Self-Employed / Business / Unemployed |

## Rules in the Knowledge Base

Reject rules are checked first (higher priority), then approve rules.

| Rule | Condition | Action |
|---|---|---|
| R2 | Credit score below 600 | Reject |
| R3 | Existing EMI is more than 50% of income | Reject |
| R4 | Applicant is unemployed | Reject |
| R5 | Age outside 21 to 60 | Reject |
| R7 | Loan amount more than 5x annual income | Reject |
| R1 | Credit score 750+ and income ₹50,000+ | Approve (High confidence) |
| R6 | Credit score 600 to 749 and income ₹30,000+ | Approve (Medium confidence) |

## Project Structure

```
Loan_approval_expert_system/
├── app.py               # Streamlit UI
├── knowledge_base.py    # Bank rules (the knowledge base)
├── inference_engine.py  # Forward-chaining inference over the rules
├── risk_scoring.py      # Approval confidence / risk score calculation
├── explanation.py       # Human-readable explanation and rule trace
├── utils.py             # Input validation helpers
├── requirements.txt     # Python dependencies
└── .gitignore
```

## How It Works

1. The user fills in the applicant form in the Streamlit app.
2. `utils.py` validates the inputs.
3. `inference_engine.py` builds a fact base from the inputs and fires matching rules from `knowledge_base.py`.
4. `risk_scoring.py` computes the approval confidence score.
5. `explanation.py` turns the fired rules into a summary, detailed reasons, and a rule trace.
6. `app.py` displays the decision, metrics, key factors, and technical details.

## Getting Started

### Prerequisites
- Python 3.9 or higher

### Installation

```bash
git clone https://github.com/AditiGitApex/Loan_approval_expert_system.git
cd Loan_approval_expert_system
pip install -r requirements.txt
```

### Run the app

```bash
streamlit run app.py
```

The app opens in your browser at `http://localhost:8501`.

## Tech Stack

- Python
- Streamlit
- Rule-based expert system (forward chaining)
- Risk scoring for approval confidence

## Author

**Aditi Maurya**
[GitHub](https://github.com/AditiGitApex) | [LinkedIn](https://www.linkedin.com/in/aditi-maurya-084724340/)

## Disclaimer

This is an academic project built for learning purposes. The rules and thresholds are simplified and should not be used for real lending decisions.
