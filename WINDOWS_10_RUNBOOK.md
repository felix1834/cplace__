# Windows 10 local runbook

Use Python 3.11 or 3.12 64-bit. Avoid preview/nightly Python for this baseline.

```powershell
cd path\to\CPLACE_MARKET_SYSTEM_SKELETON
py -3.12 -m venv .venv
& .\.venv\Scripts\python.exe -m pip install --upgrade pip
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
& .\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Open dashboard: `http://127.0.0.1:8000`
Open API workspace: `http://127.0.0.1:8000/docs`
Health: `http://127.0.0.1:8000/health`

In Swagger, authorize API operations by supplying `X-API-Key` with the value in `.env` (`DEV_API_KEY`). Keep the server bound to `127.0.0.1` for local-only testing.

Stop the server with Ctrl+C. Run tests separately:

```powershell
& .\.venv\Scripts\python.exe -m pytest -q
```

For repeatable tests, create a separate test database and set `DATABASE_URL` for the test process. Do not point test runs at live or production data.
