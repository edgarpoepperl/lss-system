from fastapi import APIRouter, HTTPException, Body
from sqlalchemy.orm import Session
from datetime import datetime

from database.session import SessionLocal
from database.models import Lead

from engines.intent_engine import detect_intent
from engines.project_engine import build_project
from services.offer_service import generate_offer
from services.pdf_service import generate_offer_pdf

from utils.context_builder import build_context
from engines.pricing_engine import calculate_price
from services.catalog_loader import load_catalog
from services.rules_loader import load_rules

from engines.decision_engine import decide_items
from engines.explanation_engine import explain_items

catalog = load_catalog("data/catalog_v2.csv")
rules = load_rules("data/rules.json")

router = APIRouter()


# --------------------------------------------------
# HELPER: PROJECT MAPPING (🔥 WICHTIG!)
# --------------------------------------------------

def normalize_project(project_type: str):
    if not project_type:
        return "website"

    project_type = project_type.lower()

    # 👉 Mapping erweitern wenn nötig
    if project_type in rules:
        return project_type

    if "seo" in project_type:
        return "website"

    return "website"


# --------------------------------------------------
# MAIN ROUTE
# --------------------------------------------------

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
        # 1. LEAD
        # --------------------------------------------------
        lead = db.query(Lead).filter(Lead.id == lead_id).first()

        if not lead:
            raise HTTPException(status_code=404, detail="Lead nicht gefunden")

        print(f"✅ Lead: {lead.id} | {lead.name}")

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
        # 4. PROJECT
        # --------------------------------------------------
        project = build_project(categories, answers)

        if not project:
            raise HTTPException(status_code=500, detail="Projekt konnte nicht erstellt werden")

        print("📦 PROJEKT:", project)

        # --------------------------------------------------
        # 5. PROJECT NORMALIZE (🔥 FIX)
        # --------------------------------------------------
        raw_project = project.get("type") or categories[0]
        project_type = normalize_project(raw_project)

        print("🧠 PROJECT NORMALIZED:", project_type)

        # --------------------------------------------------
        # 6. CONTEXT
        # --------------------------------------------------
        context = build_context(answers, {
            "project": project_type
        })

        print("🧠 CONTEXT:", context)

        # --------------------------------------------------
        # 7. DECISION
        # --------------------------------------------------
        decision_items = decide_items(context, rules)

        if not decision_items:
            print("⚠️ KEINE DECISION ITEMS → FALLBACK")
            decision_items = rules.get("website", {}).get("include", [])

        print("🧠 DECISION ITEMS:", decision_items)

        # --------------------------------------------------
        # 8. PRICING
        # --------------------------------------------------
        total, breakdown = calculate_price(context, decision_items, catalog)

        print("💰 TOTAL:", total)
        print("📋 BREAKDOWN:", breakdown)

        # --------------------------------------------------
        # 9. EXPLANATION
        # --------------------------------------------------
        explanations = explain_items(decision_items, context)

        print("🧾 EXPLANATIONS:", explanations)

        # --------------------------------------------------
        # 10. DECISION META
        # --------------------------------------------------
        user_features = context.get("features", [])

        decision_meta = []

        for item in decision_items:
            source = "system"

            if any(feat in item for feat in user_features):
                source = "user"

            decision_meta.append({
                "name": item,
                "source": source
            })

        print("🧠 DECISION META:", decision_meta)

        # --------------------------------------------------
        # 11. OFFER
        # --------------------------------------------------
        offer = generate_offer(project, answers)

        if not offer:
            raise HTTPException(status_code=500, detail="Angebot konnte nicht erstellt werden")

        offer["total"] = total
        offer["pricing_breakdown"] = breakdown

        print("📦 OFFER TOTAL:", total)

        # --------------------------------------------------
        # 12. STATUS
        # --------------------------------------------------
        lead.status = "offer"
        db.commit()

        # --------------------------------------------------
        # 13. PDF
        # --------------------------------------------------
        file_path = None

        try:
            filename = f"./static/angebot_{lead.id}.pdf"

            generate_offer_pdf(
                offer=offer,
                company={
                    "name": "Edgar Poepperl",
                    "address": "Birkenstraße 13\n56581 Kurtscheid"
                },
                meta={
                    "title": "Angebot",
                    "intro": "Vielen Dank für Ihre Anfrage.",
                    "outro": "Wir freuen uns auf die Zusammenarbeit.",
                    "customer_name": lead.name or "Unbekannt",
                    "date": datetime.now().strftime("%d.%m.%Y")
                },
                filename=filename
            )

            file_path = f"/static/angebot_{lead.id}.pdf"

        except Exception as pdf_error:
            print("❌ PDF FEHLER:", str(pdf_error))

        # --------------------------------------------------
        # 14. RESPONSE
        # --------------------------------------------------
        return {
            "success": True,
            "items": breakdown,
            "decision": decision_meta,
            "explanations": explanations,
            "total": total,
            "file": file_path
        }

    except HTTPException as http_err:
        raise http_err

    except Exception as e:
        print("❌ SERVER ERROR:", str(e))
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        db.close()