# =========================================================
# LEAD ANALYSIS V2 (RULE-BASED CORE – ERWEITERBAR)
# =========================================================
print("🔥 ANALYSIS V2 AKTIV")
def analyze_lead(data: str, lead=None, db=None):

    print("\n🧠 LEAD ANALYSIS START")

    text = (data or "").lower()

    project = "general"
    industry = "default"
    needs = []

    # ==================================================
    # 1. PROJEKTTYP ERKENNEN
    # ==================================================

    if any(k in text for k in ["website", "webseite", "homepage"]):
        project = "website"

    if any(k in text for k in ["landingpage", "landing page"]):
        project = "website"
        needs.append("landingpage")

    if any(k in text for k in ["shop", "onlineshop", "ecommerce"]):
        project = "website"
        needs.append("shop")

    # ==================================================
    # 2. MARKETING / SEO
    # ==================================================

    if any(k in text for k in ["seo", "google", "ranking", "sichtbarkeit"]):
        project = "website"
        needs.append("seo")

    if any(k in text for k in ["content", "texte", "blog"]):
        needs.append("content")

    # ==================================================
    # 3. REPARATUR / SERVICE (HANDWERK)
    # ==================================================

    if any(k in text for k in ["kaputt", "defekt", "reparatur", "problem"]):
        project = "service"
        needs.append("repair")

    # Motorrad (dein Testfall)
    if any(k in text for k in ["motor", "motorrad", "kurbelwelle"]):
        project = "service"
        industry = "motorrad"
        needs.append("diagnose")

    # ==================================================
    # 4. BÄCKEREI / PRODUKTION (Testfall)
    # ==================================================

    if any(k in text for k in ["brot", "brötchen", "bäckerei"]):
        project = "production"
        industry = "baeckerei"
        needs.append("produktion")

    # ==================================================
    # 5. CLEANUP
    # ==================================================

    needs = list(set(needs))

    # ==================================================
    # 6. FALLBACK (WICHTIG!)
    # ==================================================

    if project == "general":
        print("⚠️ Kein klares Projekt erkannt → Fallback aktiv")

    # ==================================================
    # DEBUG OUTPUT
    # ==================================================

    print("→ Text:", data)
    print("→ Project:", project)
    print("→ Industry:", industry)
    print("→ Needs:", needs)
    print("→ Score:", 50)
    print("==============================\n")

    return {
        "project": project,
        "industry": industry,
        "needs": needs,
        "score": 50,
        "message": data
    }