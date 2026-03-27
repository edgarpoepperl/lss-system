# =========================================================
# AUTO QUESTION GENERATOR
# =========================================================

from database.models import Question, Module

def generate_dynamic_questions(context, lead, db):

    lead.current_engine = "question_engine"
    lead.status = "questions"
    db.commit()

    print("\n🧠 AUTO QUESTION GENERATOR")

    new_questions = []

    project = context.get("project", "general")

    # --------------------------------------------------
    # 1. MODULE HOLEN
    # --------------------------------------------------

    module = db.query(Module).filter(
        Module.category == project
    ).first()

    if not module:
        print("⚠️ Kein Modul gefunden")
        return []

    # --------------------------------------------------
    # 2. REGELN (HIER PASSIERT DIE MAGIE)
    # --------------------------------------------------

    # 🔥 PAGES FEHLT
    if not context.get("pages") or context.get("pages") == 1:
        new_questions.append({
            "key": "pages",
            "question": "Wie viele Seiten benötigen Sie ungefähr?",
            "type": "number"
        })

    # 🔥 WEBSITE STATUS UNKLAR
    if "has_website" not in context:
        new_questions.append({
            "key": "has_website",
            "question": "Haben Sie bereits eine Website?",
            "type": "select",
            "options": ["Ja", "Nein"]
        })

    # 🔥 SEO UNKLAR
    if "seo" not in context.get("features", []):
        new_questions.append({
            "key": "seo",
            "question": "Soll Ihre Website bei Google gefunden werden?",
            "type": "select",
            "options": ["Ja", "Nein"]
        })

    # 🔥 BUDGET (SUPER WICHTIG)
    if "budget" not in context:
        new_questions.append({
            "key": "budget",
            "question": "In welchem Budgetrahmen bewegen wir uns?",
            "type": "select",
            "options": ["klein", "mittel", "hoch"]
        })

    # --------------------------------------------------
    # 3. IN DB SPEICHERN (🔥 LERNEN!)
    # --------------------------------------------------

    saved_questions = []

    for q in new_questions:

        exists = db.query(Question).filter(
            Question.question == q["question"]
        ).first()

        if exists:
            continue

        new_q = Question(
            module_id=module.id,
            question=q["question"],
            type=q["type"],
            options=q.get("options", []),
            sort_order=999
        )

        db.add(new_q)
        db.commit()

        saved_questions.append(q)

        print("➕ Neue Frage gespeichert:", q["question"])

    return saved_questions