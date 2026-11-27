import os

from flask import Flask, jsonify

app = Flask(__name__)

VERSION = os.getenv("APP_VERSION", "v1")


@app.get("/")
def index():
    if VERSION == "v2":
        message = "Canary version - new release"
    else:
        message = "Stable version - current release"

    return jsonify({
        "version": VERSION,
        "message": message
    })


@app.get("/health")
def health():
    return jsonify({
        "status": "ok",
        "version": VERSION
    }), 200


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )
