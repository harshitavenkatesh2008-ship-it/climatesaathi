# ClimateSaathi

AI climate-response platform connecting farmers to real help, in Tamil, without needing a smartphone

## Run the backend locally

Use Python 3.11. From the repository root, run the following commands.

```sh
cd backend
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

The health check is at `http://localhost:8000/health`. An empty `DATABASE_URL` uses the local SQLite database.

## Run the frontend locally

Use Node.js 22.12 or later. In a separate terminal, run these commands from the repository root.

```sh
cd frontend
npm ci
cp .env.example .env
```

Set `VITE_API_URL=http://localhost:8000` in `frontend/.env`, then run `npm run dev`. Open `http://localhost:5173`.

## Check external APIs

From `backend/`, with the virtual environment active, run `python scripts/check_apis.py`. Set `LLM_PROVIDER` to `gemini` or `groq` and provide its key and `SARVAM_API_KEY` through environment variables or `backend/.env`. Open-Meteo requires no key. The script skips services whose keys are empty.

## Verify changes

Run `pytest` in `backend/` and `npm run build` in `frontend/`.

© 2026 ClimateSaathi team. All rights reserved.
