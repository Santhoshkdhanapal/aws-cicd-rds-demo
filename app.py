import os
import socket
import pymysql
from flask import Flask, jsonify

app = Flask(__name__)

def get_db():
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASS"],
        database=os.environ["DB_NAME"],
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True
    )

@app.route("/")
def index():
    conn = get_db()
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS visits (
                id INT AUTO_INCREMENT PRIMARY KEY,
                host VARCHAR(64),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        cur.execute("INSERT INTO visits (host) VALUES (%s)", (socket.gethostname(),))
        cur.execute("SELECT COUNT(*) AS total FROM visits")
        count = cur.fetchone()["total"]
    conn.close()
    return jsonify({
        "status": "Connected to Amazon RDS MySQL!",
        "version": "v1.0",
        "server": socket.gethostname(),
        "total_db_records": count
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
