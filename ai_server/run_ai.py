import paho.mqtt.client as mqtt
import joblib
import pandas as pd
from datetime import datetime
import os

# ===== LOAD MODEL =====
light_model = joblib.load("models/light_model.pkl")
fan_model = joblib.load("models/fan_model.pkl")

DATA_FILE = "data/history.csv"

# ===== MQTT CONFIG =====
BROKER = "4437579706564908ba110780fa23276c.s1.eu.hivemq.cloud"
PORT = 8883
USERNAME = "thienha"
PASSWORD = "Thienha123"

# ===== PARSE DATA (QUAN TRỌNG) =====
def parse_sensor_data(raw):
    lines = raw.strip().split("\n")
    data = {}

    for line in lines:
        if ":" in line:
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip()

    return {
        "temperature": float(data.get("temp", 0)),
        "humidity": float(data.get("hum", 0)),
        "light": int(data.get("light", 0)),
        "co2": int(data.get("co2", 0)),
        "motion": 1 if data.get("light_relay", "OFF") == "ON" else 0
    }

# ===== FEATURE =====
def extract_features(data):
    return [[
        datetime.now().hour,
        data["temperature"],
        data["light"],
        data["co2"]
    ]]

# ===== SAVE DATA =====
def save_data(data):
    data["time"] = datetime.now()
    df = pd.DataFrame([data])

    if not os.path.exists(DATA_FILE):
        df.to_csv(DATA_FILE, index=False)
    else:
        df.to_csv(DATA_FILE, mode="a", header=False, index=False)

# ===== MQTT CALLBACK =====
def on_connect(client, userdata, flags, reasonCode, properties):
    print(">>> MQTT CONNECTED with code:", reasonCode)
    client.subscribe("smarthome/sensors")
    print(">>> Subscribed to smarthome/sensors")

def on_message(client, userdata, msg):
    raw = msg.payload.decode()
    print("\nRAW DATA:\n", raw)

    data = parse_sensor_data(raw)
    print("PARSED:", data)

    save_data(data)

    X = extract_features(data)

    light = light_model.predict(X)[0]
    fan = fan_model.predict(X)[0]

    client.publish("smarthome/cmd/light", "ON" if light else "OFF")
    client.publish("smarthome/cmd/fan", "ON" if fan else "OFF")

    print("AI → Light:", light, "| Fan:", fan)

# ===== MAIN =====
print(">>> AI SYSTEM STARTING...")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set(USERNAME, PASSWORD)

client.on_connect = on_connect
client.on_message = on_message

print(">>> Connecting to MQTT...")
client.connect(BROKER, PORT)

client.loop_forever()