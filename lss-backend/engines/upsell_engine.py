# =========================================================
# UPSELL ENGINE (SMART RECOMMENDATIONS)
# =========================================================

def build_upsells(context, items, breakdown):

    print("\n🚀 UPSELL ENGINE START")

    upsells = []
    item_keys = [i if isinstance(i, str) else i.get("key") for i in items]

    # --------------------------------------------------
    # WEBSITE → SEO
    # --------------------------------------------------

    if "design_per_page" in item_keys and "seo_setup" not in item_keys:
        upsells.append({
            "type": "cross_sell",
            "title": "SEO Optimierung",
            "reason": "Ihre Website wird nur gefunden, wenn sie auch sichtbar ist",
            "benefit": "Mehr Besucher über Google ohne zusätzliche Werbung",
        })

    # --------------------------------------------------
    # SEO → CONTENT
    # --------------------------------------------------

    if "seo_setup" in item_keys and "content_page" not in item_keys:
        upsells.append({
            "type": "upsell",
            "title": "SEO Content",
            "reason": "SEO funktioniert nur mit den richtigen Inhalten",
            "benefit": "Bessere Rankings und mehr qualifizierte Anfragen",
        })

    # --------------------------------------------------
    # PROJEKT → WARTUNG
    # --------------------------------------------------

    upsells.append({
        "type": "cross_sell",
        "title": "Wartung & Betreuung",
        "reason": "Nach der Umsetzung beginnt die eigentliche Arbeit",
        "benefit": "Sicherheit, Updates und kontinuierliche Verbesserung",
    })

    print("🚀 UPSELLS:", upsells)

    return upsells