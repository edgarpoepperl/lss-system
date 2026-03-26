# =========================================================
# CONTEXT BUILDER (FINAL – ANSWER DRIVEN)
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
    # 3. CORE ANSWERS (🔥 HIER PASSIERT DIE MAGIE)
    # ==================================================

    # Frage 1 → bestehende Website
    has_website = get_answer(answers, 1, "Nein")

    # Frage 2 → Seitenanzahl
    pages = safe_int(get_answer(answers, 2, 1), 1)
    pages = max(1, pages)

    # Frage 3 → SEO
    seo = safe_bool(get_answer(answers, 3, "Nein"))

    context["pages"] = pages
    context["has_website"] = has_website

    # ==================================================
    # 4. INDUSTRY
    # ==================================================

    industry = safe_str(analysis.get("industry"), "default").lower()
    context["industry"] = industry

    # ==================================================
    # 5. FEATURES (aus Analyse + Antworten)
    # ==================================================

    features = set(analysis.get("needs", []) or [])

    if seo:
        features.add("seo")

    context["features"] = list(features)

    # ==================================================
    # 6. OPTIONS (später erweiterbar)
    # ==================================================

    options = []

    context["options"] = options

    # ==================================================
    # 7. REQUEST TYPE OVERRIDE (durch Antworten)
    # ==================================================

    if has_website == "Ja":
        context["request_type"] = "optimization"
    else:
        context["request_type"] = "project"

    # ==================================================
    # 8. COMPANY PROFILE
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
    # DEBUG OUTPUT
    # ==================================================

    print("📊 CONTEXT RESULT:")
    print("→ Project:", context["project"])
    print("→ Request Type:", context["request_type"])
    print("→ Pages:", context["pages"])
    print("→ Industry:", context["industry"])
    print("→ Features:", context["features"])
    print("→ Answers:", answers)

    print("==============================\n")

    return context