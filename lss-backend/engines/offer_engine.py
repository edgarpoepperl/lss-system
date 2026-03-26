# =========================================================
# OFFER ENGINE (VERKAUFSPSYCHOLOGIE)
# =========================================================

def build_offer(lead, context, breakdown, total, packages, explanations):

    print("\n🧾 OFFER ENGINE START")

    name = lead.name or "Kunde"

    # ==================================================
    # 1. HOOK (Problem → Lösung)
    # ==================================================

    intro = f"""
Sehr geehrte Damen und Herren,

vielen Dank für Ihre Anfrage.

Sie möchten Ihre Website verbessern und gezielt mehr Sichtbarkeit sowie Kundenanfragen generieren.
Genau darauf ist dieses Angebot ausgerichtet.
"""

    # ==================================================
    # 2. LEISTUNGEN + NUTZEN
    # ==================================================

    services_text = "\n\nLeistungsübersicht:\n"

    for e in explanations:
        services_text += f"""
• {e['name'].replace("_", " ").title()}
  {e['explanation']}
  → {e['benefit']}
"""

    # ==================================================
    # 3. PREISAUFBAU
    # ==================================================

    pricing_text = "\n\nPreisübersicht:\n"

    for b in breakdown:
        pricing_text += f"• {b['name']}: {b['price']} €\n"

    pricing_text += f"\nGesamtpreis: {total} €\n"

    # ==================================================
    # 4. PAKETE (UPSELL)
    # ==================================================

    package_text = "\n\nEmpfohlene Pakete:\n"

    for p in packages:
        mark = " (Empfohlen)" if p.get("recommended") else ""
        package_text += f"• {p['name']}{mark}: {p['price']} €\n  {p['description']}\n"

    # ==================================================
    # 5. ABSCHLUSS (CTA)
    # ==================================================

    closing = """
Gerne besprechen wir die nächsten Schritte persönlich und passen das Angebot bei Bedarf individuell an.

Wenn Sie möchten, können wir direkt starten.

Mit freundlichen Grüßen  
Ihr Team
"""

    # ==================================================
    # FINAL TEXT
    # ==================================================

    full_text = intro + services_text + pricing_text + package_text + closing

    print("✅ OFFER TEXT ERSTELLT")

    return {
        "text": full_text,
        "price": total,
        "breakdown": breakdown,
        "packages": packages
    }