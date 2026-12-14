import os
import time
import mysql.connector

from flask import Flask, render_template, request, redirect

app = Flask(__name__)


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "db"),
        user=os.getenv("DB_USER", "taskuser"),
        password=os.environ["DB_PASSWORD"],
        database=os.getenv("DB_NAME", "taskdb")
    )


def initialize_database():
    for attempt in range(10):
        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    task_name VARCHAR(200) NOT NULL,
                    status VARCHAR(50) DEFAULT 'Pending'
                )
            """)

            conn.commit()
            cursor.close()
            conn.close()
            return

        except mysql.connector.Error:
            if attempt == 9:
                raise
            time.sleep(2)


@app.route("/")
def home():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, task_name, status FROM tasks ORDER BY id"
    )

    tasks = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add_task():
    task = request.form["task"].strip()

    if task:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO tasks (task_name) VALUES (%s)",
            (task,)
        )

        conn.commit()
        cursor.close()
        conn.close()

    return redirect("/")


@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET status = %s WHERE id = %s",
        ("Completed", task_id)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return redirect("/")


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = %s",
        (task_id,)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return redirect("/")


initialize_database()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)