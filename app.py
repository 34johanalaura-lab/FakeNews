import os
from flask import Flask, request, jsonify, send_from_directory
import requests
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, static_folder="static")
app.config["MAX_CONTENT_LENGTH"] = 12 * 1024 * 1024

@app.get("/")
def home():
    return send_from_directory("static", "index.html")

@app.post("/analyze-image")
def analyze_image():
    api_user = os.getenv("SIGHTENGINE_API_USER")
    api_secret = os.getenv("SIGHTENGINE_API_SECRET")
    if not api_user or not api_secret:
        return jsonify(error="Faltan las credenciales de Sightengine en el archivo .env."), 500

    uploaded = request.files.get("image")
    if not uploaded:
        return jsonify(error="No se recibió ninguna imagen."), 400

    allowed = {"image/jpeg", "image/png", "image/webp", "image/gif", "image/avif"}
    if uploaded.mimetype not in allowed:
        return jsonify(error="Formato no admitido. Usa JPG, PNG, WEBP, GIF o AVIF."), 400

    try:
        response = requests.post(
            "https://api.sightengine.com/1.0/check.json",
            data={
                "models": "genai",
                "api_user": api_user,
                "api_secret": api_secret,
            },
            files={"media": (uploaded.filename, uploaded.stream, uploaded.mimetype)},
            timeout=60,
        )
        response.raise_for_status()
        result = response.json()
        if result.get("status") != "success":
            return jsonify(error="Sightengine no pudo procesar la imagen. Revisa tu cuenta y el límite de uso."), 502
        score = result.get("type", {}).get("ai_generated")
        if score is None:
            return jsonify(error="El servicio no devolvió una puntuación de IA."), 502
        return jsonify(ai_generated=float(score))
    except requests.RequestException:
        return jsonify(error="No fue posible conectar con Sightengine. Comprueba tu conexión e inténtalo otra vez."), 502
    except (ValueError, TypeError):
        return jsonify(error="La respuesta del servicio no tuvo el formato esperado."), 502

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
