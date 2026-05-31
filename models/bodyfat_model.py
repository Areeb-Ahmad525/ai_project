import pandas as pd
import numpy as np
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error


MODEL_PATH = "body_fat_model.pkl"
MAE_PATH = "body_fat_mae.npy"
DATA_PATH = "data/bodyfat.csv"


def load_or_train_model():
    if os.path.exists(MODEL_PATH) and os.path.exists(MAE_PATH):
        model = joblib.load(MODEL_PATH)
        mae = np.load(MAE_PATH)
        return model, mae

    df = pd.read_csv(DATA_PATH)

    df.drop(['Density', 'Age', 'Height', 'Ankle'], axis=1, inplace=True)
    df['Weight'] = (df['Weight'] * 0.453592).round(2)

    X = df.drop(['BodyFat'], axis=1)
    cols = ['Neck', 'Chest', 'Abdomen', 'Hip', 'Thigh',
            'Knee', 'Biceps', 'Forearm', 'Wrist']
    X[cols] = X[cols] * 0.3937

    y = df['BodyFat']

    x_train, x_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(random_state=42)
    model.fit(x_train, y_train)

    y_pred = model.predict(x_test)
    mae = mean_absolute_error(y_test, y_pred)

    joblib.dump(model, MODEL_PATH)
    np.save(MAE_PATH, mae)

    return model, mae
