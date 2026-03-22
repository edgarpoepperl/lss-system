def decide_items(context: dict, rules: dict):
    """
    Zentrale Entscheidungslogik:
    - Regeln anwenden
    - Kontext interpretieren
    - Branchenlogik integrieren
    """

    # --------------------------------------------------
    # BASIS DATEN
    # --------------------------------------------------

    project = context.get("project")
    rule = rules.get(project, {})

    pages = context.get("pages", 0)
    features = context.get("features", [])
    options = context.get("options", [])
    industry = context.get("industry", "default")

    items = []
    auto_features = []

    # --------------------------------------------------
    # 1. BASIS REGELN
    # --------------------------------------------------

    items += rule.get("include", [])
    items += rule.get("always", [])

    # --------------------------------------------------
    # 2. USER FEATURES
    # --------------------------------------------------

    for feat in features:
        items += rule.get("features", {}).get(feat, [])

    # --------------------------------------------------
    # 3. USER OPTIONEN
    # --------------------------------------------------

    for opt in options:
        items += rule.get("optional", {}).get(opt, [])

    # --------------------------------------------------
    # 4. INTELLIGENTE STANDARD-REGELN
    # --------------------------------------------------

    # 👉 Große Website → Content sinnvoll
    if pages >= 8 and "content" not in features:
        auto_features.append("content")

    # 👉 Mittlere Website → SEO sinnvoll
    if pages >= 6 and "seo" not in features:
        auto_features.append("seo")

    # 👉 Kleine Website → Content reduzieren
    if pages <= 2:
        items = [i for i in items if "content" not in i]

    # --------------------------------------------------
    # 5. BRANCHENLOGIK
    # --------------------------------------------------

    if industry == "handwerk":

        # Local SEO fast immer sinnvoll
        if "seo" not in features:
            auto_features.append("seo")

        # kein unnötiges Branding bei kleinen Projekten
        if pages <= 5:
            items = [i for i in items if "branding" not in i]


    elif industry in ["agentur", "business"]:

        # Branding gehört fast immer dazu
        items.append("branding")

        # Content wichtig für Positionierung
        if "content" not in features:
            auto_features.append("content")


    elif industry == "ecommerce":

        # Performance ist entscheidend
        items.append("performance_boost")

        # SEO = Pflicht
        if "seo" not in features:
            auto_features.append("seo")

    # --------------------------------------------------
    # 6. AUTO FEATURES ANWENDEN
    # --------------------------------------------------

    for feat in auto_features:
        items += rule.get("features", {}).get(feat, [])

    # --------------------------------------------------
    # 7. DUPLIKATE ENTFERNEN (REIHENFOLGE BEHALTEN!)
    # --------------------------------------------------

    seen = set()
    clean_items = []

    for i in items:
        if i not in seen:
            clean_items.append(i)
            seen.add(i)

    items = clean_items

    # --------------------------------------------------
    # 8. DEBUG
    # --------------------------------------------------

    print("\n🧠 DECISION ENGINE")
    print("Projekt:", project)
    print("Branche:", industry)
    print("Pages:", pages)
    print("User Features:", features)
    print("Auto Features:", auto_features)
    print("Final Items:", items)

    return items