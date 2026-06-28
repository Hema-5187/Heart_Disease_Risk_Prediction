import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def ml():

    # ==========================
    # TITLE
    # ==========================

    st.title("🤖 Machine Learning Model Analysis")

    st.markdown("""
Compare the performance of different machine learning models used for heart disease prediction.
""")

    st.markdown("---")

    # ==========================
    # KPI CARDS
    # ==========================

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Logistic Regression", "77.05%")

    with col2:
        st.metric("Decision Tree", "73.77%")

    with col3:
        st.metric("Random Forest", "83.61%")

    st.markdown("---")

    # ==========================
    # MODEL COMPARISON
    # ==========================

    model_df = pd.DataFrame({

        "Model":[
            "Logistic Regression",
            "Decision Tree",
            "Random Forest"
        ],

        "Accuracy":[
            77.05,
            73.77,
            83.61
        ]

    })

    fig = px.bar(
        model_df,
        x="Model",
        y="Accuracy",
        color="Accuracy",
        text="Accuracy",
        color_continuous_scale="Blues",
        title="Model Accuracy Comparison"
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("---")

    # ==========================
    # CONFUSION MATRIX
    # ==========================

    st.subheader("🔥 Confusion Matrix")

    confusion = pd.DataFrame(

        [
            [25,7],
            [3,26]
        ],

        index=[
            "Actual Healthy",
            "Actual Disease"
        ],

        columns=[
            "Pred Healthy",
            "Pred Disease"
        ]

    )

    fig = px.imshow(
        confusion,
        text_auto=True,
        color_continuous_scale="Blues",
        title="Random Forest Confusion Matrix"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("---")

    # ==========================
    # CLASSIFICATION REPORT
    # ==========================

    st.subheader("📊 Classification Report")

    report = pd.DataFrame({

        "Precision":[0.89,0.79],

        "Recall":[0.78,0.90],

        "F1-Score":[0.83,0.84],

        "Support":[32,29]

    },

    index=[
        "Healthy",
        "Heart Disease"
    ])

    st.dataframe(
        report,
        use_container_width=True
    )

    st.markdown("---")

    # ==========================
    # FEATURE IMPORTANCE
    # ==========================

    feature_df = pd.DataFrame({

        "Feature":[

            "MaxHeartRate",
            "ChestPainType",
            "ST_Depression",
            "Thalassemia",
            "MajorVessels",
            "Age",
            "Cholesterol",
            "RestingBP",
            "ST_Slope",
            "ExerciseAngina",
            "Gender",
            "RestingECG",
            "FastingBloodSugar"

        ],

        "Importance":[

            0.138,
            0.132,
            0.117,
            0.101,
            0.090,
            0.090,
            0.076,
            0.071,
            0.055,
            0.051,
            0.038,
            0.027,
            0.013

        ]

    })

    fig = px.bar(

        feature_df,

        x="Importance",

        y="Feature",

        orientation="h",

        color="Importance",

        color_continuous_scale="Reds",

        title="Feature Importance"

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("---")

    # ==========================
    # GAUGE
    # ==========================

    st.subheader("🏆 Best Model Performance")

    fig = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=83.61,

            title={
                "text":"Random Forest Accuracy"
            },

            gauge={

                "axis":{
                    "range":[0,100]
                },

                "bar":{
                    "color":"green"
                },

                "steps":[

                    {
                        "range":[0,60],
                        "color":"red"
                    },

                    {
                        "range":[60,80],
                        "color":"orange"
                    },

                    {
                        "range":[80,100],
                        "color":"lightgreen"
                    }

                ]

            }

        )

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("---")

    # ==========================
    # INSIGHTS
    # ==========================

    st.subheader("💡 AI Model Insights")

    st.success("""

✅ Random Forest achieved the highest accuracy (**83.61%**).

✅ Recall for Heart Disease is **90%**.

✅ Maximum Heart Rate and Chest Pain Type are the most influential features.

✅ The model correctly classified most patients.

✅ The model demonstrates strong predictive capability.

""")

    st.warning("""

### Recommendations

• Use Random Forest as the final prediction model.

• Increase dataset size for better generalization.

• Apply hyperparameter tuning.

• Integrate Explainable AI (SHAP/LIME).

""")

    st.markdown("---")

    st.info("""

🏆 Final Selected Model

Accuracy : **83.61%**

Reason : Best balance between precision, recall, and overall performance.

""")

    st.markdown("---")

    st.caption(
        "HeartGuard Analytics • Machine Learning Analysis"
    )
