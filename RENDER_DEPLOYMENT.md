# Render deployment — CPLACE.MARKET v0.2.0

## Scope

This configuration deploys the current prototype for hosted staging and simulation. It is not approval for live customer payments, automatic supplier payouts, or production personal-data processing.

## Repository

Put the contents of this project directory at the root of a GitHub repository. The repository root must contain `render.yaml`, `requirements.txt`, and the `app/` directory. Connect that repository to Render and create the service from the Blueprint (`render.yaml`).

## PostgreSQL

Create a separate Render PostgreSQL database in the same region as the web service. Copy its **Internal Database URL** into the web service's `DATABASE_URL` environment variable. Do not use SQLite for hosted persistent data. Do not use the NEXA database or credentials.

The application normalizes Render's `postgres://` / `postgresql://` URL to SQLAlchemy's `postgresql+psycopg://` dialect because this project installs Psycopg 3.

## Runtime settings

The Blueprint sets `APP_ENV=staging`, `DEBUG=false`, `PAYMENT_MODE=mock`, generates `DEV_API_KEY` and `WEBHOOK_SECRET`, and sets KES as the default currency. Keep NEXA credentials blank until a verified sandbox contract and credentials are available.

## Deploy and verify

After the first deploy, open:

- `/health`
- `/docs`
- `/api/v1/domains` (requires `X-API-Key`)

Use the generated `DEV_API_KEY` value from Render's environment settings as the `X-API-Key` header. Do not publish it or place it in frontend code.

## Prototype limitations

- Startup currently creates tables with SQLAlchemy `create_all`; versioned Alembic migrations are not yet implemented.
- The API key is a single shared development/staging credential, not production user authentication or role-based access control.
- Payment mode must remain `mock`; NEXA integration is not enabled for live money movement.
- Free web services can spin down when idle; first requests after inactivity may be delayed.
- Configure database backups and review retention/cost before storing important data.
