import pandas as pd
import joblib
from pathlib import Path
import plotly.graph_objects as go
import streamlit as st

# ── Page config MUST be first Streamlit call ──────────────────────────────────
st.set_page_config(
    page_title="Student Burnout Risk Prediction",
    page_icon="🎓",
    layout="wide"
)


# Get the folder where app.py is located
BASE_DIR = Path(__file__).resolve().parent

# Load saved model and preprocessor
model        = joblib.load(BASE_DIR / "logistic_model.pkl")
preprocessor = joblib.load(BASE_DIR / "preprocessor.pkl")

# ── Title ─────────────────────────────────────────────────────────────────────
st.title("🎓 Student Burnout Risk Prediction")
st.write("Enter the student's academic and AI usage details to predict the burnout risk.")

# ── Form ──────────────────────────────────────────────────────────────────────
with st.form("burnout_form"):

    st.header("Student Information")

    col1, col2 = st.columns(2)

    with col1:
        major = st.selectbox(
            "Major Category",
            ["Humanities", "Medical", "Business", "STEM", "Arts"]
        )
        year = st.selectbox(
            "Year of Study",
            ["Freshman", "Sophomore", "Junior", "Senior", "Graduate"]
        )
        pre_gpa = st.number_input("Pre Semester GPA",  0.0, 4.0, 3.0)
        post_gpa = st.number_input("Post Semester GPA", 0.0, 4.0, 3.2)
        weekly_ai   = st.slider("Weekly GenAI Hours",        0, 40, 10)
        traditional = st.slider("Traditional Study Hours",   0, 40, 12)
        primary_use = st.selectbox(
            "Primary Use Case",
            [
                "Copywriting/Drafting",
                "Ideation",
                "Summarizing_Reading",
                "Debugging/Troubleshooting",
                "Direct_Answer_Generation",
            ]
        )

    with col2:
        prompt_skill   = st.selectbox("Prompt Engineering Skill", ["Beginner", "Intermediate", "Advanced"])
        tool_diversity = st.slider("Tool Diversity", 1, 5, 3)
        paid_sel       = st.selectbox("Paid Subscription", ["No", "Yes"])
        paid           = 1 if paid_sel == "Yes" else 0
        dependency     = st.slider("Perceived AI Dependency",    1, 10, 5)
        policy         = st.selectbox(
            "Institutional Policy",
            ["Allowed_With_Citation", "Strict_Ban", "Actively_Encouraged"]
        )
        anxiety   = st.slider("Anxiety During Exams",  1,  10,  5)
        retention = st.slider("Skill Retention Score", 0, 100, 70)

    predict = st.form_submit_button("Predict Burnout Risk")

# ── Results (outside the form so they render after submission) ────────────────
if predict:

    # ── Feature Engineering ───────────────────────────────────────────────────
    gpa_improvement   = post_gpa - pre_gpa
    total_study_hours = weekly_ai + traditional
    ai_usage_ratio    = weekly_ai / (total_study_hours + 1)

    if post_gpa >= 3.7:
        performance = "Excellent"
    elif post_gpa >= 3.3:
        performance = "Good"
    elif post_gpa >= 3.0:
        performance = "Average"
    else:
        performance = "Poor"

    high_ai_dependency = 1 if dependency >= 8 else 0

    # ── Build Input DataFrame ─────────────────────────────────────────────────
    input_df = pd.DataFrame({
        "Major_Category":             [major],
        "Year_of_Study":              [year],
        "Pre_Semester_GPA":           [pre_gpa],
        "Weekly_GenAI_Hours":         [weekly_ai],
        "Primary_Use_Case":           [primary_use],
        "Prompt_Engineering_Skill":   [prompt_skill],
        "Tool_Diversity":             [tool_diversity],
        "Paid_Subscription":          [paid],
        "Traditional_Study_Hours":    [traditional],
        "Perceived_AI_Dependency":    [dependency],
        "Institutional_Policy":       [policy],
        "Anxiety_Level_During_Exams": [anxiety],
        "Post_Semester_GPA":          [post_gpa],
        "Skill_Retention_Score":      [retention],
        "GPA_Improvement":            [gpa_improvement],
        "Total_Study_Hours":          [total_study_hours],
        "AI_Usage_Ratio":             [ai_usage_ratio],
        "Performance_Category":       [performance],
        "High_AI_Dependency":         [high_ai_dependency],
    })

    # ── Transform & Predict ───────────────────────────────────────────────────
    input_transformed = preprocessor.transform(input_df)
    prediction        = model.predict(input_transformed)[0]
    probs             = model.predict_proba(input_transformed)[0]
    classes           = model.classes_
    probability       = probs.max()

    # ── Prediction Banner ─────────────────────────────────────────────────────
    st.markdown("---")
    st.subheader("Prediction Result")
    m1, m2, m3 = st.columns(3)

    with m1:
        st.metric("Prediction", prediction)

    with m2:
        st.metric("Confidence", f"{probability:.2%}")

    with m3:
        st.metric("Weekly AI Hours", f"{weekly_ai} hrs")

    if prediction == "Low":
        st.success("## ✅ LOW BURNOUT RISK")
        st.balloons()

    elif prediction == "Medium":
        st.warning("## ⚠️ MODERATE BURNOUT RISK")

    else:
        st.error("## 🚨 HIGH BURNOUT RISK")


    # ── Probability Chart ─────────────────────────────────────────────────────
    st.markdown("### 📊 Burnout Probability")

    fig = go.Figure()
    colors = []

    for c in classes:
        if c == "Low":
            colors.append("green")
        elif c == "Medium":
            colors.append("orange")
        else:
            colors.append("red")

    fig.add_trace(
        go.Bar(
            x=classes,
            y=probs * 100,
            marker_color=colors,
            text=[f"{p*100:.1f}%" for p in probs],
            textposition="outside"
    )
)
    fig.update_layout(
        title="Probability of Each Burnout Level",
        xaxis_title="Burnout Level",
        yaxis_title="Probability (%)",
        yaxis=dict(range=[0, 110]),
        height=400,
    )
    left, center, right = st.columns([1,5,1])

    with center:
        st.plotly_chart(fig, use_container_width=True)

    # ── Expandable detail ─────────────────────────────────────────────────────
    with st.expander("View Input Data"):
        st.dataframe(input_df.style.format(precision=2))

        st.markdown("### Prediction Summary")
        st.markdown(f"""
        ### 📋 Prediction Summary

        - 🎯 **Predicted Burnout Level:** **{prediction}**
        - 📈 **Confidence:** **{probability:.2%}**
        - 🎓 **Major:** {major}
        - 📚 **Year:** {year}
        - 🤖 **Weekly AI Usage:** {weekly_ai} hours
        - 📖 **Traditional Study Hours:** {traditional} hours
    """)

        st.info(
            "This prediction is generated by a Machine Learning model for educational purposes only."
        )

# ── Sidebar ───────────────────────────────────────────────────────────────────
st.sidebar.title("📘 About")

st.sidebar.markdown("""
### 🎓 Student Burnout Risk Prediction

**🤖 Model**
- Logistic Regression

**📊 Accuracy**
- 82%

**📁 Dataset**
- AI Student Impact Dataset

**👩‍💻 Developer**
- Niqath Firdous
""")

st.markdown("---")
st.caption("© 2026 Student Burnout Risk Prediction | Built using Streamlit & Scikit-learn")
