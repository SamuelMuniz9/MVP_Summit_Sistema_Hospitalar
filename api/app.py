from flask import Flask, jsonify, request
from flask_cors import CORS  # importar
import sqlite3
import time


app = Flask(__name__)
CORS(app) # permite que outras paginas outras portas façam requisiçoes a esta API,em um mvp tudo bem, mas se recomenda deixar esse acesso controlado. 
DB = "dados.db"

def criar_tabela():
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS sinais (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        device_id TEXT,
                        batimento INTEGER,
                        temperatura REAL,
                        timestamp TEXT)''')
    conn.commit()
    conn.close()


@app.route("/dashboard")
def index():
    return ("index.html")  # Vai abrir o HTML

@app.route("/enviar", methods=["POST"])
def receber_dados():
    data = request.json
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO sinais (device_id, batimento, temperatura, timestamp) VALUES (?, ?, ?, ?)",
                   (data["device_id"], data["batimento"], data["temperatura"], time.strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()
    return jsonify({"status": "ok"})

@app.route("/dados", methods=["GET"])
def listar_dados():
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute("SELECT device_id, batimento, temperatura, timestamp FROM sinais ORDER BY id DESC LIMIT 10")
    rows = cursor.fetchall()
    conn.close()
    return jsonify([{"device_id": r[0], "batimento": r[1], "temperatura": r[2], "timestamp": r[3]} for r in rows])

if __name__ == "__main__":
    criar_tabela()
    app.run(debug=True) # isso aqui faz com que inicio o servidor no endereço local, apenas o computador onde este o codigo consegue, acessar a API
