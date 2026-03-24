from flask import Flask, request, jsonify
import sqlite3
import os

app = Flask(__name__)
DB_FILE = "arduinodb.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            temperature REAL,
            humidity REAL
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route('/update', methods=['GET'])
def receive_sensor_data():
    # Arduino sends data via ?temp=xx&humd=xx
    temp = request.args.get('temp')
    humd = request.args.get('humd')
    if temp is None or humd is None:
        return jsonify({"error": "Missing temp or humd query parameters"}), 400
    
    try:
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO sensors (temperature, humidity)
            VALUES (?, ?)
        """, (float(temp), float(humd)))
        conn.commit()
        conn.close()
        return "OK", 200
    except Exception as e:
        return str(e), 500

@app.route('/health', methods=['GET'])
def health_check():
    return "healthy", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
