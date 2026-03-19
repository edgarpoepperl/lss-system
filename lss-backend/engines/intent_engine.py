def detect_intent(text: str):
    text = text.lower()

    intent = "unknown"
    features = []
    categories = []

    # -------- WEBSITE --------
    if any(word in text for word in [
        "website", "webseite", "homepage", "internetauftritt"
    ]):
        intent = "website_project"
        categories.append("website")

    # -------- RELAUNCH --------
    if any(word in text for word in [
        "relaunch", "modernisieren", "erneuern"
    ]):
        intent = "website_relaunch"

    # -------- SHOP --------
    if any(word in text for word in [
        "shop", "onlineshop", "warenkorb"
    ]):
        intent = "shop_project"
        categories.append("shop")

    # -------- SEO --------
    if any(word in text for word in [
        "seo", "google", "sichtbarkeit", "ranking"
    ]):
        features.append("seo")
        categories.append("seo")

    # -------- LANDINGPAGE --------
    if any(word in text for word in [
        "landingpage", "kampagne", "conversion"
    ]):
        features.append("landingpage")
        categories.append("website")

    # -------- BRANDING --------
    if any(word in text for word in [
        "branding", "logo", "marke"
    ]):
        features.append("branding")
        categories.append("branding")

    # -------- MARKETING --------
    if any(word in text for word in [
        "marketing", "kunden gewinnen", "leads"
    ]):
        features.append("marketing")
        categories.append("marketing")

    return {
        "intent": intent,
        "features": list(set(features)),
        "categories": list(set(categories))
    }