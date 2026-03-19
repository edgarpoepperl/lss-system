from database.models import Question, Module


# =========================================================
# QUESTIONS LADEN (SAUBER & STABIL)
# =========================================================

def load_project_questions(project: str, industry: str, db):

    try:
        # -----------------------------------------
        # 1. PROJECT FALLBACK
        # -----------------------------------------

        project = project or "general"

        # -----------------------------------------
        # 2. MODULE LADEN
        # -----------------------------------------

        modules = db.query(Module).filter(
            Module.category == project
        ).all()

        module_ids = [m.id for m in modules]

        # -----------------------------------------
        # 3. FALLBACK → KEINE MODULE
        # -----------------------------------------

        if not module_ids:
            print("⚠️ Keine Module gefunden für:", project)
            return []

        # -----------------------------------------
        # 4. QUESTIONS LADEN
        # -----------------------------------------

        questions = db.query(Question).filter(
            Question.module_id.in_(module_ids)
        ).order_by(Question.sort_order).all()

        # -----------------------------------------
        # 5. FORMATIEREN
        # -----------------------------------------

        result = []

        for q in questions:
            result.append({
                "id": q.id,
                "question": q.question,
                "type": q.type,
                "options": q.options if q.options else []
            })

        print(f"✅ QUESTIONS GELADEN: {len(result)}")

        return result

    except Exception as e:
        print("🔥 QUESTION ENGINE ERROR:", e)
        return []