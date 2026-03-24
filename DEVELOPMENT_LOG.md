# Development Log

## Overview
This document serves as a development log tracking the creation and evolution of the **ESP32 AIoT Sensor Dashboard** project. The project was built interactively and incrementally through a series of conversation steps, starting from a basic simulated environment to a fully isolated simulated and real-device tracking system.

---

## Timeline & Milestones

### Phase 1: Initial Setup & ESP32 Simulation
**Objective**: Build a complete, locally running AIoT demo in Python without relying on external network simulations or actual hardware.
- **Actions Completed**:
  - Created an isolated Python virtual environment (`venv`).
  - Generated `requirements.txt` containing dependencies (`flask`, `streamlit`, `requests`, `pandas`).
  - Developed `esp32_sim.py` to act as a mock ESP32 device sending HTTP POST requests with fake DHT11 data (temperature, humidity) and Wi-Fi metadata (RSSI, SSID).
  - Developed `server.py` using Flask to receive data at `/sensor` and store it in a SQLite database (`aiotdb.db`). Also implemented a `/health` endpoint.
  - Developed `streamlit_app.py` to read the SQLite database and display KPIs, data tables, and line charts.
- **Issues Encountered & Resolved**: 
  - Ran into a `500 Internal Server Error` caused by a database schema conflict (missing `device_id` column in an older database file). Fixed by clearing the old `aiotdb.db` and allowing Flask to recreate it with the correct schema.
  - Successfully verified end-to-end data pipeline (`esp32_sim.py` -> `server.py` -> `aiotdb.db` -> `streamlit_app.py`).

### Phase 2: Refactoring & Architecture Splitting
**Objective**: Separate the project into two clearly defined workflows based on user feedback. One workflow for generating and displaying automated random data, and another exclusively for connecting to a real ESP32 (Arduino).
- **Actions Completed**:
  - Shut down all actively running simulated processes safely.
  - Created two separate directories (`simulated_esp32` and `real_esp32`).
  - Moved the simulation logic (`server.py`, `streamlit_app.py`, `esp32_sim.py`) into the `simulated_esp32/` directory to preserve the mock workflow.
  - **Real ESP32 Customization**: 
    - Copied and modified `server.py` into the `real_esp32/` folder.
    - Updated the Flask endpoint to route to `GET /update` instead of `POST /sensor` to strictly match the Arduino payload format built in the user's `esp32_to_sqlite.ino`. (e.g., parsing `?temp=xx&humd=xx`).
    - Updated Streamlit frontend in `real_esp32/` to cleanly read from a dedicated `arduinodb.db`.

### Phase 3: Validation and Finalization
**Objective**: Verify both systems operate successfully and independently.
- **Actions Completed**:
  - Stood up the `simulated_esp32` framework and verified automated data pipelines.
  - Shutdown the `simulated_esp32` framework and transitioned to the `real_esp32` environment.
  - Deployed `real_esp32/server.py` on Host `0.0.0.0` Port `5000` to allow local-network connections.
  - Deployed `real_esp32/streamlit_app.py` on Port `8501`.
- **Result**: Successfully captured actual ESP32 HTTP GET requests (`"GET /update?temp=29&humd=64 HTTP/1.1" 200`) in the Flask logs, cementing the successful integration of real hardware.

---

## File Structure & Role Summary
- `venv/`: The shared Python virtual environment handling all dependencies.
- `requirements.txt`: Master dependencies list.
- `simulated_esp32/`: Self-contained simulated device workflow (Python `requests` POST).
- `real_esp32/`: The physical production workflow ready for real Arduino (C++) GET requests based on `esp32_to_sqlite.ino`.
