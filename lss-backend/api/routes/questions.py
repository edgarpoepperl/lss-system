# =========================================================
# QUESTIONS ROUTES (FINAL CLEAN VERSION)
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
    # 3. FRAGEN LADEN (MIT FALLBACK)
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
           OR project_key = 'website'
        ORDER BY position
    """), {"project": project}).fetchall()

    # --------------------------------------------------
    # 4. FORMAT FÜR FRONTEND
    # --------------------------------------------------

    questions = []

    for r in rows:
        questions.append({
            "id": r.id,
            "key": str(r.id),  # 🔥 STRING → wichtig für JS
            "question": r.question,
            "type": r.type or "text",
            "options": r.options or []
        })

    print(f"✅ {len(questions)} Fragen geladen")

    return questions


# =========================================================
# SAVE ANSWER
# =========================================================

@router.post("/answers/{lead_id}")
def save_answer(lead_id: int, data: dict, db: Session = Depends(get_db)):

    print("\n💾 SAVE ANSWER")
    print("Lead:", lead_id)
    print("Data:", data)
    print("DEBUG SAVE:", data)
    if "question_key" not in data or "answer" not in data:
        raise HTTPException(status_code=400, detail="Ungültige Daten")

    db.execute(text("""
        INSERT INTO lead_answers (lead_id, question_key, answer)
        VALUES (:lead_id, :question_key, :answer)
        ON CONFLICT (lead_id, question_key)
        DO UPDATE SET answer = EXCLUDED.answer
    """), {
        "lead_id": lead_id,
        "question_key": int(data.get("question_key") or data.get("key")),
        "answer": data["answer"]
    })

    db.commit()

    return {
        "success": True,
        "question_key": data["question_key"]
    }


# =========================================================
# GET ANSWERS FOR LEAD
# =========================================================

@router.get("/answers/{lead_id}")
def get_answers(lead_id: int, db: Session = Depends(get_db)):

    rows = db.execute(text("""
        SELECT question_key, answer
        FROM lead_answers
        WHERE lead_id = :lead_id
    """), {"lead_id": lead_id}).fetchall()

    answers = {}

    for r in rows:
        answers[str(r.question_key)] = r.answer  # 🔥 STRING → JS kompatibel

    print("📥 ANSWERS LOADED:", answers)

    return answers