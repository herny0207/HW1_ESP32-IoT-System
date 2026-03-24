import time
import requests
import random

FLASK_URL = "http://localhost:5000/sensor"

def generate_sensor_data():
    return {
        "temperature": round(random.uniform(20.0, 35.0), 2),
        "humidity": round(random.uniform(40.0, 80.0), 2),
        "device_id": "esp32_sim_01",
        "wifi_rssi": random.randint(-80, -40),
        "wifi_ssid": "Simulated_WiFi"
    }

def main():
    print("Starting ESP32 simulation...")
    while True:
        data = generate_sensor_data()
        try:
            response = requests.post(FLASK_URL, json=data, timeout=5)
            if response.status_code == 200:
                print(f"Data sent successfully: {data}")
            else:
                print(f"Failed to send data, status code: {response.status_code}")
        except Exception as e:
            print(f"Error sending data: {e}")
        time.sleep(5)

if __name__ == "__main__":
    main()
