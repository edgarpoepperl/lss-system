# =========================================================
# IMPORTS
# =========================================================

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text

from database.session import get_db
from database.models import Lead

from services.lead_analysis_v2 import analyze_lead_v2
from services.question_engine import load_project_questions

from engines.lead_state_engine import next_state_after_analysis
from engines.explanation_engine import explain_items
from engines.lead_scoring import calculate_score

router = APIRouter()


# =========================================================
# HELPER
# =========================================================

def get_project_key(project_name: str) -> str:
    if not project_name:
        return "website"

    project_name = project_name.lower().strip()

    if "website" in project_name:
        return "website"

    return "website"


# =========================================================
# MAIN ROUTE
# =========================================================

@router.post("/analyze-lead/{lead_id}")
def analyze_lead(lead_id: int, db: Session = Depends(get_db)):

    try:
        print("\n==============================")
        print("🚀 ANALYSE START")
        print("==============================")

        # -------------------------------------------------
        # 1. LEAD LADEN
        # -------------------------------------------------

        lead = db.query(Lead).filter(Lead.id == lead_id).first()

        if not lead:
            raise HTTPException(status_code=404, detail="Lead nicht gefunden")

        print("LEAD:", lead.id, lead.message)

        # -------------------------------------------------
        # 2. ANALYSE
        # -------------------------------------------------

        if lead.analysis:
            analysis = lead.analysis or {}
            print("📂 EXISTING ANALYSIS")

        else:
            print("🧠 STARTE NEUE ANALYSE")

            # Trace reset
            try:
                db.execute(
                    text("""
                        DELETE FROM system_trace
                        WHERE lead_id = :lead_id
                        AND step = 'analysis'
                    """),
                    {"lead_id": lead_id}
                )
            except Exception as e:
                print("⚠️ TRACE CLEAN ERROR:", e)

            try:
                analysis = analyze_lead_v2(
                    lead.message or "",
                    db=db,
                    lead_id=lead_id
                ) or {}

                if not isinstance(analysis, dict):
                    analysis = {}

                if not analysis:
                    analysis = {
                        "project": "website",
                        "needs": [],
                        "confidence": 0
                    }

            except Exception as e:
                print("🔥 ANALYSE ERROR:", e)
                analysis = {}

            lead.analysis = analysis
            db.commit()
            db.refresh(lead)

        print("🔥 ANALYSIS FINAL:", analysis)

        # -------------------------------------------------
        # 3. ITEMS (🔥 FIX – IMMER DEFINIERT)
        # -------------------------------------------------

        items = analysis.get("items") or []

        # Falls leer → wenigstens stabil bleiben
        if not isinstance(items, list):
            items = []

        total = 0

        # -------------------------------------------------
        # 4. EXPLANATION
        # -------------------------------------------------

        try:
            context = {
                "project": analysis.get("project", "website"),
                "pages": 5,
                "features": [],
                "industry": analysis.get("industry", "default")
            }

            explanations = explain_items(
                [
                    item.get("name", "") if isinstance(item, dict) else str(item)
                    for item in items
                ],
                context
            ) or []

        except Exception as e:
            print("⚠️ EXPLANATION ERROR:", e)
            explanations = []

        # -------------------------------------------------
        # 5. ANALYSIS ENRICH
        # -------------------------------------------------

        analysis.update({
            "items": items,
            "phases": [],
            "modules": [],
            "total": round(total, 2),
            "explanations": explanations
        })

        # -------------------------------------------------
        # 6. SCORE
        # -------------------------------------------------

        try:
            score = calculate_score(
                message=lead.message or "",
                analysis=analysis
            )
        except Exception as e:
            print("⚠️ SCORE ERROR:", e)
            score = 0

        lead.score = score
        analysis["score"] = score

        print("🎯 FINAL SCORE:", score)

        # -------------------------------------------------
        # 7. STATUS
        # -------------------------------------------------

        try:
            lead.status = next_state_after_analysis()
        except Exception as e:
            print("⚠️ STATUS ERROR:", e)
            lead.status = "analysis"

        # -------------------------------------------------
        # 8. SAVE
        # -------------------------------------------------

        try:
            db.commit()
        except Exception as e:
            print("🔥 DB COMMIT ERROR:", e)
            db.rollback()

        # -------------------------------------------------
        # 9. FRAGEN
        # -------------------------------------------------

        project_key = get_project_key(analysis.get("project"))

        try:
            questions = load_project_questions(
                project_key,
                "general",
                db
            ) or []
        except Exception as e:
            print("⚠️ QUESTIONS ERROR:", e)
            questions = []

        analysis["questions"] = questions

        # -------------------------------------------------
        # DONE
        # -------------------------------------------------

        return analysis

    except Exception as e:
        print("🔥 ANALYSE CRASH:", str(e))
        raise HTTPException(status_code=500, detail="Analyse fehlgeschlagen")