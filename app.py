from flask import Flask, jsonify
import psycopg2
import os

app = Flask(__name__)

def get_db_connection():
    return psycopg2.connect(
        host=os.environ.get('DB_HOST', 'db'),
        database=os.environ.get('DB_NAME', 'mydb'),
        user=os.environ.get('DB_USER', 'postgres'),
        password=os.environ.get('DB_PASSWORD', 'password123')
    )

@app.route('/health')
def health():
    return "OK", 200

@app.route('/api/data')
def get_data():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT 1;')
    cur.close()
    conn.close()
    return jsonify({"status": "connected"})

@app.route('/api/items/count')
def get_items_count():
    # Для теста просто возвращаем количество записей из БД
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*) FROM items;')
    count = cur.fetchone()[0]
    cur.close()
    conn.close()
    return jsonify(count)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)