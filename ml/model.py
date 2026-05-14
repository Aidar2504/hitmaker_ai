import os
import numpy as np
import joblib
from sklearn.ensemble import RandomForestClassifier
from utils.constants import MODEL_NAME


def generate_training_data():
    X = np.array([
        [128, 0.22, 4200, 0.09],
        [95, 0.14, 2500, 0.06],
        [75, 0.05, 1200, 0.02],
        [140, 0.25, 5000, 0.12],
        [110, 0.18, 3200, 0.08],
        [85, 0.10, 2000, 0.04],
        [150, 0.28, 5500, 0.14],
        [70, 0.06, 1500, 0.03]
    ])

    y = np.array([
        "EDM", "Hip-Hop", "Classical", "Rock",
        "Pop", "Lo-Fi", "Dance", "Acoustic"
    ])

    return X, y


def load_or_train_model():
    if os.path.exists(MODEL_NAME):
        return joblib.load(MODEL_NAME)

    X, y = generate_training_data()

    model = RandomForestClassifier(n_estimators=150, random_state=42)
    model.fit(X, y)

    joblib.dump(model, MODEL_NAME)
    return model