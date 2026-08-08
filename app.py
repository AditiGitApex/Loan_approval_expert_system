"""
app.py
------------------
Main UI file (Streamlit).
"""

import streamlit as st
from utils import validate_all_inputs
from inference_engine import run_inference
from explanation import generate_explanation
from risk_scoring import calculate_approval_confidence


# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
st.set_page_config(
    page_title="Loan Approval Expert System",
    page_icon="🏦",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------
st.markdown("""
<style>
    /* Gradient text for the main title */
    .title-gradient {
        background: -webkit-linear-gradient(45deg, #2e8b57, #3cb371, #20b2aa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.8em;
        font-weight: 800;
        margin-bottom: 0px;
    }
    
    /* Subtitle styling */
    .subtitle {
        font-size: 1.1em;
        color: #666;
        margin-bottom: 2rem;
    }
    
    /* Improve button appearance */
    div.stButton > button:first-child {
        background-color: #0072b1;
        color: white;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        font-weight: 600;
        border: none;
        transition: all 0.3s ease;
        width: 100%;
    }
    
    div.stButton > button:first-child:hover {
        background-color: #005f93;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    
    /* Enhance expander */
    .streamlit-expanderHeader {
        font-weight: bold;
        color: #333;
    }
</style>
""", unsafe_allow_html=True)


st.markdown('<p class="title-gradient">🏦 Loan Approval Expert System</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">An intelligent rule-based AI system that automates the loan approval process for financial institutions.</p>', unsafe_allow_html=True)
st.divider()


# ---------------------------------------------------
# INPUT FORM
# ---------------------------------------------------
st.markdown("### 📋 Applicant Details")

with st.container():
    with st.form("loan_form", border=True):
        col1, col2 = st.columns(2)

        with col1:
            age = st.number_input("Age", min_value=0, max_value=100, value=25, step=1, help="Age of the applicant in years.")
            income = st.number_input("Monthly Income (₹)", min_value=0, value=30000, step=1000, help="Total monthly income from all sources.")
            credit_score = st.number_input("Credit Score (300-900)", min_value=300, max_value=900, value=700, step=10, help="Credit bureau score.")

        with col2:
            existing_emi = st.number_input("Existing Monthly EMI (₹)", min_value=0, value=0, step=500, help="Current monthly EMI obligations.")
            loan_amount = st.number_input("Loan Amount Requested (₹)", min_value=0, value=500000, step=10000, help="Desired loan amount.")
            employment_type = st.selectbox(
                "Employment Type",
                ["Salaried", "Self-Employed", "Business", "Unemployed"],
                help="Applicant's primary source of livelihood."
            )

        st.markdown("<br>", unsafe_allow_html=True)
        submitted = st.form_submit_button("🔍 Check Loan Eligibility")


# ---------------------------------------------------
# PROCESSING
# ---------------------------------------------------
if submitted:
    is_valid, errors = validate_all_inputs(
        age, income, credit_score, existing_emi, loan_amount, employment_type
    )

    if not is_valid:
        st.error("⚠️ Please fix the following errors:")
        for err in errors:
            st.write(f"- {err}")

    else:
        facts = {
            "age": age,
            "income": income,
            "credit_score": credit_score,
            "existing_emi": existing_emi,
            "loan_amount": loan_amount,
            "employment_type": employment_type
        }

        with st.spinner("Analyzing applicant profile..."):
            result = run_inference(facts)
            explanation = generate_explanation(result)
            risk_data = calculate_approval_confidence(facts)

        st.divider()
        st.markdown("### 📊 Assessment Result")

        if result["decision"] == "APPROVED":
            st.success(f"**Status: APPROVED**\n\n{explanation['summary']}")
        else:
            st.error(f"**Status: REJECTED**\n\n{explanation['summary']}")

        st.markdown("<br>", unsafe_allow_html=True)
        
        # Determine labels and values based on decision
        is_approved = result["decision"] == "APPROVED"
        confidence_val = risk_data['confidence_percentage']
        display_percentage = confidence_val if is_approved else (100 - confidence_val)
        metric_label = "Approval Confidence" if is_approved else "Rejection Probability"
        progress_label = "**Approval Confidence Level:**" if is_approved else "**Rejection Probability Level:**"

        # Display Key Metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(label="Requested Amount", value=f"₹ {loan_amount:,}")
        with col2:
            st.metric(label="Credit Score", value=credit_score)
        with col3:
            st.metric(label=metric_label, value=f"{display_percentage:.2f}%")

        # Confidence Progress Bar
        st.write(progress_label)
        st.progress(int(display_percentage))

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("#### 📝 Key Deciding Factors:")
        for reason in explanation["detailed_reasons"]:
            st.markdown(f"- {reason}")

        st.markdown("<br>", unsafe_allow_html=True)

        with st.expander("🔍 Technical Details (Rule Trace + Score Breakdown)"):
            st.markdown("**Rule Trace:**")
            for trace in explanation["rule_trace"]:
                st.code(trace, language="text")

            st.markdown("**Risk Score Breakdown:**")
            st.json(risk_data["breakdown"])


# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------
st.markdown("<br><br>", unsafe_allow_html=True)
st.divider()
st.caption("🚀 **AI Course Project** | Built with Streamlit • Expert System using Forward Chaining & Bayesian Risk Scoring")