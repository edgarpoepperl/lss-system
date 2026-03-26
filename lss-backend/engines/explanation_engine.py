# =========================================================
# EXPLANATION ENGINE (HYBRID: LOGIK + VERKAUF)
# =========================================================

def explain_items(items: list, context: dict):

    results = []

    pages = context.get("pages", 1)
    features = context.get("features", [])
    request_type = context.get("request_type")

    for item in items:

        explanation = ""
        benefit = ""

        # ==================================================
        # ANALYSE
        # ==================================================

        if item == "analysis":
            explanation = "Analyse Ihrer aktuellen Situation und Anforderungen."
            benefit = "Verhindert Fehlentscheidungen und sorgt für eine saubere Grundlage."

        # ==================================================
        # KONZEPT
        # ==================================================

        elif item == "concept":
            explanation = "Strategische Planung und Struktur der Website."
            benefit = "Sorgt für Klarheit, bessere Nutzerführung und höhere Conversion."

        # ==================================================
        # DESIGN
        # ==================================================

        elif "design" in item:
            explanation = f"Individuelle Gestaltung für {pages} Seite(n)."
            benefit = "Sorgt für einen starken ersten Eindruck und mehr Vertrauen bei Ihren Kunden."

        # ==================================================
        # DEVELOPMENT
        # ==================================================

        elif "dev" in item:
            explanation = f"Technische Umsetzung für {pages} Seite(n)."
            benefit = "Gewährleistet eine stabile, schnelle und funktionierende Website."

        # ==================================================
        # SEO
        # ==================================================

        elif item == "seo_setup":
            explanation = "Grundlegende SEO-Einrichtung Ihrer Website."
            benefit = "Sorgt dafür, dass Ihre Website überhaupt bei Google gefunden wird."

        elif item == "seo_per_page":
            explanation = f"SEO-Optimierung für {pages} Seite(n)."

            if pages >= 5:
                benefit = "Erhöht nachhaltig Ihre Reichweite und bringt kontinuierlich neue Kunden."
            else:
                benefit = "Verbessert die Sichtbarkeit Ihrer wichtigsten Inhalte."

        # ==================================================
        # CONTENT
        # ==================================================

        elif item == "content_per_page":
            explanation = f"Texterstellung für {pages} Seite(n)."

            if pages >= 6:
                benefit = "Strukturiert Inhalte klar und verbessert zusätzlich Ihr Google-Ranking."
            else:
                benefit = "Sorgt für verständliche Inhalte, die Ihre Kunden überzeugen."

        # ==================================================
        # PROJEKT BASIS
        # ==================================================

        elif item == "project_base":
            explanation = "Grundsetup und technische Basisstruktur des Projekts."
            benefit = "Sorgt für einen reibungslosen Ablauf und spart Zeit im gesamten Projekt."

        # ==================================================
        # CMS
        # ==================================================

        elif "cms" in item:
            explanation = "Einrichtung eines Content-Management-Systems."
            benefit = "Sie können Inhalte später selbst ändern – ohne Technikstress."

        # ==================================================
        # PERFORMANCE
        # ==================================================

        elif "performance" in item:
            explanation = "Optimierung der Ladezeiten und Performance."
            benefit = "Verbessert Nutzererlebnis und Google-Ranking deutlich."

        # ==================================================
        # REQUEST TYPE BOOST
        # ==================================================

        if request_type == "optimization":
            benefit += " Besonders wichtig, da es sich um eine Optimierung bestehender Strukturen handelt."

        # ==================================================
        # FALLBACK
        # ==================================================

        if not explanation:
            explanation = f"Leistung: {item}"
            benefit = "Unterstützt die erfolgreiche Umsetzung Ihres Projekts."

        results.append({
            "key": item,
            "name": humanize_item(item),
            "explanation": explanation,
            "benefit": benefit
        })

    return results


# =========================================================
# HUMANIZE (🔥 WICHTIG FÜR UI)
# =========================================================

def humanize_item(item: str) -> str:

    mapping = {
        "analysis": "Analyse",
        "concept": "Konzept",
        "design_per_page": "Design",
        "dev_per_page": "Technische Umsetzung",
        "seo_setup": "SEO Grundoptimierung",
        "seo_per_page": "SEO pro Seite",
        "content_per_page": "Texterstellung",
        "project_base": "Projektbasis"
    }

    return mapping.get(item, item.replace("_", " ").title())