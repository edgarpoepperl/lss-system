from sqlalchemy import text


# --------------------------------------------------
# SIGNAL LISTEN
# --------------------------------------------------

WEBSITE_SIGNALS = [
    "website",
    "webseite",
    "homepage",
    "webdesign",
    "internetauftritt",
    "wordpress",
    "firmenwebsite",
    "seite erstellen"
]

LANDINGPAGE_SIGNALS = [
    "landingpage",
    "landing page",
    "kampagne",
    "verkaufsseite",
    "conversion"
]

BUSINESS_SIGNALS = [
    "firma",
    "unternehmen",
    "betrieb",
    "professionell",
    "marketing",
    "mehr kunden"
]

SEO_SIGNALS = [
    "seo",
    "google",
    "ranking",
    "sichtbarkeit",
    "gefunden werden"
]

BRANDING_SIGNALS = [
    "logo",
    "branding",
    "corporate design",
    "marke"
]

SOCIAL_SIGNALS = [
    "social media",
    "instagram",
    "facebook",
    "linkedin"
]


# --------------------------------------------------
# KATALOG ITEM FINDEN
# --------------------------------------------------

def find_catalog_item(name, db):

    print("Suche Catalog Item:", name)

    row = db.execute(text("""
        SELECT i.name, p.price_net
        FROM catalog_items i
        JOIN catalog_prices p
        ON i.id = p.catalog_item_id
        WHERE p.is_active = true
        AND LOWER(i.name) LIKE LOWER(:name)
        LIMIT 1
    """), {"name": f"%{name}%"}).fetchone()

    if not row:
        print("Catalog item NOT FOUND:", name)
        return None

    print("Catalog item FOUND:", row.name, row.price_net)

    return {
        "name": row.name,
        "price": float(row.price_net or 0)
    }


# --------------------------------------------------
# HAUPTANALYSE
# --------------------------------------------------

def analyze_lead_text(message, db):

    msg = (message or "").lower()

    print("ANALYSE MESSAGE:", msg)

    project = "Unbekannt"
    modules = []
    phases = []
    items = []
    total = 0.0

    def add_item(name):

        nonlocal total

        item = find_catalog_item(name, db)

        if item:
            items.append(item)
            total += item["price"]

            print("ITEM ADDED:", item)

    # --------------------------------------------------
    # WEBSITE ODER LANDINGPAGE ERKENNEN
    # --------------------------------------------------

    if (
        any(word in msg for word in WEBSITE_SIGNALS)
        or any(word in msg for word in LANDINGPAGE_SIGNALS)
    ):

        project = "Website Projekt"

        modules = [
            "Strategie",
            "Konzeption",
            "Design",
            "Entwicklung",
            "Launch"
        ]

        phases = [
            "Analyse",
            "Konzeption",
            "Design",
            "Entwicklung",
            "Testing",
            "Launch"
        ]

        # --------------------------
        # WEBSITE BASIS / BUSINESS
        # --------------------------

        if any(word in msg for word in BUSINESS_SIGNALS):

            add_item("Website Business")

        else:

            add_item("Website Basis")

        # --------------------------
        # LANDINGPAGE
        # --------------------------

        if any(word in msg for word in LANDINGPAGE_SIGNALS):

            add_item("Landingpage")

        # --------------------------
        # SEO
        # --------------------------

        if any(word in msg for word in SEO_SIGNALS):

            modules.append("SEO")

            add_item("SEO Grundoptimierung")

        # --------------------------
        # BRANDING
        # --------------------------

        if any(word in msg for word in BRANDING_SIGNALS):

            add_item("Logo")

            add_item("Corporate Design")

        # --------------------------
        # SOCIAL
        # --------------------------

        if any(word in msg for word in SOCIAL_SIGNALS):

            add_item("Social Media Setup")

    # --------------------------------------------------
    # FALLBACK ANALYSE
    # --------------------------------------------------

    if project == "Unbekannt":

        print("Fallback Analyse aktiviert")

        modules = ["Analyse"]
        phases = ["Analyse"]

        if len(msg) > 20:

            add_item("Projektanalyse")

    print("ANALYSE RESULT:")
    print("Project:", project)
    print("Items:", items)
    print("Total:", total)

    return {
        "project": project,
        "modules": modules,
        "phases": phases,
        "items": items,
        "total": round(total, 2)
    }