# =========================================================
# IMPORTS
# =========================================================

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from api.routes.pricing import router as pricing_router
import logging

# Datenbank
from database.connection import engine
from database.models import Base

# Systemcheck
from core.system_health import run_system_health_check
from database.session import get_db

# Routes
from api.routes import (
    admin,
    leads,
    ai,
    debug,
    pdf,
    industry,
    questions,
    marketplace,
    offers,
    company,
    upload,
    rules
)
from api.routes.catalog import router as catalog_router

# =========================================================
# LOGGING
# =========================================================

logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
logging.getLogger("uvicorn.error").setLevel(logging.INFO)


# =========================================================
# APP INIT
# =========================================================

app = FastAPI(title="EPOSS360")


# =========================================================
# STARTUP EVENTS
# =========================================================

@app.on_event("startup")
def startup_event():
    print("\n🚀 EPOSS360 STARTET...\n")

    # Tabellen erstellen
    Base.metadata.create_all(bind=engine)

    # Systemcheck sauber über get_db()
    db_gen = get_db()
    db = next(db_gen)

    try:
        run_system_health_check(db)
    finally:
        db.close()

    print("✅ System bereit\n")


# =========================================================
# STATIC FILES
# =========================================================

app.mount("/frontend", StaticFiles(directory="../frontend"), name="frontend")
app.mount("/static", StaticFiles(directory="static"), name="static")


# =========================================================
# ROUTES
# =========================================================

app.include_router(leads.router)
app.include_router(ai.router)
app.include_router(pdf.router, prefix="/pdf")
app.include_router(industry.router)
app.include_router(marketplace.router)
app.include_router(admin.router)
app.include_router(offers.router)
app.include_router(questions.router)
app.include_router(debug.router)
app.include_router(company.router)
app.include_router(upload.router)
app.include_router(rules.router)
app.include_router(catalog_router)

# Pricing API
app.include_router(pricing_router)


# =========================================================
# ROOT
# =========================================================

@app.get("/")
def root():
    return {
        "status": "ok",
        "system": "EPOSS360 läuft"
    }