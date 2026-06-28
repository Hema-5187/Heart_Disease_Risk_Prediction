import streamlit as st
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

from utils.data_loader import load_data


def disease():

    # ---------------- LOAD DATA ---------------- #

    df = load_data()

    # ---------------- TITLE ---------------- #

    st.title("🫀 Heart Disease Analysis")

    st.markdown("""
Explore disease patterns, correlations, and important clinical risk factors.
""")

    st.markdown("---")

    # ---------------- KPI ---------------- #

    heart_cases = df["HeartDisease"].sum()
    healthy_cases = len(df) - heart_cases

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("❤️ Heart Disease Cases", heart_cases)

    with col2:
        st.metric("✅ Healthy Patients", healthy_cases)

    with col3:
        st.metric(
            "📈 Disease Rate",
            f"{round((heart_cases/len(df))*100,1)}%"
        )

    st.markdown("---")

    # ---------------- PIE CHART ---------------- #

    left, right = st.columns(2)

    with left:

        fig = px.pie(
            df,
            names="HeartDisease",
            hole=0.45,
            title="Heart Disease Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:

        disease_count = (
            df["HeartDisease"]
            .value_counts()
            .rename_axis("HeartDisease")
            .reset_index(name="Count")
        )

        fig = px.bar(
            disease_count,
            x="HeartDisease",
            y="Count",
            color="HeartDisease",
            title="Disease Count"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ---------------- CORRELATION ---------------- #

    st.subheader("🔥 Correlation Heatmap")

    fig, ax = plt.subplots(figsize=(12,8))

    sns.heatmap(
        df.corr(numeric_only=True),
        annot=True,
        cmap="coolwarm",
        linewidths=0.5,
        ax=ax
    )

    st.pyplot(fig)

    st.markdown("---")

    # ---------------- TOP FEATURES ---------------- #

    corr = df.corr(numeric_only=True)["HeartDisease"]

    corr = corr.drop("HeartDisease")

    corr = corr.abs()

    corr = corr.sort_values(ascending=False)

    feature_df = corr.head(8).reset_index()

    feature_df.columns = ["Feature","Correlation"]

    fig = px.bar(
        feature_df,
        x="Correlation",
        y="Feature",
        orientation="h",
        title="Top Risk Factors",
        color="Correlation",
        color_continuous_scale="Reds"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ---------------- SCATTER ---------------- #

    col1, col2 = st.columns(2)

    with col1:

        fig = px.scatter(
            df,
            x="Age",
            y="MaxHeartRate",
            color="HeartDisease",
            size="Cholesterol",
            title="Age vs Maximum Heart Rate"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        fig = px.scatter(
            df,
            x="ST_Depression",
            y="MaxHeartRate",
            color="HeartDisease",
            title="ST Depression vs Maximum Heart Rate"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ---------------- CLINICAL RISK ---------------- #

    risk_df = pd.DataFrame({

        "Risk Factor":[
            "Chest Pain Type",
            "Maximum Heart Rate",
            "Exercise Angina",
            "ST Depression",
            "Major Vessels",
            "Thalassemia"
        ],

        "Importance":[
            0.43,
            0.42,
            0.44,
            0.43,
            0.41,
            0.34
        ]

    })

    fig = px.bar(
        risk_df,
        x="Importance",
        y="Risk Factor",
        orientation="h",
        color="Importance",
        title="Clinical Risk Factors",
        color_continuous_scale="Reds"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ---------------- INSIGHTS ---------------- #

    st.subheader("💡 Automated Insights")

    st.success("""

✅ Chest Pain Type is one of the strongest predictors.

✅ Maximum Heart Rate is highly correlated with disease.

✅ Exercise Angina significantly contributes to prediction.

✅ ST Depression is an important clinical indicator.

✅ Cholesterol alone is a weak predictor.

✅ Multiple clinical variables improve model performance.

""")

    st.warning("""

### Recommendations

• Encourage routine cardiac screening after age 50.

• Promote healthy lifestyle modifications.

• Monitor Exercise Angina and ST Depression carefully.

• AI-assisted diagnosis can improve early detection.

""")

    st.markdown("---")

    st.caption(
        "HeartGuard Analytics • Disease Analysis"
    )

