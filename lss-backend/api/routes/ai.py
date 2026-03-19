from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text

from database.session import get_db
from database.models import Lead

from services.lead_analysis_v2 import analyze_lead_v2
from services.question_engine import load_project_questions

from engines.lead_state_engine import next_state_after_analysis
from engines.catalog_engine import load_services
from engines.explanation_engine import build_explanation
from engines.lead_scoring import calculate_score

router = APIRouter()


# =========================================================
# HELPER
# =========================================================

def get_project_key(project_name: str) -> str:
    project_map = {
        "Website Projekt": "website"
    }
    return project_map.get(project_name, "general")


# =========================================================
# ANALYSE
# =========================================================

@router.post("/analyze-lead/{lead_id}")
def analyze_lead(lead_id: int, db: Session = Depends(get_db)):

    try:
        # -------------------------------------------------
        # 1. LEAD LADEN
        # -------------------------------------------------

        lead = db.query(Lead).filter(Lead.id == lead_id).first()

        if not lead:
            raise HTTPException(status_code=404, detail="Lead nicht gefunden")

        print("\n==============================")
        print("🚀 ANALYSE START")
        print("==============================")

        print("LEAD:", lead.id, lead.message)

        # -------------------------------------------------
        # 2. ANALYSE (IMMER SICHERSTELLEN)
        # -------------------------------------------------

        if lead.analysis:
            analysis = lead.analysis
            print("📂 EXISTING ANALYSIS")
        else:
            print("🧠 STARTE NEUE ANALYSE")

            db.execute(
                text("""
                    DELETE FROM system_trace
                    WHERE lead_id = :lead_id
                    AND step = 'analysis'
                """),
                {"lead_id": lead_id}
            )

            analysis = analyze_lead_v2(
                lead.message or "",
                db=db,
                lead_id=lead_id
            )

            if not isinstance(analysis, dict):
                raise Exception("Analyse ist kein Dict!")

            lead.analysis = analysis

        print("📊 ANALYSIS:", analysis)

        # -------------------------------------------------
        # 3. SERVICES / PROJEKT DATEN
        # -------------------------------------------------

        print("⚠️ Decision Engine deaktiviert")

        item_ids = []

        items = load_services(item_ids) or []
        phases = []

        total = sum((item or {}).get("price", 0) for item in items)
        explanations = build_explanation(analysis, item_ids) or []

        analysis.update({
            "items": items,
            "phases": list(dict.fromkeys(phases)),
            "modules": list(dict.fromkeys(phases)),
            "total": round(total, 2),
            "explanations": explanations
        })

        # -------------------------------------------------
        # 4. SCORE (IMMER!!!)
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
        # 5. STATUS
        # -------------------------------------------------

        lead.status = next_state_after_analysis()

        # -------------------------------------------------
        # 6. SAVE
        # -------------------------------------------------

        db.commit()

        # -------------------------------------------------
        # 7. FRAGEN
        # -------------------------------------------------

        project_key = get_project_key(analysis.get("project"))

        questions = load_project_questions(
            project_key,
            "general",
            db
        )

        analysis["questions"] = questions

        # -------------------------------------------------
        # DONE
        # -------------------------------------------------

        return analysis

    except Exception as e:
        print("🔥 ANALYSE CRASH:", str(e))
        raise HTTPException(status_code=500, detail=str(e))


# =========================================================
# DEBUG
# =========================================================

@router.post("/debug-analysis-v2")
def debug_analysis(data: dict):
    message = data.get("message", "")
    return analyze_lead_v2(message)