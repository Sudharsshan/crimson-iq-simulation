# hospital/main.py
# Simulates a hospital device, connecting to Azure IoT Hub
import os
import time
import json
import random
import sys
from azure.iot.device.aio import IoTHubDeviceClient

DEVICE_ID = "Hospital6"
try:
    # CONNECTION_STRING = DEVICE_CONNECTION_STRINGS[DEVICE_ID]
    CONNECTION_STRING = "HostName=Crimson-Hub.azure-devices.net;DeviceId=Hospital6;SharedAccessKey=5tz9SVeHK23+vVDA7fiAJTnkswOhg+tK9Ti2Tg/myao="
except KeyError:
    print(f"Error: Device ID '{DEVICE_ID}' not found in the configuration.")
    sys.exit(1)

print(f"Starting Hospital simulation for device: {DEVICE_ID}")

async def send_telemetry():
    """Simulates hospital data and sends it to Azure IoT Hub."""
    device_client = IoTHubDeviceClient.create_from_connection_string(CONNECTION_STRING)
    await device_client.connect()

    while True:
        # Generate the data based on your requirements
        patients = random.randint(10, 200)
        urgent_need = random.choice([True, False])
        demand_prediction = random.randint(0, 10)
        
        payload = {
            "device_id": DEVICE_ID,
            "timestamp": int(time.time()),
            "telemetry_type": "hospital_data",
            "patients": patients,
            "urgent_need": urgent_need,
            "demand_prediction": demand_prediction,
        }

        message = json.dumps(payload)
        print(f"[{DEVICE_ID}] Sending message: {message}")
        await device_client.send_message(message)
        
        time.sleep(random.randint(5, 15))

if __name__ == "__main__":
    import asyncio
    asyncio.run(send_telemetry())
