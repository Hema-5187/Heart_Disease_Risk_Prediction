import pandas as pd

def load_data():
    df = pd.read_csv("D:\\Heart-Disease-Risk-Prediction\\data\\heart.csv")

    df.rename(columns={
        'age': 'Age',
        'sex': 'Gender',
        'cp': 'ChestPainType',
        'trestbps': 'RestingBP',
        'chol': 'Cholesterol',
        'fbs': 'FastingBloodSugar',
        'restecg': 'RestingECG',
        'thalach': 'MaxHeartRate',
        'exang': 'ExerciseAngina',
        'oldpeak': 'ST_Depression',
        'slope': 'ST_Slope',
        'ca': 'MajorVessels',
        'thal': 'Thalassemia',
        'target': 'HeartDisease'
    }, inplace=True)

    return df