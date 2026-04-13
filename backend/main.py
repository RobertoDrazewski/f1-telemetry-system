import asyncio
import json
import math
import time
import uvicorn
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# Trayectoria real GPS de Mónaco
MONACO_GPS_POINTS = [
    [43.7345, 7.4215], [43.7362, 7.4223], [43.7375, 7.4248], [43.7390, 7.4275],
    [43.7393, 7.4285], [43.7385, 7.4295], [43.7375, 7.4298], [43.7368, 7.4300],
    [43.7365, 7.4315], [43.7375, 7.4335], [43.7385, 7.4365], [43.7370, 7.4355],
    [43.7355, 7.4345], [43.7345, 7.4340], [43.7335, 7.4340], [43.7328, 7.4335],
    [43.7332, 7.4315], [43.7345, 7.4215]
]

class TelemetryEngine:
    def __init__(self):
        self.start_time = time.time()
        self.lap_duration = 75.0  # Segundos por vuelta

    def generate(self):
        elapsed = time.time() - self.start_time
        progress = (elapsed % self.lap_duration) / self.lap_duration
        
        # Interpolación de posición exacta
        n = len(MONACO_GPS_POINTS)
        float_idx = progress * (n - 1)
        idx = int(float_idx)
        next_idx = (idx + 1) % n
        ratio = float_idx - idx
        
        lat = MONACO_GPS_POINTS[idx][0] + (MONACO_GPS_POINTS[next_idx][0] - MONACO_GPS_POINTS[idx][0]) * ratio
        lon = MONACO_GPS_POINTS[idx][1] + (MONACO_GPS_POINTS[next_idx][1] - MONACO_GPS_POINTS[idx][1]) * ratio

        # Dinámica simulada básica
        speed = 180 + 110 * math.sin(progress * math.pi * 6) 
        throttle = int(100 if speed > 220 else max(0, 100 * math.sin(elapsed)))
        brake = int(20 if throttle < 10 else 0)
        
        return {
            "type": "telemetry",
            "data": {
                "engine": {
                    "speed": int(speed),
                    "rpm": int(9000 + (speed * 20)),
                    "temp": 102.5, "fuel": max(0, 98 - (elapsed * 0.01)), "ers": 80
                },
                "driver": {
                    "throttle": throttle,
                    "brake": brake,
                    "steering": math.sin(progress * 30) * 40,
                    "gear": int(speed // 40) + 1
                },
                "tires": {"FL": 92, "FR": 92, "RL": 94, "RR": 94},
                "brakes": {"FL": 400, "FR": 400, "RL": 350, "RR": 350},
                "gps": {"lat": lat, "lon": lon},
                "session": {
                    "lap": int(elapsed // self.lap_duration) + 1,
                    "elapsed": elapsed % self.lap_duration
                }
            }
        }

@app.websocket("/ws/telemetry")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    engine = TelemetryEngine()
    
    # ENVIAR LA PISTA EXACTA AL CONECTAR
    # Usamos los mismos puntos GPS que usa el motor para interpolar
    await websocket.send_text(json.dumps({
        "type": "track_layout",
        "points": MONACO_GPS_POINTS
    }))
    
    try:
        while True:
            await websocket.send_text(json.dumps(engine.generate()))
            await asyncio.sleep(0.05) # 20Hz
    except WebSocketDisconnect:
        pass

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)