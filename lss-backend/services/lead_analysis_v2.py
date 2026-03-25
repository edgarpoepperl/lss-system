# =========================================================
# LEAD ANALYSIS V2 (CLEAN + ERWEITERBAR)
# =========================================================


# =========================================================
# HELPER
# =========================================================

def normalize_text(text: str) -> str:
    if not text:
        return ""
    return text.lower().strip()


# =========================================================
# KEYWORD MATCHING
# =========================================================

def contains_any(text: str, keywords: list) -> bool:
    return any(k in text for k in keywords)


# =========================================================
# PROJECT DETECTION
# =========================================================

def detect_project(text: str) -> str:

    if contains_any(text, ["website", "webseite", "homepage"]):
        return "website"

    if contains_any(text, ["shop", "onlineshop", "ecommerce"]):
        return "ecommerce"

    return "general"


# =========================================================
# INDUSTRY DETECTION
# =========================================================

def detect_industry(text: str) -> str:

    if contains_any(text, ["dach", "bau", "handwerk", "montage"]):
        return "handwerk"

    if contains_any(text, ["agentur", "marketing", "seo"]):
        return "agentur"

    return "default"


# =========================================================
# NEEDS DETECTION
# =========================================================

def detect_needs(text: str) -> list:

    needs = []

    if contains_any(text, ["seo", "google", "ranking"]):
        needs.append("seo")

    if contains_any(text, ["text", "content"]):
        needs.append("content")

    return needs


# =========================================================
# SCORE (einfacher Lead Score)
# =========================================================

def calculate_score(text: str) -> int:

    score = 50

    if contains_any(text, ["dringend", "sofort"]):
        score += 20

    if contains_any(text, ["angebot", "kosten"]):
        score += 10

    if len(text) > 100:
        score += 10

    return min(score, 100)


# =========================================================
# MAIN ENTRYPOINT (🔥 WICHTIG!)
# =========================================================

def analyze_lead(lead):
    """
    Zentrale Analysefunktion für das gesamte System
    """

    text = normalize_text(lead.message)

    project = detect_project(text)
    industry = detect_industry(text)
    needs = detect_needs(text)
    score = calculate_score(text)

    result = {
        "project": project,
        "industry": industry,
        "needs": needs,
        "score": score,
        "message": lead.message
    }

    # DEBUG
    print("\n🧠 LEAD ANALYSIS")
    print("→ Project:", project)
    print("→ Industry:", industry)
    print("→ Needs:", needs)
    print("→ Score:", score)

    return result

# =========================================================
# BACKWARD COMPATIBILITY (WICHTIG!)
# =========================================================

def analyze_lead_v2(lead):
    """
    Alias für alte Importe – leitet auf analyze_lead weiter
    """
    return analyze_lead(lead)