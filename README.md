# Heart Disease Risk Analysis and Prediction Using Machine Learning

## Overview

This project applies Data Science and Machine Learning techniques to a real-world healthcare dataset to analyze patient health records and predict the likelihood of heart disease.

Heart disease remains one of the leading causes of death worldwide. Early prediction and identification of risk factors can assist healthcare professionals in making informed decisions and improving patient outcomes. This project combines data preprocessing, exploratory data analysis, visualization, and predictive modeling to uncover meaningful healthcare insights.

---

## Problem Statement

The objective of this project is to analyze clinical patient data and develop a machine learning model capable of predicting the presence of heart disease based on various medical attributes.

---

## Dataset Information

The dataset contains patient health records and clinical measurements.
https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset


### Features

* Age
* Gender
* Chest Pain Type
* Resting Blood Pressure
* Cholesterol
* Fasting Blood Sugar
* Resting ECG
* Maximum Heart Rate
* Exercise-Induced Angina
* ST Depression
* ST Slope
* Major Vessels
* Thalassemia
* Heart Disease (Target Variable)

### Dataset Size

* Records: 302
* Features: 14

---

## Project Workflow

### 1. Data Cleaning

* Checked for missing values
* Removed duplicate records
* Renamed columns for readability
* Verified data quality

### 2. Exploratory Data Analysis

* Target Distribution Analysis
* Age Distribution Analysis
* Gender Distribution Analysis
* Correlation Heatmap
* Cholesterol Analysis
* Resting Blood Pressure Analysis
* Maximum Heart Rate Analysis
* Pairplot Analysis

### 3. Machine Learning

Implemented and compared:

* Logistic Regression
* Decision Tree Classifier
* Random Forest Classifier

### 4. Model Evaluation

* Accuracy Score
* Classification Report
* Confusion Matrix
* Feature Importance Analysis

---

## Results

| Model               | Accuracy |
| ------------------- | -------- |
| Logistic Regression | 77.05%   |
| Decision Tree       | 73.77%   |
| Random Forest       | 83.61%   |

### Best Model

Random Forest achieved the highest accuracy and was selected as the final model.

---

## Key Findings

* Maximum Heart Rate is the most influential feature.
* Chest Pain Type strongly correlates with heart disease.
* Exercise Angina and ST Depression significantly impact prediction.
* Cholesterol alone is not a strong predictor in this dataset.
* Multiple clinical factors collectively influence heart disease risk.

---

## Technologies Used

### Programming Language

* Python

### Libraries

* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-Learn
* Joblib

### Development Environment

* Jupyter Notebook
* Anaconda

---

## Project Structure

```text
Heart-Disease-Risk-Prediction/

├── data/
│   └── heart.csv
│
├── notebooks/
│   └── Heart_Disease_Project.ipynb
│
├── images/
│   ├── correlation_heatmap.png
│   ├── confusion_matrix.png
│   ├── feature_importance.png
│   └── visualizations
│
├── models/
│   └── heart_disease_model.pkl
│
├── requirements.txt
│
└── README.md
```

---

## Real-World Impact

This project demonstrates how machine learning can assist in healthcare analytics by:

* Identifying high-risk patients
* Supporting preventive healthcare strategies
* Improving clinical decision-making
* Providing data-driven insights for medical professionals

---

## Future Enhancements

* Deploy the model using Streamlit
* Build a healthcare dashboard
* Integrate larger healthcare datasets
* Add explainable AI techniques (SHAP, LIME)
* Enable real-time patient risk prediction

---

## Author

Hema Maurya

Artificial Intelligence and Machine Learning (AIML) Student

---

## License

This project is intended for educational and research purposes.
