# =========================================================
# IMPORTS
# =========================================================

from engines.semantic_engine import detect_semantic_project
from engines.intent_scoring_engine import score_lead_intent

from database.models import Question, Module

from core.trace_logger import trace_step


# =========================================================
# HELPER: Kategorien bestimmen
# =========================================================

def detect_categories(result):

    categories = []

    if "Website" in result.get("project", ""):
        categories.append("website")

    if "seo" in result.get("needs", []):
        categories.append("seo")

    return list(set(categories))


# =========================================================
# HELPER: Fragen laden (SAFE)
# =========================================================

def load_questions(categories, db):

    try:
        if not categories:
            return []

        modules = db.query(Module).filter(
            Module.category.in_(categories)
        ).all()

        module_ids = [m.id for m in modules]

        if not module_ids:
            return []

        questions = db.query(Question).filter(
            Question.module_id.in_(module_ids)
        ).order_by(Question.sort_order).all()

        return [
            {
                "id": q.id,
                "question": q.question,
                "type": q.type,
                "options": q.options
            }
            for q in questions
        ]

    except Exception as e:
        print("❌ QUESTION LOAD ERROR:", e)
        return []


# =========================================================
# HAUPTFUNKTION
# =========================================================

def analyze_lead_v2(message: str, db=None, lead_id=None) -> dict:

    print("🚀 STARTE ANALYSE:", message)

    msg = (message or "").lower().strip()

    # --------------------------------------------------
    # BASIS
    # --------------------------------------------------

    project = "Unbekannt"
    subtype = None
    needs = []

    existing_assets = {
        "website": False,
        "content": False
    }

    score = 0
    confidence = 0.0

    # --------------------------------------------------
    # KEYWORD SIGNALS
    # --------------------------------------------------

    try:

        if any(x in msg for x in ["website", "webseite", "homepage"]):
            project = "Website Projekt"
            score += 50
            confidence = 0.7

        if any(x in msg for x in ["landingpage", "landing page", "kampagne"]):
            project = "Website Projekt"
            subtype = "landingpage"
            score += 20
            confidence = max(confidence, 0.8)

        if any(x in msg for x in ["seo", "google", "ranking", "sichtbarkeit"]):
            if "seo" not in needs:
                needs.append("seo")
            score += 10

        if any(x in msg for x in ["texte", "content", "inhalte"]):
            if "content" not in needs:
                needs.append("content")
            score += 10

        if any(x in msg for x in ["bestehende website", "relaunch"]):
            existing_assets["website"] = True

    except Exception as e:
        print("❌ KEYWORD ERROR:", e)

    # --------------------------------------------------
    # SEMANTIC ANALYSE (SAFE)
    # --------------------------------------------------

    try:
        semantic = detect_semantic_project(message)

        if semantic and semantic.get("confidence", 0) > 0.65:

            if semantic.get("project") == "website":
                project = "Website Projekt"

            if semantic.get("project") == "landingpage":
                project = "Website Projekt"
                subtype = "landingpage"

            if semantic.get("project") == "seo":
                if "seo" not in needs:
                    needs.append("seo")

            confidence = max(confidence, semantic.get("confidence", 0))
            score += 20

    except Exception as e:
        print("❌ SEMANTIC ERROR:", e)

    # --------------------------------------------------
    # INTENT SCORING (SAFE)
    # --------------------------------------------------

    try:
        intent = score_lead_intent(message)
    except Exception as e:
        print("❌ INTENT ERROR:", e)
        intent = {"intent_score": 0, "lead_category": "C"}

    # --------------------------------------------------
    # RESULT BASIS
    # --------------------------------------------------

    result = {
        "project": project,
        "subtype": subtype,
        "needs": list(set(needs)),
        "existing_assets": existing_assets,
        "confidence": confidence,
        "score": score,
        "intent_score": intent.get("intent_score", 0),
        "lead_category": intent.get("lead_category", "C")
    }

    print("🧠 BASIS RESULT:", result)

    # --------------------------------------------------
    # KATEGORIEN
    # --------------------------------------------------

    categories = detect_categories(result)
    result["categories"] = categories

    print("📂 KATEGORIEN:", categories)

    # --------------------------------------------------
    # ITEMS (SAFE)
    # --------------------------------------------------

    if db is not None:
        
        items = []

    result["items"] = items

    # --------------------------------------------------
    # FRAGEN (SAFE)
    # --------------------------------------------------

    if db is not None:
        questions = load_questions(categories, db)
    else:
        questions = []

    result["questions"] = questions

    print("❓ FRAGEN:", len(questions))

    # --------------------------------------------------
    # TRACE (SAFE)
    # --------------------------------------------------

    if db is not None and lead_id is not None:
        try:
            trace_step(db, lead_id, "analysis", result)
        except Exception as e:
            print("⚠️ TRACE ERROR:", e)

    print("✅ ANALYSE FERTIG")

    return result