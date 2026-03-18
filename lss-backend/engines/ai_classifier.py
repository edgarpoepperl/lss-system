def classify_project(text: str):

    text = text.lower()

    project = "Website Projekt"
    features = []

    # ------------------------
    # SHOP
    # ------------------------

    shop_words = [
        "shop",
        "onlineshop",
        "produkte verkaufen",
        "warenkorb",
        "checkout",
        "online bestellen"
    ]

    if any(word in text for word in shop_words):
        project = "Shop Projekt"
        features.append("shop")

    # ------------------------
    # SEO
    # ------------------------

    seo_words = [
        "seo",
        "google",
        "ranking",
        "sichtbarkeit",
        "bei google gefunden"
    ]

    if any(word in text for word in seo_words):
        features.append("seo")

    # ------------------------
    # LANDINGPAGE
    # ------------------------

    landing_words = [
        "landingpage",
        "kampagne",
        "ads",
        "conversion"
    ]

    if any(word in text for word in landing_words):
        features.append("landingpage")

    # ------------------------
    # BRANDING
    # ------------------------

    branding_words = [
        "logo",
        "branding",
        "corporate design",
        "marke"
    ]

    if any(word in text for word in branding_words):
        features.append("branding")

    return {
        "project": project,
        "features": features
    }