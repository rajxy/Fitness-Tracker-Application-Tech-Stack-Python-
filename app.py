import csv
import io
import json
import os
from datetime import date, datetime
from pathlib import Path

from flask import Flask, jsonify, make_response, render_template, request

app = Flask(__name__)
DATA_FILE = Path(os.environ.get("FITNESS_DATA_FILE", "fitness_data.json"))

# Approximate MET values; calories = MET x 3.5 x weight(kg) / 200 x minutes.
MET = {
    "Walking": 3.5, "Running": 9.8, "Cycling": 7.5, "Swimming": 8.0,
    "Strength training": 5.0, "Yoga": 2.5, "Football": 7.0,
    "Basketball": 6.5, "Dancing": 5.5, "Other": 4.0
}

def load_data():
    if DATA_FILE.exists():
        try:
            data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
            return {"profile": data.get("profile", {"weight": 70, "goal": 500}), "workouts": data.get("workouts", [])}
        except (json.JSONDecodeError, OSError):
            pass
    return {"profile": {"weight": 70, "goal": 500}, "workouts": []}

def save_data(data):
    DATA_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/health")
def health():
    return jsonify(status="ok")

@app.get("/api/data")
def get_data():
    return jsonify(load_data())

@app.post("/api/profile")
def update_profile():
    payload = request.get_json(silent=True) or {}
    try:
        weight = float(payload.get("weight", 70))
        goal = int(payload.get("goal", 500))
        if not 25 <= weight <= 300 or not 50 <= goal <= 10000:
            raise ValueError()
    except (TypeError, ValueError):
        return jsonify(error="Enter a valid weight (25–300 kg) and daily goal (50–10000 kcal)."), 400
    data = load_data()
    data["profile"] = {"weight": weight, "goal": goal}
    save_data(data)
    return jsonify(data["profile"])

@app.post("/api/workouts")
def add_workout():
    payload = request.get_json(silent=True) or {}
    try:
        activity = str(payload.get("activity", "Other"))
        minutes = int(payload.get("minutes", 0))
        workout_date = str(payload.get("date", date.today().isoformat()))
        if activity not in MET or not 1 <= minutes <= 1440:
            raise ValueError()
        datetime.strptime(workout_date, "%Y-%m-%d")
    except (TypeError, ValueError):
        return jsonify(error="Please enter a valid activity, duration and date."), 400
    data = load_data()
    weight = float(data["profile"].get("weight", 70))
    calories = round(MET[activity] * 3.5 * weight / 200 * minutes)
    item = {"id": int(datetime.now().timestamp() * 1000), "activity": activity,
            "minutes": minutes, "date": workout_date, "calories": calories}
    data["workouts"].append(item)
    save_data(data)
    return jsonify(item), 201

@app.delete("/api/workouts/<int:workout_id>")
def delete_workout(workout_id):
    data = load_data()
    data["workouts"] = [w for w in data["workouts"] if int(w.get("id", 0)) != workout_id]
    save_data(data)
    return jsonify(success=True)

@app.get("/api/export")
def export_csv():
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=["date", "activity", "minutes", "calories"])
    writer.writeheader()
    for workout in load_data()["workouts"]:
        writer.writerow({key: workout.get(key, "") for key in writer.fieldnames})
    response = make_response(output.getvalue())
    response.headers["Content-Type"] = "text/csv"
    response.headers["Content-Disposition"] = "attachment; filename=fitness-workouts.csv"
    return response

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
