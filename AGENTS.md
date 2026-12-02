# ClimateSaathi contributor instructions

The backend uses FastAPI and SQLAlchemy. Production uses PostgreSQL on Supabase through its session pooler. Local development falls back to SQLite when DATABASE_URL is empty. The frontend uses React, Vite, and Tailwind CSS.

- `backend/app/` contains the API, settings, database sessions, schema declarations, and packages for routers and services. Smoke checks live in `backend/scripts/` and tests live in `backend/tests/`.
- `frontend/src/` contains the React entry point, API configuration, pages, components, and mock data.
- `data/audio/` is reserved for audio and `docs/prompts/` for prompts.
- `render.yaml` configures the backend service, `frontend/vercel.json` configures frontend rewrites, and `.github/workflows/` contains CI.

Once they exist, `docs/api-contract.md` is the source of truth for API behavior and `docs/schema.md` is the source of truth for the database schema. For each task, edit only the files its prompt lists.

Read all keys from environment variables. Never hard-code or print keys.

Run `pytest` from `backend/` and ensure it passes before finishing.

Create feature branches as `feat/<ID>-<name>` from `dev` and merge them into `dev` by pull request. Reserve merges from `dev` to `main` for checkpoints.
