# =========================================================
# CONTEXT BUILDER (SMART PRICING READY)
# =========================================================

from engines.request_type_engine import detect_request_type
from database.models import CompanyProfile


# =========================================================
# HELPERS
# =========================================================

def safe_int(value, default=1):
    try:
        return int(value)
    except:
        return default


def safe_bool(value):
    if isinstance(value, bool):
        return value

    if isinstance(value, str):
        return value.lower() in ["yes", "true", "1", "ja"]

    return False


def safe_str(value, default=""):
    try:
        return str(value).strip()
    except:
        return default


def get_answer(answers, key, default=None):
    val = answers.get(str(key))
    if val in [None, ""]:
        return default
    return val


# =========================================================
# 🔥 FACTOR MAPPING
# =========================================================

def map_budget(value):
    if not value:
        return "medium"

    value = value.lower()

    if "klein" in value:
        return "low"
    if "richtig" in value or "hoch" in value:
        return "high"

    return "medium"


def map_urgency(value):
    if not value:
        return "normal"

    value = value.lower()

    if "sofort" in value or "schnell" in value:
        return "high"
    if "egal" in value or "kein stress" in value:
        return "low"

    return "normal"


def map_complexity(pages):
    if pages <= 3:
        return 0.9
    elif pages <= 6:
        return 1.0
    elif pages <= 10:
        return 1.15
    else:
        return 1.3


# =========================================================
# MAIN BUILDER
# =========================================================

def build_context(analysis: dict, answers: dict, db=None):

    print("\n==============================")
    print("🧠 CONTEXT BUILDER START")
    print("==============================")

    analysis = analysis or {}
    answers = answers or {}

    context = {}

    # ==================================================
    # 1. PROJECT
    # ==================================================

    project = safe_str(analysis.get("project"), "general").lower()
    context["project"] = project

    # ==================================================
    # 2. MESSAGE / REQUEST TYPE
    # ==================================================

    message = safe_str(analysis.get("message"))
    request_type = detect_request_type(message)

    context["message"] = message
    context["request_type"] = request_type

    # ==================================================
    # 3. CORE ANSWERS
    # ==================================================

    has_website = get_answer(answers, 1, "Nein")
    pages = safe_int(
        get_answer(answers, 2) or 
        get_answer(answers, 4) or 
        1
    )
    seo = safe_bool(get_answer(answers, 3, "Nein"))

    # 🔥 NEU
    budget = get_answer(answers, 4, "mittel")
    timeline = get_answer(answers, 5, "normal")

    pages = max(1, pages)

    context["pages"] = pages
    context["has_website"] = has_website

    # ==================================================
    # 4. INDUSTRY
    # ==================================================

    industry = safe_str(analysis.get("industry"), "default").lower()
    context["industry"] = industry

    # ==================================================
    # 5. FEATURES
    # ==================================================

    features = set(analysis.get("needs", []) or [])

    if seo:
        features.add("seo")

    context["features"] = list(features)

    # ==================================================
    # 6. OPTIONS
    # ==================================================

    context["options"] = []

    # ==================================================
    # 7. REQUEST TYPE OVERRIDE
    # ==================================================

    if has_website.lower() == "ja":
        context["request_type"] = "optimization"
    else:
        context["request_type"] = "project"

    # ==================================================
    # 🔥 8. SMART FACTORS (GAMECHANGER)
    # ==================================================

    context["factors"] = {
        "complexity": map_complexity(pages),
        "budget": map_budget(budget),
        "urgency": map_urgency(timeline),
        "has_existing": safe_bool(has_website)
    }

    # ==================================================
    # 9. COMPANY PROFILE
    # ==================================================

    company_data = None

    if db:
        try:
            company_data = db.query(CompanyProfile).first()
        except Exception as e:
            print("❌ DB ERROR (company):", e)

    if company_data:
        context["company"] = {
            "name": company_data.name,
            "industry": company_data.industry,
            "tone": company_data.tone,
            "formality": company_data.formality,
            "style": company_data.style,
            "closing_style": company_data.closing_style,
        }
    else:
        context["company"] = {
            "name": "Ihr Betrieb",
            "industry": "handwerk",
            "tone": "bodenständig",
            "formality": "sie",
            "style": "kurz",
            "closing_style": "locker"
        }

    # ==================================================
    # DEBUG
    # ==================================================

    print("📊 CONTEXT RESULT:")
    print("→ Project:", context["project"])
    print("→ Request Type:", context["request_type"])
    print("→ Pages:", context["pages"])
    print("→ Industry:", context["industry"])
    print("→ Features:", context["features"])
    print("→ Factors:", context["factors"])
    print("→ Answers:", answers)

    print("==============================\n")

    return context