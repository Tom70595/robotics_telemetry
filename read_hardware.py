import time
import random
import requests

API_URL = "http://127.0.0.1:8000/telemetry/"

def get_fake_data():
    return {
        "servo_base": random.randint(0, 180),
        "servo_shoulder": random.randint(0, 180),
        "servo_elbow": random.randint(0, 180),
        "servo_gripper": random.randint(0, 180),
        "temperature": round(random.uniform(20.0, 35.0), 2)
    }

if __name__ == "__main__":
    print("Sending data to API... (Ctrl+C to stop)")
    while True:
        data = get_fake_data()
        try:
            response = requests.post(API_URL, json=data)
            if response.status_code == 200:
                print(f"Logged: {data}")
        except requests.exceptions.ConnectionError:
            print("Error: Make sure main.py is running.")
        time.sleep(2)
