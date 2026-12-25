# Fitness Tracker Application

A Python-powered fitness dashboard adapted for browser access and deployed on Render.

## Live application

**Open the deployed app:** https://fitness-tracker-application-7zmz.onrender.com

The application is hosted using Render's Free web service plan. The first request may take a little longer if the free instance has been idle and needs to start.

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
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000.

## Deploy on Render

This repository is configured for Render's **Free** web service plan.

- **Service name:** `fitness-tracker-application`
- **Runtime:** Python
- **Region:** Singapore
- **Build command:** `pip install --no-cache-dir -r requirements.txt`
- **Start command:** `gunicorn --workers 1 --threads 2 --timeout 120 --bind 0.0.0.0:$PORT app:app`
- **Health check path:** `/health`
- **Auto-deploy:** Enabled for updates to the `main` branch

### Deploy your own copy
1. Fork or clone this repository to your GitHub account.
2. In Render, create a new **Web Service** and connect the repository.
3. Select the Free instance plan and Python runtime.
4. Enter the build command, start command and health check path listed above.
5. Deploy the service. Render will provide a public `.onrender.com` URL.

## API
- `GET /` — dashboard
- `GET /health` — health check
- `GET /api/data` — profile and workout history
- `POST /api/profile` — update weight and daily goal
- `POST /api/workouts` — add workout
- `DELETE /api/workouts/<id>` — delete workout
- `GET /api/export` — download CSV

## Storage and free-plan limitations

The app stores its data in a local JSON file and does not use an external database. Render Free web services use an ephemeral filesystem, so workout and profile records may be lost when the service restarts, redeploys or its instance is replaced. Free instances may also spin down after inactivity, which can make the first visit slower.

This deployment is configured without paid databases or persistent disks. Treat it as a demo rather than the sole copy of important health or workout records, and export your workout history as CSV regularly.
