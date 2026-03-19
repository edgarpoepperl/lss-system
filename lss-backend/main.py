from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from database.connection import engine, Base
from api.routes import admin, leads, ai, debug, pdf, industry, questions, marketplace, offers
from api.routes.ai import router as ai_router
from core.system_health import run_system_health_check

app = FastAPI(title="EPOSS360")

from fastapi.staticfiles import StaticFiles

app.mount("/static", StaticFiles(directory="static"), name="static")

from database.session import SessionLocal

db = SessionLocal()

run_system_health_check(db)

db.close()

# Datenbanktabellen erzeugen
Base.metadata.create_all(bind=engine)

# Statische Dateien
app.mount("/frontend", StaticFiles(directory="../frontend"), name="frontend")
app.mount("/static", StaticFiles(directory="static"), name="static")

# Routes
app.include_router(leads.router)
app.include_router(ai.router)
app.include_router(pdf.router, prefix="/pdf")
app.include_router(industry.router)
app.include_router(marketplace.router)
app.include_router(admin.router)
app.include_router(offers.router, prefix="/offers")
app.include_router(questions.router)
app.include_router(debug.router)

@app.get("/")
def root():
    return {"message": "EPOSS360 läuft"}