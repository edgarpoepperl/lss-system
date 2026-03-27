# =========================================================
# QUESTIONS ROUTES (SMART + CONTEXT DRIVEN)
# =========================================================

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text

from database.session import get_db
from database.models import Lead

from services.lead_analysis_v2 import analyze_lead
from services.context_builder import build_context
from services.question_engine import load_project_questions

router = APIRouter(prefix="/questions", tags=["questions"])


# =========================================================
# GET QUESTIONS FOR LEAD
# =========================================================

@router.get("/{lead_id}")
def get_questions(lead_id: int, db: Session = Depends(get_db)):

    print("\n==============================")
    print("❓ LOAD QUESTIONS (SMART)")
    print("==============================")

    # --------------------------------------------------
    # 1. LEAD LADEN
    # --------------------------------------------------

    lead = db.query(Lead).filter(Lead.id == lead_id).first()

    if not lead:
        raise HTTPException(status_code=404, detail="Lead nicht gefunden")

    # --------------------------------------------------
    # 2. ANALYSE (FIXED)
    # --------------------------------------------------

    try:
        analysis = analyze_lead_v2(
            data=lead.message,
            lead=lead,
            db=db
        )
    except Exception as e:
        print("❌ Analyse Fehler:", e)
        analysis = {
            "project": "general",
            "industry": "default",
            "needs": []
        }

    project = analysis.get("project", "general")
    industry = analysis.get("industry", "default")

    print(f"📌 Projekt: {project}")

    # --------------------------------------------------
    # 3. BESTEHENDE ANTWORTEN LADEN
    # --------------------------------------------------

    rows = db.execute(text("""
        SELECT question_key, answer
        FROM lead_answers
        WHERE lead_id = :lead_id
    """), {"lead_id": lead_id}).fetchall()

    answers = {}

    for r in rows:
        answers[str(r.question_key)] = r.answer

    print("📥 ANSWERS:", answers)

    # --------------------------------------------------
    # 4. CONTEXT BAUEN
    # --------------------------------------------------

    context = build_context(analysis, answers, db)

    # --------------------------------------------------
    # 5. QUESTIONS ENGINE (FIXED)
    # --------------------------------------------------

    questions = load_project_questions(
        project=project,
        industry=industry,
        db=db,
        context=context,
        lead=lead   # 🔥 WICHTIG
    )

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

    if "question_key" not in data and "key" not in data:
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
        "question_key": data.get("question_key") or data.get("key")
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
        answers[str(r.question_key)] = r.answer

    print("📥 ANSWERS LOADED:", answers)

    return answers