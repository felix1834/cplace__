# Local operations

Start: `.venv\Scripts\python.exe -m uvicorn app.main:app --reload`
Test: `.venv\Scripts\python.exe -m pytest`
Docs: `http://127.0.0.1:8000/docs`
Health: `http://127.0.0.1:8000/health`

Protected API routes require `X-API-Key` in development; default is configured by DEV_API_KEY.
Do not commit `.env` or use real credentials. SQLite is local development data. Never connect
this skeleton to the NEXA database.
