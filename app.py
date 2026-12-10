from flask import Flask, render_template, request, jsonify
import sqlite3
import random
from data.race_prompt_bank import RACE_PROMPTS
from pathlib import Path
from datetime import datetime
from services.validation import validate_race_payload
from services.statistics import summarize as summarize_results
from services.leaderboard import personal_bests

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-secret-key"
DB_PATH = Path(__file__).with_name("typemaster.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS race_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_name TEXT NOT NULL,
                wpm INTEGER NOT NULL,
                accuracy REAL NOT NULL,
                place INTEGER NOT NULL,
                duration REAL NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

@app.route("/")
def index():
    return render_template("index.html")

@app.get("/api/prompt")
def random_prompt():
    difficulty = request.args.get("difficulty", "medium").lower()
    # Keep prompt lengths suitable for the selected race difficulty.
    limits = {"easy": (45, 78), "medium": (65, 105), "hard": (85, 140)}
    low, high = limits.get(difficulty, limits["medium"])
    choices = [p for p in RACE_PROMPTS if low <= len(p) <= high]
    return jsonify({"prompt": random.choice(choices or RACE_PROMPTS)})

@app.get("/api/leaderboard")
def leaderboard():
    with get_db() as db:
        rows = db.execute("""
            SELECT player_name, MAX(wpm) AS best_wpm,
                   MAX(accuracy) AS accuracy
            FROM race_results
            GROUP BY player_name
            ORDER BY best_wpm DESC, accuracy DESC
            LIMIT 10
        """).fetchall()
    return jsonify([dict(row) for row in rows])

@app.post("/api/results")
def save_result():
    data = request.get_json(silent=True) or {}
    try:
        validated = validate_race_payload(data)
        name = validated["name"]
        wpm = validated["wpm"]
        accuracy = validated["accuracy"]
        place = validated["place"]
        duration = validated["duration"]
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid race result"}), 400
    with get_db() as db:
        db.execute("""
            INSERT INTO race_results
            (player_name, wpm, accuracy, place, duration, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, wpm, accuracy, place, duration, datetime.utcnow().isoformat()))
    return jsonify({"saved": True})


@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "service": "TypeMaster", "version": 2})

@app.get("/api/stats")
def player_stats():
    name = str(request.args.get("name", "Player")).strip()[:18] or "Player"
    with get_db() as db:
        rows = db.execute("SELECT player_name, wpm, accuracy, place, duration FROM race_results WHERE player_name = ? ORDER BY id", (name,)).fetchall()
    results = [dict(row) for row in rows]
    return jsonify(summarize_results(results))

@app.get("/api/leaderboard/full")
def full_leaderboard():
    with get_db() as db:
        rows = db.execute("SELECT player_name, wpm, accuracy, place FROM race_results ORDER BY id DESC LIMIT 5000").fetchall()
    return jsonify(personal_bests([dict(row) for row in rows])[:25])


if __name__ == "__main__":
    init_db()
    app.run(debug=True)


# Lazy domain catalog endpoint for operational diagnostics.
from services.domain_catalog import list_domains
@app.get("/api/domains")
def api_domains():
    """List production domain engines available to the application."""
    domains = list_domains()
    return {"domains": domains, "count": len(domains)}
