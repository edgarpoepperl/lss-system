# =========================================================
# PDF SERVICE (NEU – VERKAUFSORIENTIERT)
# =========================================================

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from datetime import datetime


# =========================================================
# FORMAT €
# =========================================================

def format_price(value: float) -> str:
    try:
        return f"{value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") + " €"
    except:
        return "0,00 €"


# =========================================================
# PDF GENERATOR
# =========================================================

def generate_offer_pdf(offer, company=None, meta=None, filename="angebot.pdf"):

    company = company or {}
    meta = meta or {}

    meta.setdefault("date", datetime.now().strftime("%d.%m.%Y"))
    meta.setdefault("title", "Angebot")
    meta.setdefault("customer_name", "Unbekannt")

    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    elements = []

    # =========================================================
    # HEADER
    # =========================================================

    elements.append(Paragraph(f"<b>{company.get('name', '')}</b>", styles["Normal"]))
    elements.append(Paragraph(company.get("address", ""), styles["Normal"]))
    elements.append(Spacer(1, 12))

    elements.append(Paragraph(f"Kunde: {meta.get('customer_name')}", styles["Normal"]))
    elements.append(Paragraph(f"Datum: {meta.get('date')}", styles["Normal"]))
    elements.append(Spacer(1, 12))

    elements.append(Paragraph(f"<b>{meta.get('title')}</b>", styles["Title"]))
    elements.append(Spacer(1, 16))

    # =========================================================
    # EINSTIEG (🔥 VERKAUF!)
    # =========================================================

    if offer.get("intro"):
        elements.append(Paragraph("<b>Ihr Projekt</b>", styles["Heading2"]))
        elements.append(Spacer(1, 8))
        elements.append(Paragraph(offer["intro"], styles["Normal"]))
        elements.append(Spacer(1, 16))

    # =========================================================
    # ZIELE
    # =========================================================

    goals = offer.get("goals", [])

    if goals:
        elements.append(Paragraph("<b>Ziel des Projekts</b>", styles["Heading2"]))
        elements.append(Spacer(1, 8))

        for g in goals:
            elements.append(Paragraph(f"• {g}", styles["Normal"]))

        elements.append(Spacer(1, 16))

    # =========================================================
    # LEISTUNGEN (TABELLE)
    # =========================================================

    positions = offer.get("positions", [])

    if positions:
        elements.append(Paragraph("<b>Leistungsübersicht</b>", styles["Heading2"]))
        elements.append(Spacer(1, 8))

        table_data = [["Leistung", "Details", "Preis"]]

        for p in positions:
            table_data.append([
                p.get("title", ""),
                p.get("description", ""),
                format_price(p.get("price", 0))
            ])

        table = Table(table_data, colWidths=[180, 220, 80])

        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),

            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ]))

        elements.append(table)
        elements.append(Spacer(1, 16))

    # =========================================================
    # PAKETE (🔥 ENTSCHEIDUNGSHILFE)
    # =========================================================

    packages = offer.get("packages", [])

    if packages:
        elements.append(Paragraph("<b>Empfohlene Pakete</b>", styles["Heading2"]))
        elements.append(Spacer(1, 12))

        for pkg in packages:

            name = pkg.get("name", "")
            price = format_price(pkg.get("price", 0))
            desc = pkg.get("description", "")
            features = pkg.get("features", [])

            label = name
            if pkg.get("recommended"):
                label += " (Empfohlen)"

            elements.append(Paragraph(f"<b>{label}</b>", styles["Heading3"]))
            elements.append(Paragraph(desc, styles["Normal"]))
            elements.append(Paragraph(f"<b>{price}</b>", styles["Normal"]))

            for f in features:
                elements.append(Paragraph(f"• {f}", styles["Normal"]))

            elements.append(Spacer(1, 12))

    # =========================================================
    # EINWÄNDE (🔥 CLOSING BOOSTER)
    # =========================================================

    objections = offer.get("objections", [])

    if objections:
        elements.append(Paragraph("<b>Häufige Fragen</b>", styles["Heading2"]))
        elements.append(Spacer(1, 8))

        for o in objections:
            elements.append(Paragraph(f"<b>{o['title']}</b>", styles["Normal"]))
            elements.append(Paragraph(o["text"], styles["Normal"]))
            elements.append(Spacer(1, 8))

    # =========================================================
    # GESAMTPREIS
    # =========================================================

    total = format_price(offer.get("total", 0))

    elements.append(Spacer(1, 16))
    elements.append(Paragraph(f"<b>Gesamtpreis: {total}</b>", styles["Heading2"]))

    # =========================================================
    # ABSCHLUSS (🔥 CALL TO ACTION)
    # =========================================================

    elements.append(Spacer(1, 16))
    elements.append(Paragraph(
        "Wenn das für Sie passt, können wir direkt starten. "
        "Geben Sie uns einfach kurz Bescheid.",
        styles["Normal"]
    ))

    # =========================================================
    # BUILD
    # =========================================================

    doc.build(elements)

    return filename