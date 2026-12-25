# Fitness Tracker Application

A Python-powered fitness dashboard adapted for browser access and deployment on Render.

## Features
- Log workouts and track activity duration.
- Estimate calories burned using activity MET values and body weight.
- Set a daily calorie-burn goal and view progress.
- Review and delete recent workout entries.
- Export workout history as CSV.
- JSON-based local storage; no external database required.

## Tech stack
Python 3.11, Flask, Gunicorn, HTML, CSS, JavaScript, JSON and CSV.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000.

## Deploy on Render (Free)
- Runtime: Python
- Build command: `pip install --no-cache-dir -r requirements.txt`
- Start command: `gunicorn --workers 1 --threads 2 --timeout 120 --bind 0.0.0.0:$PORT app:app`
- Health check path: `/health`
- Plan: Free

## API
- `GET /` dashboard
- `GET /health` health check
- `GET /api/data` profile and workout history
- `POST /api/profile` update weight and daily goal
- `POST /api/workouts` add workout
- `DELETE /api/workouts/<id>` delete workout
- `GET /api/export` download CSV

## Storage note
Render Free web services have an ephemeral filesystem. JSON records may be lost when the service restarts, redeploys or its instance is replaced. This setup intentionally avoids paid databases and paid persistent disks; use it as a demo, not as the sole copy of important health records. Export CSV regularly.
