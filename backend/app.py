from flask import Flask, request, jsonify, abort
from flask_cors import CORS
from dotenv import load_dotenv
import db

load_dotenv()

app = Flask(__name__)
CORS(app)


@app.route('/tasks', methods=['GET'])
def get_tasks():
    conn = db.get_conn()
    try:
        cur = conn.cursor()
        cur.execute("SELECT id, title, done FROM tasks ORDER BY id")
        rows = cur.fetchall()
        cur.close()
    finally:
        conn.close()
    return jsonify([{'id': r[0], 'title': r[1], 'done': r[2]} for r in rows])


@app.route('/tasks', methods=['POST'])
def create_task():
    data = request.get_json() or {}
    title = (data.get('title') or '').strip()
    if not title:
        abort(400)
    conn = db.get_conn()
    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO tasks (title, done) VALUES (%s, %s) RETURNING id, title, done",
            (title, False),
        )
        row = cur.fetchone()
        conn.commit()
        cur.close()
    finally:
        conn.close()
    return jsonify({'id': row[0], 'title': row[1], 'done': row[2]}), 201


@app.route('/tasks/<int:task_id>', methods=['PATCH'])
def update_task(task_id):
    data = request.get_json() or {}
    done = data.get('done')
    conn = db.get_conn()
    try:
        cur = conn.cursor()
        cur.execute(
            "UPDATE tasks SET done=%s WHERE id=%s RETURNING id, title, done",
            (done, task_id),
        )
        row = cur.fetchone()
        conn.commit()
        cur.close()
    finally:
        conn.close()
    if row is None:
        abort(404)
    return jsonify({'id': row[0], 'title': row[1], 'done': row[2]})


@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    conn = db.get_conn()
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM tasks WHERE id=%s RETURNING id", (task_id,))
        row = cur.fetchone()
        conn.commit()
        cur.close()
    finally:
        conn.close()
    if row is None:
        abort(404)
    return jsonify({'message': 'deleted'})


if __name__ == '__main__':
    app.run(debug=True)
