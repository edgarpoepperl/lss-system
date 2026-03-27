# =========================================================
# OFFER ROUTES (CLEAN & STABLE)
# =========================================================

from fastapi import APIRouter, HTTPException, Depends, Body
from sqlalchemy.orm import Session
from sqlalchemy import text

from database.session import get_db
from database.models import Lead, Offer

# Services
from services.offer_service import generate_offer, generate_offer_with_pdf
from services.lead_analysis_v2 import analyze_lead

router = APIRouter(prefix="/offers", tags=["offers"])

print("🔥 OFFERS ROUTE AKTIV GELADEN")


# =========================================================
# CREATE OFFER (MAIN)
# =========================================================

@router.post("/create/{lead_id}")
def create_offer(
    lead_id: int,
    payload: dict = Body(default={}),
    db: Session = Depends(get_db)
):
    print("\n==============================")
    print("💰 CREATE OFFER")
    print("==============================")

    # --------------------------------------------------
    # 1. LEAD LADEN
    # --------------------------------------------------

    lead = db.query(Lead).filter(Lead.id == lead_id).first()

    if not lead:
        raise HTTPException(status_code=404, detail="Lead nicht gefunden")

    print(f"📌 Lead geladen: {lead_id}")

    answers = payload.get("answers", {}) or {}

    # --------------------------------------------------
    # 2. ANALYSE (🔥 FIX)
    # --------------------------------------------------

    try:
        analysis = analyze_lead(
            data=lead.message,   # 👉 INPUT TEXT
            lead=lead,           # 👉 TRACKING
            db=db                # 👉 DB
        )

    except Exception as e:
        print("❌ ANALYSE ERROR:", e)
        raise HTTPException(status_code=500, detail="Analyse fehlgeschlagen")

    print("🧠 Analyse:", analysis)
    print("📝 Answers:", answers)

    # --------------------------------------------------
    # 3. OFFER GENERIEREN
    # --------------------------------------------------

    try:
        offer_data = generate_offer(
            lead=lead,
            analysis=analysis,
            answers=answers,
            db=db
        )

    except Exception as e:
        print("❌ GENERATE ERROR:", e)
        raise HTTPException(status_code=500, detail="Offer-Generierung fehlgeschlagen")

    # --------------------------------------------------
    # 4. IN DB SPEICHERN
    # --------------------------------------------------

    try:
        offer = Offer(
            lead_id=lead.id,
            title=offer_data.get("title", "Angebot"),
            description=offer_data.get("description", lead.message),
            price=offer_data.get("total", 0)
        )

        db.add(offer)
        db.flush()  # 🔥 WICHTIG: ID bekommen ohne commit

        # --------------------------------------------------
        # 🔥 OFFER ITEMS SPEICHERN
        # --------------------------------------------------

        breakdown = offer_data.get("breakdown", [])

        for item in breakdown:
            db.execute(text("""
                INSERT INTO offer_items 
                (offer_id, key, name, quantity, unit_price, total_price)
                VALUES (:offer_id, :key, :name, :quantity, :unit_price, :total_price)
            """), {
                "offer_id": offer.id,
                "key": item.get("key"),
                "name": item.get("name"),
                "quantity": item.get("quantity", 1),
                "unit_price": item.get("unit_price", 0),
                "total_price": item.get("price", 0)
            })

        # 👉 Status
        lead.status = "offer"

        db.commit()
        db.refresh(offer)

    except Exception as e:
        print("❌ DB ERROR:", e)
        db.rollback()
        raise HTTPException(status_code=500, detail="DB Fehler")

    # --------------------------------------------------
    # 5. RESPONSE
    # --------------------------------------------------

    return {
        "success": True,
        "offer_id": offer.id,
        "price": float(offer.price),
        "packages": offer_data.get("packages", [])
    }


# =========================================================
# CREATE OFFER PDF
# =========================================================

@router.post("/pdf/{lead_id}")
def create_offer_pdf(lead_id: int, data: dict, db: Session = Depends(get_db)):

    lead = db.query(Lead).filter(Lead.id == lead_id).first()

    if not lead:
        raise HTTPException(status_code=404, detail="Lead nicht gefunden")

    answers = data.get("answers", {})

    # 🔥 FIX HIER AUCH
    try:
        analysis = analyze_lead(
            data=lead.message,
            lead=lead,
            db=db
        )
    except Exception as e:
        print("❌ ANALYSE ERROR:", e)
        raise HTTPException(status_code=500, detail="Analyse fehlgeschlagen")

    result = generate_offer_with_pdf(lead, analysis, answers, db)

    return result


# =========================================================
# ACCEPT OFFER (DEAL CLOSE)
# =========================================================

@router.post("/accept/{lead_id}")
def accept_offer(
    lead_id: int,
    payload: dict = Body(default={}),
    db: Session = Depends(get_db)
):

    lead = db.query(Lead).filter(Lead.id == lead_id).first()

    if not lead:
        raise HTTPException(status_code=404, detail="Lead nicht gefunden")

    package = payload.get("package", "Standard")

    print(f"🔥 DEAL CLOSED: Lead {lead_id} → Paket: {package}")

    try:
        lead.status = "won"
        db.commit()
    except Exception as e:
        print("❌ ACCEPT ERROR:", e)
        db.rollback()
        raise HTTPException(status_code=500, detail="Fehler beim Abschließen")

    return {
        "success": True,
        "message": "Deal abgeschlossen"
    }