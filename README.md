# Robotic Arm Telemetry

A simple backend to log live data (servo angles and temperature) from an Arduino robotic arm.

## How to run it
1. Install packages: `pip install -r requirements.txt`
2. Start the API: `uvicorn main:app --reload`
3. In a second terminal, start sending data: `python read_hardware.py`
4. View the data: Open http://127.0.0.1:8000/docs and test the `GET /telemetry/latest` endpoint.

## Real Hardware
Open `read_hardware.py` and uncomment the serial lines to connect your actual Arduino.