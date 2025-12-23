from flask import Flask, jsonify, render_template
import serial
import threading

app = Flask(__name__)
contador = 0

# Cambia COM3 por tu puerto
arduino = serial.Serial('COM3', 9600)

def leer_serial():
    global contador
    while True:
        if arduino.in_waiting:
            linea = arduino.readline().decode().strip()
            if linea.isdigit():
                contador = int(linea)

hilo = threading.Thread(target=leer_serial, daemon=True)
hilo.start()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/contador")
def get_contador():
    return jsonify({"contador": contador})

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,
        use_reloader=False
    )


