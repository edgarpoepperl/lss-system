# =========================================================
# CONTEXT BUILDER (NEXT LEVEL – FIXED)
# =========================================================

from engines.request_type_engine import detect_request_type
from database.models import CompanyProfile


# =========================================================
# SAFE HELPERS
# =========================================================

def safe_int(value, default=1):
    try:
        return int(value)
    except:
        return default


def safe_float(value, default=1.0):
    try:
        return float(value)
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
    # 1. PROJEKT
    # ==================================================

    project_raw = safe_str(analysis.get("project"), "website").lower()

    if "website" in project_raw:
        project = "website"
    else:
        project = project_raw or "general"

    context["project"] = project

    # ==================================================
    # 2. ANFRAGETYP
    # ==================================================

    message = safe_str(analysis.get("message") or answers.get("message"))

    request_type = detect_request_type(message)

    context["request_type"] = request_type
    context["message"] = message

    # ==================================================
    # 3. PAGES
    # ==================================================

    pages = (
        answers.get("pages") or
        answers.get("q_2") or
        answers.get("seiten")
    )

    pages = safe_int(pages, 1)
    pages = max(1, pages)

    context["pages"] = pages

    # ==================================================
    # 4. LANGUAGES
    # ==================================================

    languages = safe_int(answers.get("languages"), 1)
    context["languages"] = max(1, languages)

    # ==================================================
    # 5. COMPLEXITY
    # ==================================================

    context["complexity"] = safe_float(
        answers.get("complexity"), 1.0
    )

    # ==================================================
    # 6. INDUSTRY
    # ==================================================

    industry = (
        analysis.get("industry") or
        answers.get("industry") or
        "default"
    )

    context["industry"] = safe_str(industry, "default").lower()

    # ==================================================
    # 7. FEATURES
    # ==================================================

    features = set(analysis.get("needs", []) or [])

    if safe_bool(answers.get("seo") or answers.get("q_3")):
        features.add("seo")

    if safe_bool(answers.get("content")):
        features.add("content")

    context["features"] = list(features)

    # ==================================================
    # 8. OPTIONS
    # ==================================================

    options = []

    if safe_bool(answers.get("cms")):
        options.append("cms")

    if safe_bool(answers.get("performance")):
        options.append("performance")

    context["options"] = options

    # ==================================================
    # 9. META
    # ==================================================

    context["meta"] = {
        "has_website": safe_bool(answers.get("has_website")),
        "budget": answers.get("budget"),
        "timeline": answers.get("timeline")
    }

    # ==================================================
    # 10. COMPANY PROFILE (AUS DB)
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
    print("→ Options:", context["options"])
    print("→ Company:", context["company"])

    print("==============================\n")

    return context


# =========================================================
# TEST MODE
# =========================================================

if __name__ == "__main__":

    analysis = {
        "project": "website",
        "industry": "handwerk",
        "message": "Ich brauche eine neue Website"
    }

    answers = {
        "pages": 5,
        "seo": True,
        "cms": True
    }

    context = build_context(analysis, answers)

    print("\n🔥 FINAL CONTEXT:")
    print(context)