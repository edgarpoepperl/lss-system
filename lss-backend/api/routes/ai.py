from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text

from database.session import get_db
from database.models import Lead

from services.lead_analysis_v2 import analyze_lead_v2
from services.question_engine import load_project_questions

from engines.lead_state_engine import next_state_after_analysis
from engines.catalog_engine import load_services

from core.trace_logger import trace_step
from engines.explanation_engine import build_explanation


router = APIRouter()


# =========================================================
# HELPER: PROJECT KEY MAPPING
# =========================================================

def get_project_key(project_name: str) -> str:
    project_map = {
        "Website Projekt": "website"
    }
    return project_map.get(project_name, "general")


# =========================================================
# LEAD ANALYSE STARTEN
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

        print("LEAD:", lead.id, lead.message)

        # -------------------------------------------------
        # 2. ANALYSE LADEN ODER ERSTELLEN
        # -------------------------------------------------

        if lead.analysis:
            analysis = lead.analysis
            print("EXISTING ANALYSIS:", analysis)

        else:
            print("STARTE ANALYSE...")

            db.execute(
                text("""
                    DELETE FROM system_trace
                    WHERE lead_id = :lead_id
                    AND step = 'analysis'
                """),
                {"lead_id": lead_id}
            )

            # 🔥 HIER KRACHT ES MEIST
            try:
                analysis = analyze_lead_v2(
                    lead.message or "",
                    db=db,
                    lead_id=lead_id
                )
            except Exception as e:
                print("🔥 ANALYSE ROUTE CRASH:", e)
                raise HTTPException(status_code=500, detail=str(e))

            print("ANALYSIS RESULT:", analysis)

            if not isinstance(analysis, dict):
                raise Exception("Analyse ist kein Dict!")

            project_key = get_project_key(analysis.get("project"))

            # -------------------------------------------------
            # DECISION ENGINE
            # -------------------------------------------------

            # -------------------------------------------------
            # DECISION ENGINE (DEAKTIVIERT)
            # -------------------------------------------------

            print("⚠️ Decision Engine deaktiviert")

            item_ids = []

            # -------------------------------------------------
            # SERVICES LADEN
            # -------------------------------------------------

            items = load_services(item_ids) or []
            print("ITEMS:", items)

            # -------------------------------------------------
            # PHASEN
            # -------------------------------------------------

            print("⚠️ Phasen deaktiviert")
            phases = []
            print("PHASES:", phases)

            # -------------------------------------------------
            # PREIS (SAFE)
            # -------------------------------------------------

            total = sum((item or {}).get("price", 0) for item in items)
            print("TOTAL:", total)

            # -------------------------------------------------
            # EXPLANATION
            # -------------------------------------------------

            explanations = build_explanation(analysis, item_ids) or []
            print("EXPLANATIONS:", explanations)

            # -------------------------------------------------
            # UPDATE
            # -------------------------------------------------

            analysis.update({
                "items": items,
                "phases": list(dict.fromkeys(phases)),
                "modules": list(dict.fromkeys(phases)),
                "total": round(total, 2),
                "explanations": explanations
            })

            lead.analysis = analysis
            lead.status = next_state_after_analysis()

            db.commit()

        # -------------------------------------------------
        # 3. FRAGEN
        # -------------------------------------------------

        project_key = get_project_key(analysis.get("project"))

        questions = load_project_questions(
            project_key,
            "general",
            db
        )

        analysis["questions"] = questions

        return analysis

    except Exception as e:
        print("🔥 ANALYSE CRASH:", str(e))
        raise HTTPException(status_code=500, detail=str(e))
# =========================================================
# DEBUG ANALYSE
# =========================================================

@router.post("/debug-analysis-v2")
def debug_analysis(data: dict):

    message = data.get("message", "")

    return analyze_lead_v2(message)