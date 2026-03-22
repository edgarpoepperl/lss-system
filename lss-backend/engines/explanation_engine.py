def explain_items(items: list, context: dict):

    results = []

    pages = context.get("pages", 0)

    for item in items:

        explanation = ""
        benefit = ""

        # --------------------------------------------------
        # DESIGN
        # --------------------------------------------------

        if "design" in item:
            explanation = "Gestaltung der Website für eine professionelle Darstellung."
            benefit = "Sorgt für einen starken ersten Eindruck und mehr Vertrauen bei Ihren Kunden."

        # --------------------------------------------------
        # DEVELOPMENT
        # --------------------------------------------------

        elif "dev" in item:
            explanation = "Technische Umsetzung der Website inklusive Struktur und Funktionen."
            benefit = "Gewährleistet eine stabile und funktionierende Website ohne technische Probleme."

        # --------------------------------------------------
        # CONTENT
        # --------------------------------------------------

        elif "content" in item:
            explanation = "Erstellung von Texten für Ihre Website."

            if pages >= 8:
                benefit = "Strukturiert Ihre Inhalte klar und verbessert gleichzeitig Ihre Sichtbarkeit bei Google."
            else:
                benefit = "Sorgt für verständliche Inhalte, die Ihre Kunden überzeugen."

        # --------------------------------------------------
        # SEO
        # --------------------------------------------------

        elif "seo" in item:
            explanation = "Optimierung Ihrer Website für Suchmaschinen."

            if pages >= 6:
                benefit = "Erhöht Ihre Reichweite und bringt kontinuierlich neue Kunden über Google."
            else:
                benefit = "Sorgt dafür, dass Ihre Website überhaupt gefunden wird."

        # --------------------------------------------------
        # CMS
        # --------------------------------------------------

        elif "cms" in item:
            explanation = "Einrichtung eines Systems zur einfachen Pflege Ihrer Inhalte."
            benefit = "Ermöglicht Ihnen, Inhalte später selbst zu ändern, ohne technische Kenntnisse."

        # --------------------------------------------------
        # PERFORMANCE
        # --------------------------------------------------

        elif "performance" in item:
            explanation = "Optimierung der Ladezeiten Ihrer Website."
            benefit = "Verbessert Nutzererfahrung und Ranking bei Google."

        # --------------------------------------------------
        # STRATEGIE
        # --------------------------------------------------

        elif "concept" in item:
            explanation = "Strategische Planung für Aufbau und Zielstruktur."
            benefit = "Verhindert Fehlentscheidungen und sorgt für eine klare Ausrichtung."

        elif "project_base" in item:
            explanation = "Grundsetup und Projektstruktur."
            benefit = "Sorgt für einen reibungslosen Ablauf und spart Zeit im gesamten Projekt."

        # --------------------------------------------------
        # FALLBACK
        # --------------------------------------------------

        else:
            explanation = "Leistung zur Umsetzung Ihres Projekts."
            benefit = "Trägt zum erfolgreichen Gesamtprojekt bei."

        results.append({
            "name": item,
            "explanation": explanation,
            "benefit": benefit
        })

    return results