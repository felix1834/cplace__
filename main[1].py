from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from app.core.config import settings
from app.db.base import Base
from app.db.session import engine
from app.db import models
from app.api.v1.router import router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Prototype convenience only. Production deployment must use versioned migrations.
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title=settings.app_name, version="0.2.0", description="African B2C/B2B marketplace operations API", lifespan=lifespan)
app.include_router(router, prefix=settings.api_v1_prefix)

@app.get("/health", tags=["System"])
def health(): return {"status": "ok", "environment": settings.app_env, "payment_mode": settings.payment_mode, "database": "configured"}

@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def root():
    return '''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>CPLACE.MARKET</title><style>
    *{box-sizing:border-box}body{margin:0;background:#f3f5f8;color:#172033;font:15px Segoe UI,Arial,sans-serif}header{background:#14233b;color:white;padding:22px 5%;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap}header h1{margin:0;font-size:24px}header small{color:#b8c6d9}.wrap{max-width:1100px;margin:28px auto;padding:0 18px}.notice{background:#fff5d9;border:1px solid #ead59a;padding:13px 16px;border-radius:8px;margin-bottom:20px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:14px}.tile{background:white;padding:20px;border-radius:10px;box-shadow:0 2px 9px #14233b0d}.tile b{font-size:28px;display:block;margin-top:8px}.links{display:flex;gap:12px;flex-wrap:wrap;margin:20px 0}.links a{background:#1d5f91;color:white;padding:12px 16px;border-radius:7px;text-decoration:none}.muted{color:#64748b}footer{margin-top:35px;color:#64748b;font-size:13px}</style></head><body><header><div><h1>CPLACE.MARKET</h1><small>Commerce · Procurement · Inventory · Fulfilment · Partner operations</small></div><span>Prototype v0.2.0</span></header><main class="wrap"><div class="notice"><b>Development environment:</b> payments run in MOCK mode by default. No real customer charges or supplier payouts are made.</div><h2>Platform control centre</h2><p class="muted">This interface is the operational entry point. Use the authenticated API workspace to manage platform records.</p><div class="grid"><div class="tile">Catalogue & pricing<b>API</b><span class="muted">Products, categories, prices</span></div><div class="tile">Commerce<b>API</b><span class="muted">B2C/B2B orders and checkout foundation</span></div><div class="tile">Inventory<b>API</b><span class="muted">Stock balances and reservations</span></div><div class="tile">Partners<b>API</b><span class="muted">Dropshipper and affiliate records</span></div><div class="tile">Operations<b>API</b><span class="muted">Suppliers, shipments and obligations</span></div><div class="tile">Integrations<b>NEXA</b><span class="muted">Disabled until contract verification</span></div></div><div class="links"><a href="/docs">Open API workspace</a><a href="/health">System health</a><a href="/api/v1/domains">Domain catalogue</a></div><footer>Prototype software. Not production-ready for live payments, personal data at scale, or automated payouts.</footer></main></body></html>'''
