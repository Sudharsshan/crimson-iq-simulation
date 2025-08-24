# pod/main.py
# Simulates a blood pod device, connecting to Azure IoT Hub
import os
import time
import json
import random
import sys
from azure.iot.device.aio import IoTHubDeviceClient

DEVICE_ID = "Pod3"
try:
    # CONNECTION_STRING = DEVICE_CONNECTION_STRINGS[DEVICE_ID]
    CONNECTION_STRING = "HostName=Crimson-Hub.azure-devices.net;DeviceId=pod3;SharedAccessKey=5b27L8kP5e9EYOBxSvGyPAEGhMuHqIqBp/JXmTtUVXA="
except KeyError:
    print(f"Error: Device ID '{DEVICE_ID}' not found in the configuration.")
    sys.exit(1)

print(f"Starting Pod simulation for device: {DEVICE_ID}")

async def send_telemetry():
    """Simulates pod data and sends it to Azure IoT Hub."""
    device_client = IoTHubDeviceClient.create_from_connection_string(CONNECTION_STRING)
    await device_client.connect()
    
    while True:
        # 1. Temperature Data
        temperature = round(random.uniform(2.0, 6.0), 2)  # Blood cold chain temp
        
        # 2. Environmental Conditions
        humidity = random.randint(30, 70)
        shock = "None" if random.random() > 0.9 else "Minor"
        ambient_temp = round(random.uniform(15.0, 30.0), 2)

        # 3. Inventory Data
        blood_types = ["O+", "O-", "A+", "A-", "B+", "B-", "AB+", "AB-"]
        inventory = {
            "units_stored": random.randint(5, 50),
            "blood_type": random.choice(blood_types),
            "expiry_date": f"2025-09-{random.randint(1, 30)}"
        }

        # 4. Pod Health
        pod_health = {
            "connectivity": "online" if random.random() > 0.05 else "intermittent",
            "battery_level": random.randint(10, 100),
            "sensor_status": "OK" if random.random() > 0.1 else "Faulty"
        }

        # 5. Alerts & Events
        alerts = []
        if temperature < 2.5 or temperature > 5.5:
            alerts.append("Temperature Deviation")
        if pod_health["connectivity"] == "intermittent":
            alerts.append("Connectivity Issue")
        if pod_health["battery_level"] < 20:
            alerts.append("Low Battery")

        # 6. Location & Tracking (simplified for simulation)
        location = {
            "latitude": round(random.uniform(12.9, 13.1), 4),
            "longitude": round(random.uniform(77.5, 77.7), 4)
        }

        # 7. Safety and Compliance Metrics (simulated expiry alert)
        compliance = {
            "temp_compliance": "OK",
            "expiry_alert": "None" if random.random() > 0.95 else "Critical"
        }
        
        payload = {
            "device_id": DEVICE_ID,
            "timestamp": int(time.time()),
            "telemetry_type": "pod_data",
            "temperature_data": {
                "temperature": temperature,
                "ambient_temp": ambient_temp,
                "sensor_id": f"sensor-{DEVICE_ID}-temp"
            },
            "environmental_data": {
                "humidity": humidity,
                "shock": shock
            },
            "inventory_data": inventory,
            "health_data": pod_health,
            "alerts": alerts,
            "location": location,
            "compliance_data": compliance
        }

        message = json.dumps(payload)
        print(f"[{DEVICE_ID}] Sending message: {message}")
        await device_client.send_message(message)
        
        time.sleep(random.randint(5, 15))

if __name__ == "__main__":
    import asyncio
    asyncio.run(send_telemetry())
