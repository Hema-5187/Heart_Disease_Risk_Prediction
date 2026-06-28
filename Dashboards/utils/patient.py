import streamlit as st
import plotly.express as px

from utils.data_loader import load_data


def patient():

    # ---------------- LOAD DATA ---------------- #

    df = load_data()

    # ---------------- TITLE ---------------- #

    st.title("👨‍⚕️ Patient Analysis Dashboard")

    st.markdown("""
Analyze demographic and clinical characteristics of patients through interactive visualizations.
""")

    st.markdown("---")

    # ---------------- FILTER ---------------- #

    gender_filter = st.multiselect(
        "🔍 Select Gender",
        options=df["Gender"].unique(),
        default=df["Gender"].unique()
    )

    filtered_df = df[df["Gender"].isin(gender_filter)]

    # ---------------- KPI ---------------- #

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("👥 Total Patients", len(filtered_df))

    with col2:
        st.metric(
            "🎂 Average Age",
            round(filtered_df["Age"].mean(), 1)
        )

    with col3:
        st.metric(
            "🫀 Avg Max Heart Rate",
            round(filtered_df["MaxHeartRate"].mean(), 1)
        )

    with col4:
        st.metric(
            "🩸 Avg Cholesterol",
            round(filtered_df["Cholesterol"].mean(), 1)
        )

    st.markdown("---")

    # ---------------- AGE ---------------- #

    col1, col2 = st.columns(2)

    with col1:

        fig = px.histogram(
            filtered_df,
            x="Age",
            color="HeartDisease",
            title="Age Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        fig = px.box(
            filtered_df,
            x="HeartDisease",
            y="Age",
            title="Age vs Heart Disease"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ---------------- CHOLESTEROL ---------------- #

    col1, col2 = st.columns(2)

    with col1:

        fig = px.box(
            filtered_df,
            x="HeartDisease",
            y="Cholesterol",
            title="Cholesterol vs Heart Disease"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        fig = px.histogram(
            filtered_df,
            x="Cholesterol",
            title="Cholesterol Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ---------------- BP ---------------- #

    col1, col2 = st.columns(2)

    with col1:

        fig = px.box(
            filtered_df,
            x="HeartDisease",
            y="RestingBP",
            title="Resting Blood Pressure"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        fig = px.histogram(
            filtered_df,
            x="RestingBP",
            title="Blood Pressure Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ---------------- MAX HEART RATE ---------------- #

    col1, col2 = st.columns(2)

    with col1:

        fig = px.box(
            filtered_df,
            x="HeartDisease",
            y="MaxHeartRate",
            title="Maximum Heart Rate vs Heart Disease"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        fig = px.scatter(
            filtered_df,
            x="Age",
            y="MaxHeartRate",
            color="HeartDisease",
            size="Cholesterol",
            hover_data=["RestingBP"],
            title="Age vs Maximum Heart Rate"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ---------------- INSIGHTS ---------------- #

    st.subheader("💡 Clinical Insights")

    st.success("""

- Most patients are between **50–65 years**.

- Heart disease patients generally exhibit **higher maximum heart rates**.

- Cholesterol alone is not a strong indicator.

- Blood pressure distributions overlap considerably.

- Heart disease prediction depends on multiple clinical variables.

""")

    st.warning("""

### Recommendations

• Encourage regular cardiac screening after age 50.

• Promote healthy lifestyle and diet.

• Monitor cholesterol and blood pressure regularly.

• AI-assisted screening can support early diagnosis.

""")

    st.markdown("---")

    st.caption("HeartGuard Analytics • Patient Analysis")
