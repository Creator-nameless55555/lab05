#!/usr/bin/env python3
import os
import sys
from flask import Flask, jsonify

# Создаем веб-приложение Flask
app = Flask(__name__)

@app.route('/')
def hello():
    """Этот обработчик ответит на команду curl"""
    return jsonify({
        "message": "Hello AppSec World from Docker Compose!",
        "user": os.getenv("USER", "Unknown"),
        "hostname": os.getenv("HOSTNAME", "Unknown"),
        "python_version": sys.version,
        "secure_status": "Running as Non-Root User"
    })

if __name__ == "__main__":
    # Важно: host='0.0.0.0' нужен, чтобы сервер был виден снаружи контейнера
    print("Starting Flask server on port 8000...")
    app.run(host='0.0.0.0', port=8000)
