from sklearn.tree import DecisionTreeClassifier
import joblib
import os

MODEL_DIR = "models"

if not os.path.exists(MODEL_DIR):
    os.makedirs(MODEL_DIR)

def create_model():
    return DecisionTreeClassifier(max_depth=5)

def save_model(model, name):
    joblib.dump(model, f"{MODEL_DIR}/{name}.pkl")