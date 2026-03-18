from sqlalchemy import text


def load_project_questions(project, industry, db):

    rows = db.execute(text("""
        SELECT
            id,
            question,
            type,
            options
        FROM questions
        WHERE project = :project
           OR project = 'general'
        ORDER BY sort_order
    """), {
        "project": project or "general"
    }).fetchall()

    questions = []

    for row in rows:
        questions.append({
            "id": row.id,
            "question": row.question,
            "type": row.type,
            "options": row.options or []
        })

    return questions