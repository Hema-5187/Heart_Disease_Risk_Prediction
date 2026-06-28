import streamlit as st
import plotly.express as px

from utils.data_loader import load_data


def overview():

    # ---------------- LOAD DATA ---------------- #

    df = load_data()

    # ---------------- TITLE ---------------- #

    st.title("📊 Dataset Overview")

    st.markdown("""
Explore the overall statistics and distribution of the heart disease dataset.
""")

    st.markdown("---")

    # ---------------- KPI CARDS ---------------- #

    heart_cases = df["HeartDisease"].sum()
    healthy_cases = len(df) - heart_cases

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "👨‍⚕️ Total Patients",
            len(df)
        )

    with col2:
        st.metric(
            "❤️ Heart Disease",
            heart_cases
        )

    with col3:
        st.metric(
            "✅ Healthy",
            healthy_cases
        )

    with col4:
        st.metric(
            "🎂 Average Age",
            round(df["Age"].mean(), 1)
        )

    st.markdown("---")

    # ---------------- CHARTS ---------------- #

    left, right = st.columns(2)

    with left:

        fig = px.pie(
            df,
            names="HeartDisease",
            title="Heart Disease Distribution",
            color="HeartDisease",
            color_discrete_sequence=["#2ECC71", "#E74C3C"]
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        fig = px.histogram(
            df,
            x="Age",
            nbins=20,
            title="Age Distribution",
            color_discrete_sequence=["#3498DB"]
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.markdown("---")

    # ---------------- GENDER ---------------- #

    fig = px.histogram(
        df,
        x="Gender",
        color="Gender",
        title="Gender Distribution",
        color_discrete_sequence=["#8E44AD", "#3498DB"]
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("---")

    # ---------------- DATA PREVIEW ---------------- #

    st.subheader("📋 Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True
    )

    st.markdown("---")

    # ---------------- SUMMARY ---------------- #

    st.subheader("📈 Statistical Summary")

    st.dataframe(
        df.describe(),
        use_container_width=True
    )

    st.markdown("---")

    # ---------------- INSIGHTS ---------------- #

    st.subheader("💡 Key Observations")

    st.success("""
✔ The dataset contains **302 patient records**.

✔ Around **54% of patients have heart disease**.

✔ Most patients belong to the **50–65 years** age group.

✔ The dataset is relatively balanced, making it suitable for machine learning.

✔ Age distribution indicates higher prevalence among middle-aged and older adults.
""")

    st.markdown("---")

    st.caption(
        "HeartGuard Analytics • Dataset Overview"
    )

