from flask import Flask
import math

app = Flask(__name__)

@app.route("/health")
def health():
    return {"status": "ok"}, 200

@app.route("/estres")
def estres():
    # Cálculo simple para forzar uso de CPU y verlo en Grafana
    total = sum(math.sqrt(i) for i in range(500_000))
    return {"status": "estres completado", "resultado": total}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)