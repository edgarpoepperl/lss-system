from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from database.session import get_db

router = APIRouter()


@router.get("/questions/{project}")
def get_project_questions(project: str, db: Session = Depends(get_db)):

    rows = db.execute(text("""
        SELECT
            question,
            explanation,
            answer_type,
            options_json,
            required
        FROM project_questions
        WHERE project_key = :project
           OR project_key = 'general'
        AND active = true
        ORDER BY position
    """), {"project": project}).fetchall()

    questions = []

    for r in rows:
        questions.append({
            "question": r.question,
            "explanation": r.explanation,
            "type": r.answer_type,
            "options": r.options_json,
            "required": r.required
        })

    return questions

@router.post("/answers/{lead_id}")
def save_answer(lead_id:int,data:dict,db:Session=Depends(get_db)):

    db.execute(text("""
        INSERT INTO lead_answers
        (lead_id,question_key,answer)
        VALUES (:lead_id,:question_key,:answer)

        ON CONFLICT (lead_id,question_key)
        DO UPDATE SET answer = EXCLUDED.answer
    """),{
        "lead_id":lead_id,
        "question_key":data["question_key"],
        "answer":data["answer"]
    })

    db.commit()

    return {"status":"ok"}

@router.get("/answers/{lead_id}")
def get_answers(lead_id:int,db:Session=Depends(get_db)):

    rows=db.execute(text("""
        SELECT question_key,answer
        FROM lead_answers
        WHERE lead_id=:lead
    """),{"lead":lead_id}).fetchall()

    answers={}

    for r in rows:
        answers[r.question_key]=r.answer

    return answers
