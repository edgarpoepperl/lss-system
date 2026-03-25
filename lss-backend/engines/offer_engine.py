# =========================================================
# OFFER ENGINE (NEXT LEVEL – VERKAUFSSYSTEM)
# =========================================================

def build_offer(lead, context, breakdown, total, packages):

    request_type = context.get("request_type", "project")
    message = context.get("message", "")
    industry = context.get("industry", "default")

# =========================================================
# 1. EINSTIEG (ANFRAGETYP-ABHÄNGIG)
# =========================================================

    # =========================================================
    # COMPANY PROFILE LADEN
    # =========================================================

    company = context.get("company", {})

    company_name = company.get("name", "Ihr Betrieb")
    tone = company.get("tone", "bodenständig")
    formality = company.get("formality", "sie")
    style = company.get("style", "kurz")
    closing_style = company.get("closing_style", "locker")

    request_type = context.get("request_type", "project")
    message = context.get("message", "")

    # =========================================================
    # ANREDE
    # =========================================================

    if formality == "du":
        greeting = "Hallo,"
    else:
        greeting = "Guten Tag,"

    # =========================================================
    # EINSTIEG (JETZT ECHT!)
    # =========================================================

    intro = f"""
    {greeting}

    vielen Dank für Ihre Anfrage.

    Sie haben geschrieben:
    "{message}"
    """

    # --------------------------------------------------
    # TONALITÄT (entscheidend!)
    # --------------------------------------------------

    if tone == "bodenständig":
        intro += "\nWir kümmern uns darum, dass das sauber und zuverlässig umgesetzt wird."

    elif tone == "premium":
        intro += "\nWir legen großen Wert auf Qualität und eine durchdachte Umsetzung."

    elif tone == "modern":
        intro += "\nWir entwickeln dafür eine Lösung, die wirklich funktioniert."

    # =========================================================
    # ZIELE (BRANCHE + ANFRAGETYP)
    # =========================================================

    if industry == "handwerk":

        if request_type == "event":

            goals = [
                "Reibungsloser Ablauf Ihrer Veranstaltung",
                "Pünktliche Bereitstellung",
                "Zuverlässige Qualität"
            ]

        elif request_type == "urgent":

            goals = [
                "Schnelle Reaktion",
                "Direkte Problemlösung",
                "Minimierung von Ausfallzeiten"
            ]

        else:

            goals = [
                "Saubere und zuverlässige Ausführung",
                "Termingerechte Umsetzung",
                "Klare Abstimmung während des Projekts"
            ]

    elif industry in ["agentur", "business"]:

        goals = [
            "Mehr Sichtbarkeit",
            "Mehr Anfragen",
            "Klare Nutzerführung"
        ]

    else:

        goals = [
            "Zuverlässige Umsetzung",
            "Strukturierte Vorgehensweise",
            "Nachhaltiger Nutzen"
        ]

    # =========================================================
    # POSITIONEN (SPRACHE = BETRIEB!)
    # =========================================================

    LABELS = {
        "project_base": "Projektvorbereitung",
        "analysis": "Bestandsaufnahme",
        "concept": "Planung",
        "design_per_page": "Gestaltung",
        "dev_per_page": "Ausführung",
        "content_per_page": "Texterstellung",
        "seo_setup": "Grundoptimierung",
        "seo_per_page": "Optimierung pro Seite",
        "branding": "Außenauftritt",
        "cms_setup": "Systemeinrichtung",
        "performance_boost": "Leistungsoptimierung"
    }

    BENEFITS = {
        "project_base": "Sorgt für einen reibungslosen Start.",
        "analysis": "Zeigt frühzeitig mögliche Probleme.",
        "concept": "Gibt eine klare Richtung vor.",
        "design_per_page": "Sorgt für einen professionellen Eindruck.",
        "dev_per_page": "Gewährleistet eine saubere Umsetzung.",
        "content_per_page": "Verbessert die Auffindbarkeit.",
        "seo_setup": "Bringt Sie grundsätzlich in die Sichtbarkeit.",
        "seo_per_page": "Verbessert die Platzierung bei Google.",
        "branding": "Stärkt das Vertrauen Ihrer Kunden.",
        "cms_setup": "Ermöglicht einfache Pflege Ihrer Inhalte.",
        "performance_boost": "Sorgt für schnelle Ladezeiten."
    }

    positions = []

    for item in breakdown:

        key = item.get("key") or item.get("name")
        price = item.get("price", 0)
        qty = item.get("quantity", 1)

        title = LABELS.get(key, key)
        benefit = BENEFITS.get(key, "Trägt zum Projekterfolg bei.")

        # --------------------------------------------------
        # HANDWERKER-SPRACHE (Upgrade!)
        # --------------------------------------------------

        if industry == "handwerk":
            benefit = benefit.replace("Projekt", "Auftrag")
            benefit = benefit.replace("Umsetzung", "Ausführung")

        # --------------------------------------------------
        # DETAILS
        # --------------------------------------------------

        if qty > 1:
            detail = f"{int(qty)} Einheiten"
        else:
            detail = "Pauschal"

        positions.append({
            "title": title,
            "description": benefit,
            "detail": detail,
            "price": price
        })

        # =========================================================
        # 4. EINWÄNDE (ECHTE VERKAUFSLOGIK)
        # =========================================================

        objections = []

        # --------------------------------------------------
        # PREIS
        # --------------------------------------------------

        objections.append({
            "title": "Warum liegt der Preis auf diesem Niveau?",
            "text": "Wir kalkulieren so, dass die Ausführung sauber und zuverlässig funktioniert. "
                    "Günstigere Lösungen sparen oft an wichtigen Stellen – das führt später zu Problemen."
        })

        # --------------------------------------------------
        # UMFANG
        # --------------------------------------------------

        objections.append({
            "title": "Brauche ich wirklich alle Leistungen?",
            "text": "Die einzelnen Punkte greifen ineinander. Wenn man etwas weglässt, "
                    "funktioniert das Gesamtergebnis oft nicht wie gewünscht."
        })

        # --------------------------------------------------
        # BRANCHENLOGIK
        # --------------------------------------------------

        if industry == "handwerk":
            objections.append({
                "title": "Wie zuverlässig ist die Umsetzung?",
                "text": "Wir arbeiten strukturiert und termingerecht, sodass Sie sich auf die Ausführung verlassen können."
            })

        # --------------------------------------------------
        # ANFRAGETYP
        # --------------------------------------------------

        if request_type == "urgent":
            objections.append({
                "title": "Wie schnell kann es losgehen?",
                "text": "Wir priorisieren Ihr Anliegen und starten so schnell wie möglich."
            })

        if request_type == "event":
            objections.append({
                "title": "Was passiert, wenn etwas nicht klappt?",
                "text": "Wir planen so, dass alles reibungslos läuft und reagieren flexibel, falls etwas angepasst werden muss."
            })

        # =========================================================
        # 5. ABSCHLUSS (CONVERSION!)
        # =========================================================

        if closing_style == "locker":
            closing = "Wenn das für Sie passt, geben Sie uns kurz Bescheid – wir kümmern uns um alles Weitere."

        elif closing_style == "klassisch":
            closing = "Wir freuen uns auf Ihre Rückmeldung und stehen für Rückfragen jederzeit zur Verfügung."

        else:
            closing = "Geben Sie uns kurz Bescheid, wenn wir starten sollen."
            
        # =========================================================
        # 6. FULL OFFER TEXT (🔥 DAS EIGENTLICHE ANGEBOT)
        # =========================================================

        # ANREDE
        if formality == "du":
            greeting_line = "Hallo,"
        else:
            greeting_line = "Guten Tag,"

        # ZIELE TEXT
        goals_text = "\n".join([f"- {g}" for g in goals])

        # POSITIONEN TEXT
        positions_text = ""

        for p in positions:
            positions_text += f"{p['title']}\n"
            positions_text += f"{p['description']}\n"
            positions_text += f"{p['detail']} – {p['price']} €\n\n"

        # EINWÄNDE TEXT (optional)
        objections_text = ""

        if objections:
            objections_text += "Wichtige Hinweise:\n\n"
            for o in objections:
                objections_text += f"{o['title']}\n{o['text']}\n\n"

        # FINALER TEXT
        full_text = f"""
    {greeting_line}

    vielen Dank für Ihre Anfrage.

    Sie haben geschrieben:
    "{message}"

    Gerne erstellen wir Ihnen folgendes Angebot:

    Ziel der Umsetzung:
    {goals_text}

    Leistungsübersicht:
    {positions_text}

    Gesamtpreis: {total} €

    {objections_text}

    {closing}

    Mit freundlichen Grüßen  
    {company_name}
    """.strip()

    # =========================================================
    # FINAL STRUCTURE
    # =========================================================

    return {
        "intro": intro.strip(),
        "goals": goals,
        "positions": positions,
        "packages": packages,
        "total": total,
        "objections": objections,
        "closing": closing,
        "full_text": full_text
    }