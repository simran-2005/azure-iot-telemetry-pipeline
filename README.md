-----------------------------------------
🚀 Azure IoT Hub Telemetry Pipeline
-----------------------------------------

Simulated Edge Device → Secure Ingestion → Blob Storage

A hardware-free IoT telemetry pipeline built on Azure IoT Hub (Free tier) to demonstrate secure device connectivity, structured telemetry ingestion, and cloud-based message routing.

---------------------------
🧠 Architecture Overview
---------------------------


Python Device Simulator
        │
        ▼
Azure IoT Hub (Secure Ingestion)
        │
        ▼
Message Routing (Free Tier - Single Endpoint)
        │
        ▼
Azure Blob Storage (telemetry container)
 _____________________________________________________________
|⚠️                                                          |
|    IoT Hub Free tier allows only 1 custom endpoint.         |
|    All telemetry is routed to a single Blob container.      |
|    Alert conditions are flagged inside each message using:  |
|           "alert": true/false                               |
|_____________________________________________________________|

-------------------------------------
🎯 What This Project Demonstrates
-------------------------------------   

- Device-to-Cloud (D2C) telemetry using Azure IoT Device SDK
- Secure per-device authentication via symmetric key
- Structured JSON telemetry design
- IoT Hub message routing configuration
- Time-partitioned storage layout in Blob
- Cost-aware Free-tier architecture decisions
- End-to-end validation of ingestion pipeline

---------------
🛠 Tech Stack
---------------

- Azure IoT Hub (Free Tier)
- Azure Storage Account (Blob Storage, LRS)
- Python 3.10+
- azure-iot-device
- python-dotenv

-------------------------------------
☁️ Azure Setup (Portal Walkthrough)
-------------------------------------

1️⃣ Create Resource Group:

- Name: rg-iot-telemetry-2026
- Region: Central US

2️⃣ Create Storage Account:

- Standard GPv2
- LRS
- Central US
- Create container: telemetry (private access)

3️⃣ Create IoT Hub (Free Tier):

- Tier: Free
- Daily message limit: 8,000
- Region: Central US
- Device-to-cloud partitions: 2 (default)

4️⃣ Register Device:

- IoT Hub → Devices → Add Device
- Device ID: sim-device-01
- Authentication: Symmetric key
- Copy the Primary connection string.

5️⃣ Configure Message Routing:

*IoT Hub → Message Routing → Add Route*

Endpoint Configuration
----------------------
- Type: Storage
- Container: telemetry
- Encoding: JSON
- Authentication: Key-based
- Batch frequency: 60 seconds
- Chunk size window: 10
- Route Configuration
- Name: route-telemetry
- Data Source: Device Telemetry Messages
- Query: *true*

-------------------------
💻 Local Setup (Python)
-------------------------

1️⃣ Create virtual environment:

*python -m venv .venv*
# Windows:
*.venv\Scripts\activate*

Install dependencies:
*pip install -r requirements.txt*


2️⃣ Store Secrets Safely (.env):

Create a file named:
.env

Add:
    *IOTHUB_DEVICE_CONNECTION_STRING=HostName=...;DeviceId=sim-device-01;SharedAccessKey=...*

> .env is ignored by Git to prevent credential leaks.

3️⃣ Run the Simulator:

python device_sim.py

You should see:

        *Connected to IoT Hub. Sending telemetry...*
        *Sent: {...}*


------------------------------
📦 Example Telemetry Payload
-----------------------------


{
  "deviceId": "sim-device-01",
   "timestamp": "2026-02-23T18:32:10Z",
   "temperature_c": 23.5,
   "humidity_pct": 44.2,
   "co_ppm": 1045.2,
   "alert": true
}


Alert Logic:  *"alert": co_ppm > 900*


---------------------
🔍 Validation Steps
---------------------

*IoT Hub Metrics* : IoT Hub → Monitoring → Metrics

Confirm incoming telemetry count increases.

*Blob Storage* : Storage Account → Containers → telemetry


- You will see structured folders:

iothub-name/
  partition-id/
    YYYY/MM/DD/HH/mm.json

- Open a blob to confirm JSON content.


--------------------
💰 Cost Awareness
--------------------

This project uses:

- IoT Hub Free tier (8,000 messages/day)
- Single endpoint routing
- Minimal blob storage

To stop all costs:

Delete the Resource Group:
    *rg-iot-telemetry-2026*


---------------------------------
🔐 Security Best Practices Used
---------------------------------

- Per-device symmetric key authentication
- No hardcoded secrets in repo
- .env ignored via .gitignore
- Free-tier aware architecture decisions


------------------------
📈 Future Improvements
------------------------

- Stream Analytics → Power BI dashboard
- Separate alert endpoint (requires S1 tier)
- Azure Function trigger on alert
- Device Twins for dynamic thresholds
- Device Provisioning Service (DPS)


---------------------
🧩 Why This Matters
---------------------

This project demonstrates practical knowledge of:

- Cloud-connected systems
- Secure ingestion pipelines
- Azure IoT architecture fundamentals
- Message routing and data lake structuring
- Real-world Free-tier constraint engineering

It bridges IoT concepts with cloud infrastructure thinking.


-----------------------
🧹 Stop Sending Data
-----------------------

Press: *Ctrl + C*  in the terminal running the simulator. Blobs may continue for 1–2 minutes due to batching — this is normal.