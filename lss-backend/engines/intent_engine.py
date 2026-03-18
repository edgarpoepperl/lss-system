def detect_intent(text: str, db=None):

    text = text.lower()

    intent = "unknown"
    features = []

    # -------- WEBSITE --------

    website_words = [
        "website",
        "webseite",
        "homepage",
        "internetauftritt",
        "landingpage",
        "landing page"
    ]

    if any(word in text for word in website_words):
        intent = "website_project"

    # -------- RELAUNCH --------

    relaunch_words = [
        "relaunch",
        "modernisieren",
        "neu gestalten",
        "erneuern"
    ]

    if intent == "website_project" and any(word in text for word in relaunch_words):
        intent = "website_relaunch"

    # -------- SHOP --------

    shop_words = [
        "shop",
        "onlineshop",
        "produkte verkaufen",
        "warenkorb"
    ]

    if any(word in text for word in shop_words):
        intent = "shop_project"

    # -------- SEO FEATURE --------

    seo_words = [
        "seo",
        "google ranking",
        "google platzierung",
        "bei google gefunden",
        "sichtbarkeit"
    ]

    if any(word in text for word in seo_words):
        features.append("seo")

    # -------- LANDINGPAGE --------

    landing_words = [
        "landingpage",
        "kampagne",
        "conversion",
        "verkaufsseite"
    ]

    if any(word in text for word in landing_words):

        if intent == "unknown":
            intent = "website_project"

        features.append("landingpage")
        
    if "landingpage" in msg or "kampagne" in msg:
        return {
            "intent": "website",
            "features": ["landingpage"]
        }

    # -------- BRANDING --------

    branding_words = [
        "branding",
        "marke",
        "logo",
        "corporate design"
    ]

    if any(word in text for word in branding_words):
        features.append("branding")

    # -------- MARKETING --------

    marketing_words = [
        "marketing",
        "kunden gewinnen",
        "neue kunden",
        "mehr leads"
    ]

    if any(word in text for word in marketing_words):
        features.append("marketing")

    return {
        "intent": intent,
        "features": features
    }