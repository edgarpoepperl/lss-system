# =========================================================
# LEAD ANALYSIS V2 (SYSTEM READY)
# =========================================================


# =========================================================
# HELPER
# =========================================================

def normalize_text(text: str) -> str:
    if not text:
        return ""
    return text.lower().strip()


def contains_any(text: str, keywords: list) -> bool:
    return any(k in text for k in keywords)


# =========================================================
# NEEDS DETECTION (DETAILS)
# =========================================================

def detect_needs(text: str) -> list:

    needs = []

    if contains_any(text, ["seo", "google", "ranking", "sichtbarkeit"]):
        needs.append("seo")

    if contains_any(text, ["text", "content", "blog"]):
        needs.append("content")

    if contains_any(text, ["design", "layout", "ui"]):
        needs.append("design")

    if contains_any(text, ["shop", "onlineshop", "ecommerce"]):
        needs.append("shop")

    return needs


# =========================================================
# PROJECT DETECTION (ÜBERGEORDNET!)
# =========================================================

def detect_project(text: str, needs: list) -> str:

    # --------------------------------------------------
    # 1. DIREKTE ERKENNUNG
    # --------------------------------------------------

    if contains_any(text, ["website", "webseite", "homepage"]):
        return "website"

    if contains_any(text, ["shop", "onlineshop", "ecommerce"]):
        return "ecommerce"

    if contains_any(text, ["motorrad", "bike", "werkstatt"]):
        return "motorcycle"


    # --------------------------------------------------
    # 2. INDIREKTE ERKENNUNG (🔥 WICHTIG!)
    # --------------------------------------------------

    # SEO gehört zu Website
    if "seo" in needs:
        return "website"

    # Content gehört zu Website
    if "content" in needs:
        return "website"

    # Design gehört zu Website
    if "design" in needs:
        return "website"


    # --------------------------------------------------
    # 3. FALLBACK
    # --------------------------------------------------

    return "general"


# =========================================================
# INDUSTRY DETECTION
# =========================================================

def detect_industry(text: str) -> str:

    if contains_any(text, ["dach", "bau", "handwerk", "montage"]):
        return "handwerk"

    if contains_any(text, ["agentur", "marketing", "seo"]):
        return "agentur"

    if contains_any(text, ["motorrad", "bike", "werkstatt"]):
        return "kfz"

    return "default"


# =========================================================
# SCORE
# =========================================================

def calculate_score(text: str) -> int:

    score = 50

    if contains_any(text, ["dringend", "sofort"]):
        score += 20

    if contains_any(text, ["angebot", "kosten", "preis"]):
        score += 10

    if len(text) > 100:
        score += 10

    return min(score, 100)


# =========================================================
# MAIN ENTRYPOINT
# =========================================================

def analyze_lead(lead):

    text = normalize_text(lead.message)

    # 🔥 Reihenfolge wichtig!
    needs = detect_needs(text)
    project = detect_project(text, needs)
    industry = detect_industry(text)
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
# BACKWARD COMPATIBILITY
# =========================================================

def analyze_lead_v2(lead):
    return analyze_lead(lead)