import streamlit as st


def insights():

    # ---------------- TITLE ---------------- #

    st.title("💡 Executive Insights & Recommendations")

    st.markdown("""
This section summarizes the key findings obtained from exploratory data analysis
and machine learning models developed for heart disease prediction.
""")

    st.markdown("---")

    # ---------------- EXECUTIVE SUMMARY ---------------- #

    st.header("📋 Executive Summary")

    st.info("""
The Heart Disease Analytics project analyzed clinical patient data using
data visualization and machine learning techniques.

The Random Forest model achieved the highest accuracy of **83.61%**,
making it the most suitable model for heart disease prediction.
""")

    st.markdown("---")

    # ---------------- KEY FINDINGS ---------------- #

    st.header("🔍 Key Findings")

    col1, col2 = st.columns(2)

    with col1:

        st.success("""
### 📊 Dataset Insights

✅ 302 Patient Records

✅ 14 Clinical Features

✅ Balanced Dataset

✅ Average Age: 54 Years

✅ Majority of patients belong to the 50–65 age group.
""")

    with col2:

        st.success("""
### ❤️ Disease Insights

✅ Around 54% of patients have heart disease.

✅ Chest Pain Type strongly influences prediction.

✅ Maximum Heart Rate is one of the most important features.

✅ Cholesterol alone is a weak indicator.
""")

    st.markdown("---")

    # ---------------- RISK FACTORS ---------------- #

    st.header("🎯 Major Risk Factors")

    st.table({

        "Rank":[
            "🥇",
            "🥈",
            "🥉",
            "4️⃣",
            "5️⃣",
            "6️⃣",
            "7️⃣"
        ],

        "Risk Factor":[
            "Maximum Heart Rate",
            "Chest Pain Type",
            "ST Depression",
            "Thalassemia",
            "Major Vessels",
            "Age",
            "Exercise Angina"
        ]

    })

    st.markdown("---")

    # ---------------- ML SUMMARY ---------------- #

    st.header("🤖 Machine Learning Summary")

    st.table({

        "Model":[
            "Logistic Regression",
            "Decision Tree",
            "Random Forest"
        ],

        "Accuracy":[
            "77.05%",
            "73.77%",
            "83.61%"
        ]

    })

    st.success("""
🏆 Random Forest outperformed all other models and was selected as the final predictive model.
""")

    st.markdown("---")

    # ---------------- RECOMMENDATIONS ---------------- #

    st.header("🏥 Healthcare Recommendations")

    st.warning("""

### Preventive Measures

• Regular cardiovascular screening after age 50

• Maintain healthy cholesterol levels

• Monitor blood pressure routinely

• Exercise regularly

• Avoid smoking and excessive alcohol

• Maintain healthy body weight

• Consult a cardiologist for chest pain symptoms

""")

    st.markdown("---")

    # ---------------- FUTURE SCOPE ---------------- #

    st.header("🚀 Future Scope")

    st.success("""

✅ Deploy as a web application

✅ Add Explainable AI (SHAP/LIME)

✅ Real-time patient prediction

✅ IoT wearable integration

✅ Doctor dashboard

✅ Cloud deployment

✅ Electronic Health Record integration

""")

    st.markdown("---")

    # ---------------- IMPACT ---------------- #

    st.header("🌍 Real World Impact")

    st.info("""
Artificial Intelligence can assist healthcare professionals in early diagnosis
of heart disease.

Early detection improves patient outcomes and reduces mortality through timely intervention.
""")

    st.markdown("---")

    # ---------------- CONCLUSION ---------------- #

    st.header("📌 Conclusion")

    st.success("""
✔ Data Cleaning

✔ Exploratory Data Analysis

✔ Clinical Visualization

✔ Machine Learning Model Development

✔ Model Evaluation

✔ Healthcare Insight Generation

🏆 Random Forest achieved the best predictive performance with **83.61% accuracy**.
""")

    st.markdown("---")

    # ---------------- FOOTER ---------------- #

    st.markdown(
        """
<div style="text-align:center;color:gray;">

❤️ <b>HeartGuard Analytics Dashboard</b><br><br>

Developed with Python • Streamlit • Plotly • Scikit-Learn<br><br>

<b>Project by Hema Maurya</b><br>

Artificial Intelligence & Machine Learning Student

</div>
""",
        unsafe_allow_html=True
    )

