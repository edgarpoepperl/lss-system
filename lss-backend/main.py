from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

# Datenbank
from database.connection import engine, Base
from database.session import SessionLocal

# Systemcheck
from core.system_health import run_system_health_check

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
    offers
)

# 👉 NEU: Pricing Route importieren
from api.routes.pricing import router as pricing_router


# --------------------------------------------------
# App Initialisierung
# --------------------------------------------------

app = FastAPI(title="EPOSS360")


# --------------------------------------------------
# Startup Logik
# --------------------------------------------------

def startup_tasks():
    db = SessionLocal()
    run_system_health_check(db)
    db.close()


startup_tasks()


# --------------------------------------------------
# Datenbank initialisieren
# --------------------------------------------------

Base.metadata.create_all(bind=engine)


# --------------------------------------------------
# Statische Dateien
# --------------------------------------------------

app.mount("/frontend", StaticFiles(directory="../frontend"), name="frontend")
app.mount("/static", StaticFiles(directory="static"), name="static")


# --------------------------------------------------
# API Routes
# --------------------------------------------------

app.include_router(leads.router)
app.include_router(ai.router)
app.include_router(pdf.router, prefix="/pdf")
app.include_router(industry.router)
app.include_router(marketplace.router)
app.include_router(admin.router)
app.include_router(offers.router)
app.include_router(questions.router)
app.include_router(debug.router)

# 👉 NEU: Pricing Engine Route
app.include_router(pricing_router, prefix="/api")


# --------------------------------------------------
# Root Endpoint
# --------------------------------------------------

@app.get("/")
def root():
    return {"message": "EPOSS360 läuft"}