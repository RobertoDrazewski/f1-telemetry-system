import random
import time

class F1Simulator:
    def __init__(self):
        # RUTA REAL DETALLADA DE MÓNACO
        # He ajustado los puntos para que sigan el asfalto exacto
        self.route = [
            {"lat": 43.7345, "lon": 7.4215}, {"lat": 43.7350, "lon": 7.4218}, # Meta -> Sta Devote
            {"lat": 43.7360, "lon": 7.4225}, {"lat": 43.7368, "lon": 7.4235}, # Beau Rivage
            {"lat": 43.7375, "lon": 7.4245}, {"lat": 43.7377, "lon": 7.4252}, # Massenet
            {"lat": 43.7378, "lon": 7.4258}, {"lat": 43.7376, "lon": 7.4268}, # Casino
            {"lat": 43.7373, "lon": 7.4275}, {"lat": 43.7370, "lon": 7.4279}, # Mirabeau Haute
            {"lat": 43.7368, "lon": 7.4282}, {"lat": 43.7365, "lon": 7.4284}, # Loews Hairpin (Lento)
            {"lat": 43.7362, "lon": 7.4285}, {"lat": 43.7360, "lon": 7.4290}, # Mirabeau Bas
            {"lat": 43.7358, "lon": 7.4295}, {"lat": 43.7365, "lon": 7.4305}, # Portier -> Tunnel
            {"lat": 43.7375, "lon": 7.4315}, {"lat": 43.7380, "lon": 7.4320}, # Tunnel (Rápido)
            {"lat": 43.7385, "lon": 7.4325}, {"lat": 43.7378, "lon": 7.4305}, # Salida Tunnel
            {"lat": 43.7372, "lon": 7.4288}, {"lat": 43.7365, "lon": 7.4278}, # Nouvelle Chicane
            {"lat": 43.7360, "lon": 7.4270}, {"lat": 43.7355, "lon": 7.4264}, # Tabac
            {"lat": 43.7350, "lon": 7.4258}, {"lat": 43.7348, "lon": 7.4253}, # Piscine 1
            {"lat": 43.7345, "lon": 7.4248}, {"lat": 43.7343, "lon": 7.4246}, # Piscine 2
            {"lat": 43.7342, "lon": 7.4245}, {"lat": 43.7338, "lon": 7.4238}, # Piscine Salida
            {"lat": 43.7335, "lon": 7.4230}, {"lat": 43.7334, "lon": 7.4225}, # Rascasse (Lento)
            {"lat": 43.7338, "lon": 7.4220}, {"lat": 43.7341, "lon": 7.4217}, # Anthony Noghes
        ]
        self.step = 0
        self.fuel = 100.0
        self.lap = 1
        self.start_time = time.time()
        self.last_lap_time = 0.0

    def update_telemetry(self):
        # Avanzar en la ruta
        self.step += 1
        if self.step >= len(self.route):
            self.step = 0
            self.lap += 1
            self.last_lap_time = round(time.time() - self.start_time, 3)
            self.start_time = time.time()

        pos = self.route[self.step]
        
        # --- Lógica de Comportamiento F1 ---
        # Identificamos zonas lentas (Hairpin, Rascasse, Chicane)
        slow_zones = [1, 5, 10, 11, 13, 15, 16] 
        fast_zones = [0, 3, 8, 9] # Rectas y Túnel
        
        if self.step in slow_zones:
            speed = random.randint(45, 85)
            rpm = random.randint(8000, 10500)
            throttle = random.randint(10, 30)
            brake = random.randint(60, 95)
        elif self.step in fast_zones:
            speed = random.randint(280, 325)
            rpm = random.randint(13500, 14800)
            throttle = 100
            brake = 0
        else:
            speed = random.randint(160, 240)
            rpm = random.randint(11000, 13000)
            throttle = random.randint(70, 90)
            brake = 0

        # Desgaste de combustible (0.1% por cada actualización de posición)
        self.fuel = max(0, self.fuel - 0.01)
        
        return {
            "engine": {
                "speed": speed,
                "rpm": rpm,
                "temp": round(102 + random.uniform(0, 4), 1),
                "fuel": round(self.fuel, 2),
                "ers": round(random.uniform(60, 98), 1)
            },
            "driver": {
                "throttle": throttle, 
                "brake": brake
            },
            "tires": {
                "FL": round(100 - (self.lap * 1.2), 1),
                "FR": round(100 - (self.lap * 1.1), 1),
                "RL": round(100 - (self.lap * 0.9), 1),
                "RR": round(100 - (self.lap * 0.9), 1)
            },
            "brakes": {
                "FL": random.randint(300, 750) if brake > 0 else 200,
                "FR": random.randint(300, 750) if brake > 0 else 200,
                "RL": random.randint(250, 600) if brake > 0 else 180,
                "RR": random.randint(250, 600) if brake > 0 else 180
            },
            "gps": pos,
            "session": {
                "lap": self.lap,
                "last_lap": self.last_lap_time if self.last_lap_time > 0 else 74.821,
                "elapsed": round(time.time() - self.start_time, 1)
            }
        }