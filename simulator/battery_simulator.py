import requests
import random
import time

URL = "http://127.0.0.1:5000/data"

def generate_data():
    return {
        "voltage": round(random.uniform(3.0, 4.2), 2),
        "current": round(random.uniform(0.5, 2.5), 2),
        "temperature": random.randint(25, 65)
    }

while True:
    try:
        data = generate_data()
        response = requests.post(URL, json=data)

        print("Sent:", data)
        print("Response:", response.json())
        print("-" * 40)

    except Exception as e:
        print("Error:", e)

    time.sleep(2)