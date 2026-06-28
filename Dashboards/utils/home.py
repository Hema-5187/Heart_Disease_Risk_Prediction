import streamlit as st


def home():

    # ---------------- BANNER ---------------- #

    try:
        st.image(
            "assets/banner.png",
            use_container_width=True
        )
    except:
        st.warning("Banner image not found.")

    # ---------------- TITLE ---------------- #

    st.title("❤️ HeartGuard Analytics Dashboard")

    st.markdown("""
### AI-Powered Healthcare Data Analytics Platform

Analyze patient records, discover disease patterns, and evaluate
machine learning models for heart disease prediction.

This dashboard provides interactive visualizations, clinical insights,
and machine learning evaluation to support healthcare analytics.
""")

    st.markdown("---")

    # ---------------- KPI CARDS ---------------- #

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            label="👨‍⚕️ Total Patients",
            value="302"
        )

    with col2:

        st.metric(
            label="❤️ Heart Disease Cases",
            value="164"
        )

    with col3:

        st.metric(
            label="✅ Healthy Patients",
            value="138"
        )

    with col4:

        st.metric(
            label="🤖 Best Model",
            value="Random Forest"
        )

    st.markdown("---")

    # ---------------- ABOUT ---------------- #

    left, right = st.columns([2, 1])

    with left:

        st.subheader("🎯 Project Objectives")

        st.markdown("""
- Perform healthcare data analysis

- Clean and preprocess patient records

- Discover hidden clinical patterns

- Visualize disease trends

- Compare machine learning algorithms

- Identify important clinical risk factors

- Support early heart disease risk assessment
""")

    with right:

        st.subheader("🛠 Technologies Used")

        st.markdown("""
- Python

- Pandas

- NumPy

- Plotly

- Matplotlib

- Seaborn

- Scikit-Learn

- Streamlit
""")

    st.markdown("---")

    # ---------------- DASHBOARD MODULES ---------------- #

    st.subheader("📌 Dashboard Modules")

    col1, col2 = st.columns(2)

    with col1:

        st.success("""
📊 **Overview**

• Dataset Summary

• KPI Metrics

• General Statistics

• Heart Disease Distribution
""")

        st.success("""
👨‍⚕️ **Patient Analysis**

• Age Distribution

• Gender Analysis

• Cholesterol Analysis

• Blood Pressure Analysis

• Maximum Heart Rate
""")

    with col2:

        st.success("""
🫀 **Disease Analysis**

• Correlation Heatmap

• Risk Factor Analysis

• Disease Distribution

• Clinical Relationships
""")

        st.success("""
🤖 **Machine Learning**

• Model Comparison

• Confusion Matrix

• Classification Report

• Feature Importance

• Performance Evaluation
""")

    st.markdown("---")

    # ---------------- PROJECT HIGHLIGHTS ---------------- #

    st.subheader("🚀 Project Highlights")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.info("""
### 📈 Data Analysis

Comprehensive exploratory data analysis with interactive visualizations.
""")

    with col2:

        st.info("""
### 🤖 Machine Learning

Random Forest achieved the highest accuracy of **83.61%**.
""")

    with col3:

        st.info("""
### 🏥 Healthcare

Clinical insights that support early heart disease detection.
""")

    st.markdown("---")

    # ---------------- WELCOME ---------------- #

    st.success("""
👈 **Use the navigation menu on the left sidebar to explore the dashboard.**

You can analyze patient demographics, disease patterns,
machine learning performance, and healthcare insights.
""")

    st.markdown("---")

    # ---------------- FOOTER ---------------- #

    st.markdown(
        """
<div style='text-align:center;color:gray;'>

❤️ <b>HeartGuard Analytics Dashboard</b>

Built with Python • Streamlit • Plotly • Scikit-Learn

Developed by <b>Hema Maurya</b>

</div>
""",
        unsafe_allow_html=True
    )