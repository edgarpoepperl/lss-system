def build_explanation(analysis, item_ids):

    reasons = []

    project = analysis.get("project")
    needs = analysis.get("needs", [])
    subtype = analysis.get("subtype")

    # ----------------------------------------
    # PROJEKT
    # ----------------------------------------

    if project == "Website Projekt":
        reasons.append("Website-Projekt erkannt → Grundstruktur erforderlich")

    # ----------------------------------------
    # SEO
    # ----------------------------------------

    if "seo" in needs:
        reasons.append("SEO-Bedarf erkannt → bessere Google-Sichtbarkeit")

    # ----------------------------------------
    # CONTENT
    # ----------------------------------------

    if "content" in needs:
        reasons.append("Content-Bedarf erkannt → professionelle Inhalte notwendig")

    # ----------------------------------------
    # LANDINGPAGE
    # ----------------------------------------

    if subtype == "landingpage":
        reasons.append("Landingpage erkannt → Fokus auf Conversion und Kampagnen")

    # ----------------------------------------
    # FALLBACK
    # ----------------------------------------

    if not reasons:
        reasons.append("Standardprojekt → Basisstruktur empfohlen")

    return reasons
