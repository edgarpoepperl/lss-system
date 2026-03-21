from fastapi import APIRouter, HTTPException, Body
from sqlalchemy.orm import Session
from datetime import datetime

from database.session import SessionLocal
from database.models import Lead

from engines.intent_engine import detect_intent
from engines.project_engine import build_project
from services.offer_service import generate_offer
from services.pdf_service import generate_offer_pdf

router = APIRouter()


@router.post("/generate-offer/{lead_id}")
def generate_offer_from_lead(
    lead_id: int,
    payload: dict = Body(default={})
):
    print("\n==============================")
    print("🚀 START OFFER GENERATION")
    print("==============================")

    db: Session = SessionLocal()

    try:
        # --------------------------------------------------
        # 1. LEAD LADEN
        # --------------------------------------------------
        lead = db.query(Lead).filter(Lead.id == lead_id).first()

        if not lead:
            raise HTTPException(status_code=404, detail="Lead nicht gefunden")

        print(f"✅ Lead geladen: {lead.id} | {lead.name}")

        # --------------------------------------------------
        # 2. ANSWERS
        # --------------------------------------------------
        answers = payload.get("answers", {}) or {}
        print("📩 ANSWERS:", answers)

        # --------------------------------------------------
        # 3. INTENT
        # --------------------------------------------------
        intent_data = detect_intent(lead.message or "")
        categories = intent_data.get("categories", [])

        if not categories:
            raise HTTPException(status_code=400, detail="Keine Kategorien erkannt")

        print("🧠 CATEGORIES:", categories)

        # --------------------------------------------------
        # 4. PROJEKT
        # --------------------------------------------------
        project = build_project(categories, answers)

        if not project:
            raise HTTPException(status_code=500, detail="Projekt konnte nicht erstellt werden")

        print("📦 PROJEKT OK")

        # --------------------------------------------------
        # 5. ANGEBOT
        # --------------------------------------------------
        offer = generate_offer(project, answers)

        if not offer:
            raise HTTPException(status_code=500, detail="Angebot konnte nicht erstellt werden")

        total = offer.get("total", 0)

        print("💰 TOTAL:", total)

        # --------------------------------------------------
        # 6. ITEMS (FLACH)
        # --------------------------------------------------
        items = []

        for pos in offer.get("positions", []):
            for t in pos.get("tasks", []):
                items.append({
                    "name": t.get("task", "Unbekannt"),
                    "price": t.get("cost", 0)
                })

        print(f"📋 ITEMS: {len(items)}")

        # --------------------------------------------------
        # 7. STATUS UPDATE 🔥
        # --------------------------------------------------
        lead.status = "offer"
        db.commit()

        # --------------------------------------------------
        # 8. PDF
        # --------------------------------------------------
        file_path = None

        try:
            print("📄 STARTE PDF GENERIERUNG...")

            filename = f"./static/angebot_{lead.id}.pdf"

            generate_offer_pdf(
                offer=offer,
                company={
                    "name": "Edgar Poepperl",
                    "address": "Birkenstraße 13\n56581 Kurtscheid"
                },
                meta={
                    "title": "Angebot Website & SEO",
                    "intro": "Vielen Dank für Ihre Anfrage. Auf Basis Ihrer Angaben haben wir ein individuelles Angebot für Sie erstellt.",
                    "outro": "Wir freuen uns auf die Zusammenarbeit. Alle Preise verstehen sich zzgl. der gesetzlichen MwSt.",
                    "customer_name": lead.name or "Unbekannt",
                    "date": datetime.now().strftime("%d.%m.%Y")
                },
                filename=filename
            )

            file_path = f"/static/angebot_{lead.id}.pdf"

            print("✅ PDF ERFOLGREICH:", file_path)

        except Exception as pdf_error:
            print("❌ PDF FEHLER:", str(pdf_error))

        # --------------------------------------------------
        # 9. RESPONSE
        # --------------------------------------------------
        response = {
            "success": True,
            "items": items,
            "total": total,
            "file": file_path
        }

        print("📤 RESPONSE:", response)

        return response

    except HTTPException as http_err:
        raise http_err

    except Exception as e:
        print("❌ SERVER ERROR:", str(e))
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        db.close()