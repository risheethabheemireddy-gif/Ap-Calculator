"""AP Sum Calculator server: validates input, computes, stores and returns results."""
import math
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, jsonify, request

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "database" / "ap.db"
MAX_N = 1_000_000_000
MAX_TERM = 1e15

app = Flask(__name__, static_folder=str(ROOT / "client"), static_url_path="")


def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the table from the schema script if it does not exist."""
    with closing(connect()) as conn:
        conn.executescript((ROOT / "database" / "schema.sql").read_text())


def ap_sum(n, a, l):
    """S = n(a + l) / 2"""
    return n * (a + l) / 2


def validate(data):
    """Return (n, a, l), or raise ValueError with a message for the user."""
    if not isinstance(data, dict):
        raise ValueError("Send a JSON object with n, a and l.")
    n = data.get("n")
    # type() is used because bool is a subclass of int
    if type(n) is not int or not 0 < n <= MAX_N:
        raise ValueError(f"n must be a whole number from 1 to {MAX_N}.")
    terms = []
    for key in ("a", "l"):
        value = data.get(key)
        if type(value) not in (int, float) or not (
                -MAX_TERM <= value <= MAX_TERM and math.isfinite(value)):
            raise ValueError(f"{key} must be a number between -1e15 and 1e15.")
        terms.append(float(value))
    if n == 1 and terms[0] != terms[1]:
        raise ValueError("With one term, the first and last terms must be equal.")
    return n, terms[0], terms[1]


@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.post("/api/calculate")
def calculate():
    try:
        n, a, l = validate(request.get_json(silent=True))
    except ValueError as error:
        return jsonify(error=str(error)), 400
    total = ap_sum(n, a, l)
    try:
        # "with conn" commits; closing() releases the file
        with closing(connect()) as conn, conn:
            row_id = conn.execute(
                "INSERT INTO ap_calculations (num_terms, first_term, last_term, ap_sum)"
                " VALUES (?, ?, ?, ?)", (n, a, l, total)).lastrowid
    except sqlite3.Error:
        return jsonify(error="Could not save to the database."), 500
    steps = [
        "S = n(a + l) / 2",
        f"S = {n} * ({a:.15g} + ({l:.15g})) / 2",
        f"S = {n * (a + l):.15g} / 2",
        f"S = {total:.15g}",
    ]
    return jsonify(id=row_id, sum=total, steps=steps, saved=True), 201


@app.get("/api/history")
def history():
    try:
        with closing(connect()) as conn:
            rows = conn.execute(
                "SELECT * FROM ap_calculations ORDER BY id DESC LIMIT 50").fetchall()
    except sqlite3.Error:
        return jsonify(error="Could not read the database."), 500
    return jsonify([dict(row) for row in rows])


init_db()

if __name__ == "__main__":
    app.run(port=5000)
