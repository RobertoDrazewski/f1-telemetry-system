class FIAAnalyst:
    @staticmethod
    def get_predictions(data):
        alerts = []
        suggestions = []
        
        # Lógica de Mantenimiento (Auto)
        if data['engine']['temp'] > 105:
            alerts.append("ENGINE OVERHEAT: Switch to Strat 2")
        if data['brakes']['FL'] > 650:
            alerts.append("BRAKE WEAR CRITICAL: Front Left")
        
        # Lógica de Pilotaje (Conductor)
        if data['driver']['g_force'] > 4.5:
            suggestions.append("High G-Load: Smooth out Turn 6 entry")
        else:
            suggestions.append("Optimal cornering speed maintained")

        # Cálculo de Score de conducción
        score = 95 - (data['driver']['brake'] * 0.5) # Penaliza frenadas innecesarias
        
        return {
            "alerts": alerts if alerts else ["All systems nominal"],
            "suggestions": suggestions,
            "driving_score": int(score),
            "maintenance_eta": f"Pit Window: {round(data['engine']['fuel'] / 1.5)} Laps remaining",
            "optimization": "AI Recommendation: Late apex on Sainte-Dévote (+0.12s)"
        }