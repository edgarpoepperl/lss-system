# =========================================================
# CONTEXT BUILDER (FINAL – SYSTEMKERN)
# =========================================================

def build_context(analysis: dict, answers: dict, db=None):

    print("\n==============================")
    print("🧠 CONTEXT BUILDER START")
    print("==============================")

    # ==================================================
    # 1. BASIS DATEN
    # ==================================================

    project = analysis.get("project", "general")
    industry = analysis.get("industry", "default")
    needs = analysis.get("needs", [])

    # ==================================================
    # 2. STANDARDWERTE
    # ==================================================

    pages = 1
    budget = "medium"
    urgency = "normal"
    has_existing = False

    features = []

    # ==================================================
    # 3. ANSWERS PARSEN
    # ==================================================

    # 🔥 Seitenanzahl (zentrale Logik)
    if "4" in answers:
        try:
            pages = max(1, int(answers.get("4")))
        except:
            pages = 1

    # 🔥 Bestehende Website
    if answers.get("5"):
        val = str(answers.get("5")).lower()

        if val in ["ja", "yes", "y", "1"]:
            has_existing = True
        else:
            has_existing = False

    # 🔥 Budget (optional)
    if "6" in answers:
        try:
            val = int(answers.get("6"))

            if val < 2000:
                budget = "low"
            elif val < 7000:
                budget = "medium"
            else:
                budget = "high"
        except:
            budget = "medium"

    # ==================================================
    # 4. FEATURES AUS ANALYSE
    # ==================================================

    features.extend(needs)

    # Safety
    features = list(set(features))

    # ==================================================
    # 5. REQUEST TYPE LOGIK
    # ==================================================

    request_type = "project"

    if has_existing and project == "website":
        request_type = "optimization"

    if project == "service":
        request_type = "service"

    if project == "production":
        request_type = "production"

    # ==================================================
    # 6. KOMPLEXITÄT (sehr wichtig für Pricing später)
    # ==================================================

    complexity = 1.0

    if pages > 10:
        complexity += 0.2

    if pages > 25:
        complexity += 0.3

    if "shop" in features:
        complexity += 0.5

    if "seo" in features:
        complexity += 0.2

    if project == "service":
        complexity += 0.3

    # ==================================================
    # 7. FINAL CONTEXT
    # ==================================================

    context = {
        "project": project,
        "industry": industry,
        "request_type": request_type,
        "pages": pages,
        "features": features,
        "needs": needs,
        "has_website": has_existing,

        "factors": {
            "complexity": round(complexity, 2),
            "budget": budget,
            "urgency": urgency,
            "has_existing": has_existing
        },

        "answers": answers
    }

    # ==================================================
    # DEBUG OUTPUT
    # ==================================================

    print("📊 CONTEXT RESULT:")
    print("→ Project:", project)
    print("→ Request Type:", request_type)
    print("→ Pages:", pages)
    print("→ Industry:", industry)
    print("→ Features:", features)
    print("→ Factors:", context["factors"])
    print("→ Answers:", answers)
    print("==============================\n")

    return context