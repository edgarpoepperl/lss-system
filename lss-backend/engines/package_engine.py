# =========================================================
# PACKAGE ENGINE (PSYCHOLOGICAL PRICING)
# =========================================================

def build_packages(breakdown, total, context, lead=None):

    if lead and hasattr(lead, "current_engine"):
        lead.current_engine = "package_engine"
        lead.status = "package"

    print("\n📦 PACKAGE ENGINE START")

    if total <= 0:
        return []

    # --------------------------------------------------
    # BASIS PREISE
    # --------------------------------------------------

    basic_price = round(total * 0.7)
    smart_price = round(total)
    premium_price = round(total * 1.4)

    # --------------------------------------------------
    # FEATURES AUFTEILEN
    # --------------------------------------------------

    basic_items = []
    smart_items = []
    premium_items = []

    for item in breakdown:

        key = item["key"]

        # BASIC → nur Kern
        if key in ["project_base", "concept", "analysis"]:
            basic_items.append(item)

        # SMART → alles außer Extras
        if key not in ["seo_per_page"]:
            smart_items.append(item)

        # PREMIUM → alles
        premium_items.append(item)

    # --------------------------------------------------
    # TEXTE
    # --------------------------------------------------

    packages = [

        {
            "name": "Basic",
            "price": basic_price,
            "recommended": False,
            "description": "Solide Grundlage für Ihren Einstieg",
            "items": basic_items
        },

        {
            "name": "Smart",
            "price": smart_price,
            "recommended": True,
            "description": "Unsere Empfehlung für nachhaltige Ergebnisse",
            "items": smart_items
        },

        {
            "name": "Premium",
            "price": premium_price,
            "recommended": False,
            "description": "Maximale Performance und Wachstum",
            "items": premium_items
        }

    ]

    print("📦 PACKAGES:", packages)

    return packages