# =========================================================
# QUESTIONS ROUTES (MATCHES YOUR DB)
# =========================================================

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text

from database.session import get_db
from database.models import Lead

from services.lead_analysis_v2 import analyze_lead

router = APIRouter(prefix="/questions", tags=["questions"])


# =========================================================
# GET QUESTIONS FOR LEAD
# =========================================================

@router.get("/{lead_id}")
def get_questions(lead_id: int, db: Session = Depends(get_db)):

    print("\n==============================")
    print("❓ LOAD QUESTIONS")
    print("==============================")

    # --------------------------------------------------
    # 1. LEAD LADEN
    # --------------------------------------------------

    lead = db.query(Lead).filter(Lead.id == lead_id).first()

    if not lead:
        raise HTTPException(status_code=404, detail="Lead nicht gefunden")

    # --------------------------------------------------
    # 2. ANALYSE → PROJECT
    # --------------------------------------------------

    try:
        analysis = analyze_lead(lead)
        project = analysis.get("project", "general")
    except Exception as e:
        print("❌ Analyse Fehler:", e)
        project = "general"

    print(f"📌 Projekt: {project}")

    # --------------------------------------------------
    # 3. FRAGEN LADEN
    # --------------------------------------------------

    rows = db.execute(text("""
        SELECT
            id,
            question,
            type,
            options
        FROM project_questions
        WHERE project_key = :project
           OR project_key = 'general'
        ORDER BY position
    """), {"project": project}).fetchall()

    # --------------------------------------------------
    # 4. FORMAT FÜR FRONTEND
    # --------------------------------------------------

    questions = []

    for r in rows:
        questions.append({
            "id": r.id,
            "key": r.id,  # 🔥 wichtig für answers
            "question": r.question,
            "type": r.type or "text",
            "options": r.options or []
        })

    print(f"✅ {len(questions)} Fragen geladen")

    return questions