from flask import Flask, request, jsonify
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

PORT = os.getenv("PORT")

@app.route("/")
def home():
    return "API Calculadora funcionando"

@app.route("/sumar")
def sumar():
    num1 = float(request.args.get("num1"))
    num2 = float(request.args.get("num2"))
    resultado = num1 + num2
    return jsonify({"resultado": resultado})

@app.route("/restar")
def restar():
    num1 = float(request.args.get("num1"))
    num2 = float(request.args.get("num2"))
    resultado = num1 - num2
    return jsonify({"resultado": resultado})

if __name__ == "__main__":
    app.run(port=PORT)
