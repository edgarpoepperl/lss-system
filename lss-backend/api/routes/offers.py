from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from database.session import SessionLocal
from database.models import Lead

from engines.intent_engine import detect_intent
from engines.project_engine import build_project
from services.offer_service import generate_offer
from services.pdf_service import generate_offer_pdf

router = APIRouter()


@router.post("/generate/{lead_id}")
def generate_offer_from_lead(lead_id: int):

    print("\n=== START OFFER GENERATION ===")

    db: Session = SessionLocal()

    try:
        # -------------------------
        # 1. LEAD LADEN
        # -------------------------
        lead = db.query(Lead).filter(Lead.id == lead_id).first()

        if not lead:
            print("❌ Lead nicht gefunden")
            raise HTTPException(status_code=404, detail="Lead nicht gefunden")

        print(f"✅ Lead gefunden: {lead.id} | {lead.name}")

        # -------------------------
        # 2. INTENT ERKENNEN
        # -------------------------
        intent_data = detect_intent(lead.message or "")
        print("🧠 INTENT:", intent_data)

        categories = intent_data.get("categories", [])

        if not categories:
            print("⚠️ Keine Kategorien erkannt")
            raise HTTPException(status_code=400, detail="Keine Kategorien erkannt")

        # -------------------------
        # 3. PROJEKT BAUEN
        # -------------------------
        project = build_project(categories)
        print("📦 PROJEKT:", project)

        if not project["tasks"]:
            print("⚠️ Keine Tasks gefunden")
            raise HTTPException(status_code=400, detail="Keine Tasks im Projekt")

        # -------------------------
        # 4. ANGEBOT GENERIEREN
        # -------------------------
        offer = generate_offer(project)
        print("💰 OFFER:", offer)

        # -------------------------
        # 5. META DATEN
        # -------------------------
        company = {
            "name": "Edgar Pöpperl",
            "address": "Musterstraße 1\n12345 Musterstadt",
            "logo": None
        }

        meta = {
            "title": "Angebot Website & SEO",
            "intro": "Vielen Dank für Ihre Anfrage.",
            "outro": "Wir freuen uns auf die Zusammenarbeit.",
            "customer_name": lead.name or "Unbekannt",
            "date": str(lead.created_at.date()) if lead.created_at else "-"
        }

        # -------------------------
        # 6. PDF ERSTELLEN
        # -------------------------
        filename = f"./static/angebot_{lead.id}.pdf"

        print("📄 PDF PATH:", filename)

        generate_offer_pdf(offer, company, meta, filename)

        print("✅ PDF ERSTELLT")

        # -------------------------
        # 7. RESPONSE
        # -------------------------
        return {
            "success": True,
            "lead_id": lead.id,
            "file": f"/static/angebot_{lead.id}.pdf",
            "total": offer.get("total", 0)
        }

    except Exception as e:
        print("❌ FEHLER:", str(e))
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        db.close()