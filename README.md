# ESP32 AIoT Sensor Dashboard

A complete, dual-environment AIoT local project built with **Python, Flask, SQLite3, and Streamlit**. 

This system acts as a local telemetry server and visualization dashboard for ESP32 and DHT-11 IoT sensors. It contains two isolated workflows: one specifically built for **software-level simulations**, and one built for **real-world Arduino ESP32 hardware interactions**.

## 🚀 Features
1. **Mock Environment (`simulated_esp32/`)**: Simulates a physical ESP32 sending fake temperature, humidity, and metadata over an HTTP POST API. Great for UI/UX testing without physical hardware.
2. **Real Environment (`real_esp32/`)**: Tailored precisely to interact with the standard `esp32_to_sqlite.ino` script. Exposes a lightweight `GET /update` endpoint capable of digesting Arduino Wi-Fi queries over a local network.
3. **Beautiful Dashboard**: Instantly visualizes historical sensor data, connection KPIs, and dynamic line charts through `Streamlit`.

---

## 📂 Repository Structure

```text
├── venv/                       # Built-in Virtual Environment
├── requirements.txt            # Python dependencies
├── DEVELOPMENT_LOG.md          # Log of system iterations
│
├── simulated_esp32/            # [Simulation Workflow]
│   ├── esp32_sim.py            # Generates mock data via POST request
│   ├── server.py               # Flask backend (POST /sensor)
│   ├── streamlit_app.py        # Streamlit graphical dashboard
│   └── aiotdb.db               # SQLite database for simulation
│
└── real_esp32/                 # [Hardware Workflow]
    ├── esp32_to_sqlite.ino     # Arduino sketch (C++) for real ESP32
    ├── server.py               # Flask backend (GET /update)
    ├── streamlit_app.py        # Streamlit graphical dashboard
    └── arduinodb.db            # SQLite database for hardware
```

---

## 🛠 Prerequisites and Installation

All backend and frontend applications run inside a local python virtual environment.

1. **Activate the Virtual Environment**:
   ```powershell
   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   ```

2. **Install Requirements (If not already installed)**:
   ```powershell
   pip install -r requirements.txt
   ```

---

## ▶️ Usage

### Option A: Running the Real ESP32 Environment (Hardware)
Use this if you have an ESP32 plugged in and correctly flashed with the `esp32_to_sqlite.ino` script.

1. Open a new terminal and start the **Flask Server**:
   ```powershell
   cd real_esp32
   ..\venv\Scripts\python.exe server.py
   ```
   *(Ensure your laptop's Wi-Fi IPv4 address matches the URL set in your Arduino IDE, e.g., `http://192.168.0.111:5000/update`)*

2. Open another terminal and start the **Streamlit Dashboard**:
   ```powershell
   cd real_esp32
   ..\venv\Scripts\streamlit.exe run streamlit_app.py
   ```

3. Ensure your Arduino is powered on. Real-time metrics will render on `http://localhost:8501`.

---

### Option B: Running the Simulated Environment (Software)
Use this if you just want to monitor randomly generated data locally.

1. Open a terminal and start the **Flask Server**:
   ```powershell
   cd simulated_esp32
   ..\venv\Scripts\python.exe server.py
   ```

2. Open another terminal and start the **Streamlit Dashboard**:
   ```powershell
   cd simulated_esp32
   ..\venv\Scripts\streamlit.exe run streamlit_app.py
   ```

3. Open a third terminal to start the **ESP32 Simulator**:
   ```powershell
   cd simulated_esp32
   ..\venv\Scripts\python.exe esp32_sim.py
   ```

---

## 🌐 API Endpoints Reference

### Real Hardware API (`real_esp32/server.py`)
- `GET /health` : Returns 200 OK identifying a healthy server.
- `GET /update?temp={float}&humd={float}` : Primary ingestion endpoint mapped for C++ `HTTPClient` GET bindings.

### Simulated Software API (`simulated_esp32/server.py`)
- `GET /health` : Returns 200 OK identifying a healthy server.
- `POST /sensor` : Ingestion path taking standard application/json containing `{temperature, humidity, device_id, wifi_rssi, wifi_ssid}`.
