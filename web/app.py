from flask import Flask
import psycopg2
import os
import time

app = Flask(__name__)

def get_connection():
    return psycopg2.connect(
        host=os.environ['DB_HOST'],
        database=os.environ['DB_NAME'],
        user=os.environ['DB_USER'],
        password=os.environ['DB_PASSWORD']
    )

@app.route("/")
def index():

    time.sleep(2)

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM usuarios")

    rows = cur.fetchall()

    html = "<h1>Usuarios cadastrados</h1>"

    for row in rows:
        html += f"<p>{row[0]} - {row[1]} - {row[2]}</p>"

    cur.close()
    conn.close()

    return html


app.run(host="0.0.0.0", port=5000)