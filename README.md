F1 Real-Time Telemetry & ECU Mapping System 🏎️📊
A high-performance monitoring dashboard designed to visualize real-time telemetry data. This project replicates the data flow of a professional racing team, processing inputs that typically originate from a vehicle's ECU (Engine Control Unit) and high-precision GNSS/GPS hardware.

📋 Project Overview
This system centralizes critical performance data from a Formula 1 car. In a production environment, the pipeline begins with telemetry hardware extracting frames from the CAN Bus (Controller Area Network) and geographic coordinates from a GPS module. These are transmitted via radio frequency or cellular IoT to a central server.

This version implements an Advanced Simulation Engine that replicates these data streams to validate UI responsiveness, low-latency rendering, and coordinate mapping.

🛠️ Technology Stack
Frontend (React)
Real-Time Data Visualization: Custom SVG gauges and dynamic Area Charts powered by Recharts to monitor speed and RPM trends.

Geospatial Mapping: A mathematical engine that converts raw GPS coordinates (Lat/Lon) into a 2D SVG vector space, allowing real-time tracking on the Monaco street circuit.

WebSockets: Bi-directional communication optimized for 20Hz (50ms) updates, ensuring zero perceived lag between the car and the dashboard.

Professional UX/UI: High-contrast "Mission Control" interface designed for race engineers.

Backend (FastAPI & Python)
FastAPI: High-performance framework utilized for managing WebSocket concurrency and API endpoints.

CAN Bus Simulator: An algorithmic engine that emulates engine fluid dynamics and mechanical variables (RPM vs. Speed ratios, Fuel consumption, and ERS deployment).

GPS Logic: A linear interpolation engine that generates trajectories based on real-world geographic waypoints, calculating rotation vectors for accurate vehicle orientation.

🛰️ Data Architecture & Big Data
The project is architected to handle massive real-time data streams:

Ingestion: Receives data frames simulating the J1939 standard (CAN Bus).

Processing: Real-time normalization of coordinates and physical value scaling.

Distribution: Structured JSON broadcasting via WebSockets to multiple clients.

🚀 Telemetry Features
Engine Dynamics: Monitoring of RPM (up to 18,000), Speed, and Core Temperature management.

Driver Inputs: Real-time analysis of Brake and Throttle pressure percentages.

Track Mapping: Automatic identification of circuit sectors (Sainte-Dévote, Casino, Tunnel, etc.).

Resource Management: Tracking of Fuel levels, ERS (Energy Recovery System), and Tyre/Brake temperatures.

🔧 Installation
Clone the repository:

Bash
git clone https://github.com/your-username/f1-telemetry-dashboard.git
Start the Simulation Engine (Python):

Bash
cd backend
pip install fastapi uvicorn
python main.py
Launch the Dashboard (React):

Bash
cd frontend
npm install
npm start
🏁 Roadmap
Direct integration with Arduino/ESP32 hardware for physical sensor reading.

TimescaleDB implementation for historical lap analysis and "Ghost Car" comparisons.

Driver Profile Management (Full CRUD system for login and race history).git