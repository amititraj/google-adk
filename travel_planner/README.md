# Travel Planner

> Small AI-driven travel planning app — agents, models, and utilities.

## Project layout

```
.
├─ app.py
├─ requirements.txt
├─ agents/
│   ├─ __init__.py
│   ├─ travel_plan_agent.py
│   └─ detail_plan_agent.py
├─ models/
│   ├─ __init__.py
│   └─ trip_plan.py
├─ utility/
│   ├─ __init__.py
│   └─ logging.py
└─ log/
```

## What each file/folder does

- `app.py`: Application entrypoint (starts the app or CLI). Run this to start the main flow of the project.
- `requirements.txt`: Python dependencies — install with `pip install -r requirements.txt`.
- `agents/`: Contains agent implementations that coordinate planning logic.
  - `travel_plan_agent.py`: Primary agent that composes or orchestrates trip plans.
  - `detail_plan_agent.py`: Secondary agent focused on detailed/day-by-day planning.
- `models/`:
  - `trip_plan.py`: Data models and classes representing trips, days, activities, and serialization.
- `utility/`:
  - `logging.py`: Centralized logging configuration and helpers used across the project.
- `log/`: Runtime logs (git-ignored in normal setups).

## Demo

- `demo/`: Contains a short walkthrough video demonstrating how the application works. See the `demo/` folder for the video file.

## Environment variables (.env)

This project uses a `.env` file to hold secrets and configuration. Do NOT commit your `.env` file to the public repository — add it to `.gitignore` and commit a `.env.example` instead.

Example `.env` structure (create a `.env.example` with these keys but empty values):

```
# API keys
OPENAI_API_KEY=sk-REPLACE_WITH_YOUR_KEY

# Optional model or provider selection
MODEL_NAME=gpt-4o-mini

# App settings
DEBUG=True
LOG_LEVEL=INFO

# Persistent storage (if used)
DATABASE_URL=sqlite:///data.db

# App secrets
SECRET_KEY=replace_with_random_secret

# Optional provider-specific keys (only include what you need)
GOOGLE_API_KEY=
AZURE_OPENAI_ENDPOINT=
AZURE_OPENAI_KEY=
```

Field notes:
- `OPENAI_API_KEY`: Your OpenAI (or equivalent) API key used by agents to call language models.
- `MODEL_NAME`: Name or alias of the model to use.
- `DEBUG` / `LOG_LEVEL`: Control logging verbosity.
- `DATABASE_URL`: If the app persists plans, provide DB connection string.
- `SECRET_KEY`: Used for signing/encryption if the app exposes web endpoints.
- Provider-specific keys: include only the providers you use.

## Setup and run

1. Create a virtual environment and activate it (recommended):

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows
source .venv/bin/activate       # macOS / Linux
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create `.env` file from `.env.example`, fill values and place it in agents folder.

4. Run the app:

```bash
python app.py
```

