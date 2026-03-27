# =========================================================
# OFFER ENGINE (FINAL – FIXED SYNTAX)
# =========================================================

def build_offer(
    lead,
    context,
    breakdown,
    total,
    packages,
    explanations,
    upsells=None
):

    print("\n🧠 OFFER ENGINE START")
    if hasattr(lead, "current_engine"):
        lead.current_engine = "offer_engine"
    upsells = upsells or []
    explanations = explanations or []
    packages = packages or []

    message = (lead.message or "").strip()

    # --------------------------------------------------
    # PROBLEM
    # --------------------------------------------------

    problem_block = f"""
Sie möchten aktuell: "{message}".

Es geht dabei nicht nur um Umsetzung,
sondern um Sichtbarkeit, Vertrauen und neue Anfragen.
"""

    # --------------------------------------------------
    # LÖSUNG
    # --------------------------------------------------

    solution_block = """
Dafür wurde dieses Angebot strukturiert aufgebaut.

Sie erhalten ein System aus abgestimmten Maßnahmen,
das gezielt Ergebnisse erzeugt.
"""

    # --------------------------------------------------
    # NUTZEN
    # --------------------------------------------------

    benefit_lines = []

    for e in explanations:
        benefit = e.get("benefit")
        if benefit:
            benefit_lines.append(f"- {benefit}")

    benefits_block = "\n".join(benefit_lines) or "- Klare Struktur\n- Saubere Umsetzung\n- Messbare Ergebnisse"

    # --------------------------------------------------
    # PREIS
    # --------------------------------------------------

    price_block = f"""
Investition:

👉 {round(total, 2)} €

Sie investieren nicht in einzelne Positionen,
sondern in ein funktionierendes Gesamtsystem.
"""

    # --------------------------------------------------
    # PAKETE
    # --------------------------------------------------

    package_lines = []

    for p in packages:
        label = " ⭐ EMPFOHLEN" if p.get("recommended") else ""

        package_lines.append(f"""
{p.get("name")}{label}
→ {p.get("description")}
→ {p.get("price")} €
""")

    packages_block = "\n".join(package_lines)

    # --------------------------------------------------
    # UPSELLS
    # --------------------------------------------------

    upsell_block = ""

    if upsells:
        upsell_lines = []

        for u in upsells:
            upsell_lines.append(f"""
{u.get("title")}
→ {u.get("reason")}
→ {u.get("benefit")}
""")

        upsell_block = f"""
Zusätzlich sinnvoll für Sie:

{"".join(upsell_lines)}
"""

    # --------------------------------------------------
    # DRUCK
    # --------------------------------------------------

    urgency_block = """
Je früher Sie starten, desto schneller entstehen Ergebnisse.

Viele Projekte scheitern nicht an der Idee,
sondern daran, dass sie nicht umgesetzt werden.
"""

    # --------------------------------------------------
    # FINAL
    # --------------------------------------------------

    final_text = f"""
{problem_block}

{solution_block}

Das bedeutet für Sie:

{benefits_block}

{price_block}

Ihre Optionen:

{packages_block}

{upsell_block}

{urgency_block}
"""

    return {
        "text": final_text,
        "price": total,
        "packages": packages,
        "upsells": upsells
    }