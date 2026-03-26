import os
from behavior_learning.preprocess import load_data, preprocess
from behavior_learning.model import create_model, save_model

BASE_DIR = os.path.dirname(__file__)
DATA_PATH = os.path.join(BASE_DIR, "data", "history.csv")

def train_models():
    print("Loading data...")
    df = load_data(DATA_PATH)

    X, y_light, y_fan = preprocess(df)

    print("Training light model...")
    light_model = create_model()
    light_model.fit(X, y_light)

    print("Training fan model...")
    fan_model = create_model()
    fan_model.fit(X, y_fan)

    save_model(light_model, "light_model")
    save_model(fan_model, "fan_model")

    print("Done!")

if __name__ == "__main__":
    train_models()