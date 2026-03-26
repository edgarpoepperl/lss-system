# =========================================================
# QUESTION ENGINE (FINAL – SMART + FILTER + AUTO)
# =========================================================

from database.models import Question, Module
from engines.condition_engine import evaluate_condition
from engines.question_generator import generate_dynamic_questions


# =========================================================
# HELPERS
# =========================================================

def safe_options(options):
    if isinstance(options, list):
        return options
    return []


def safe_key(q):
    if getattr(q, "key", None):
        return str(q.key)
    return str(q.id)


# =========================================================
# MAIN FUNCTION
# =========================================================

def load_project_questions(project: str, industry: str, db, context=None):

    print("\n==============================")
    print("❓ QUESTION ENGINE START")
    print("==============================")

    try:
        project = project or "general"
        industry = industry or "default"
        context = context or {}

        # --------------------------------------------------
        # 1. MODULES LADEN
        # --------------------------------------------------

        modules = db.query(Module).filter(
            (Module.category == project) |
            (Module.category == "general")
        ).all()

        module_ids = [m.id for m in modules]

        if not module_ids:
            print("⚠️ Keine Module gefunden")
            return []

        # --------------------------------------------------
        # 2. FRAGEN LADEN
        # --------------------------------------------------

        questions = db.query(Question).filter(
            Question.module_id.in_(module_ids)
        ).order_by(Question.sort_order).all()

        print(f"📦 Rohfragen: {len(questions)}")

        # --------------------------------------------------
        # 3. FILTER (🔥 CONDITION ENGINE)
        # --------------------------------------------------

        result = []
        used_keys = set()

        for q in questions:

            key = safe_key(q)
            options = safe_options(q.options)

            # 🔥 CONDITION CHECK
            condition = getattr(q, "condition", None)

            if condition:
                if not evaluate_condition(condition, context):
                    continue

            # 🔥 DUPLICATE PROTECTION
            if key in used_keys:
                continue

            used_keys.add(key)

            result.append({
                "id": q.id,
                "key": key,
                "question": q.question,
                "type": q.type or "text",
                "options": options,
                "required": bool(getattr(q, "required", False))
            })

        print(f"✅ Nach Filter: {len(result)}")

        # --------------------------------------------------
        # 4. AUTO QUESTIONS (🔥 SYSTEM LERNT)
        # --------------------------------------------------

        dynamic_questions = []

        if context:
            dynamic_questions = generate_dynamic_questions(context, db)

        # 👉 sauber anhängen (keine Duplikate)
        for q in dynamic_questions:
            if q["key"] not in used_keys:
                result.append({
                    "id": None,
                    "key": q["key"],
                    "question": q["question"],
                    "type": q["type"],
                    "options": q.get("options", []),
                    "required": False
                })

        print(f"➕ Dynamische Fragen: {len(dynamic_questions)}")
        print(f"📊 FINAL: {len(result)} Fragen")
        print("==============================\n")

        return result

    except Exception as e:
        print("🔥 QUESTION ENGINE ERROR:", e)
        return []