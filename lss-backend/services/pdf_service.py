# =========================================================
# PDF SERVICE (FINAL – STABIL + VERKAUFSSTARK)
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

def format_price(value):
    try:
        return f"{float(value):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") + " €"
    except:
        return "0,00 €"


# =========================================================
# SAFE GET
# =========================================================

def safe_list(value):
    return value if isinstance(value, list) else []


# =========================================================
# PDF GENERATOR
# =========================================================

def generate_offer_pdf(offer, company=None, meta=None, filename="angebot.pdf"):

    company = company or {}
    meta = meta or {}

    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(filename)

    elements = []

    meta.setdefault("date", datetime.now().strftime("%d.%m.%Y"))
    meta.setdefault("title", "Individuelles Angebot")
    meta.setdefault("customer_name", "Unbekannt")

    # =========================================================
    # HEADER
    # =========================================================

    elements.append(Paragraph(f"<b>{company.get('name', '')}</b>", styles["Normal"]))
    elements.append(Paragraph(company.get("address", ""), styles["Normal"]))
    elements.append(Spacer(1, 12))

    elements.append(Paragraph(f"Kunde: {meta.get('customer_name')}", styles["Normal"]))
    elements.append(Paragraph(f"Datum: {meta.get('date')}", styles["Normal"]))
    elements.append(Spacer(1, 16))

    elements.append(Paragraph(f"<b>{meta.get('title')}</b>", styles["Title"]))
    elements.append(Spacer(1, 20))

    # =========================================================
    # INTRO (falls vorhanden)
    # =========================================================

    if offer.get("text"):
        elements.append(Paragraph("<b>Projektbeschreibung</b>", styles["Heading2"]))
        elements.append(Spacer(1, 8))

        for line in offer["text"].split("\n"):
            if line.strip():
                elements.append(Paragraph(line, styles["Normal"]))
                elements.append(Spacer(1, 6))

        elements.append(Spacer(1, 16))

    # =========================================================
    # BREAKDOWN (🔥 WICHTIG!)
    # =========================================================

    breakdown = safe_list(offer.get("breakdown"))

    if breakdown:
        elements.append(Paragraph("<b>Preisaufbau</b>", styles["Heading2"]))
        elements.append(Spacer(1, 8))

        table_data = [["Leistung", "Preis"]]

        for b in breakdown:
            table_data.append([
                str(b.get("name", "")),
                format_price(b.get("price", 0))
            ])

        table = Table(table_data, colWidths=[300, 100])

        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ]))

        elements.append(table)
        elements.append(Spacer(1, 16))

    # =========================================================
    # ERKLÄRUNGEN (🔥 SALES!)
    # =========================================================

    explanations = safe_list(offer.get("explanations"))

    if explanations:
        elements.append(Paragraph("<b>Warum diese Leistungen sinnvoll sind</b>", styles["Heading2"]))
        elements.append(Spacer(1, 8))

        for e in explanations:
            elements.append(Paragraph(f"<b>{e.get('name','')}</b>", styles["Normal"]))
            elements.append(Paragraph(e.get("explanation", ""), styles["Normal"]))
            elements.append(Paragraph(f"<i>{e.get('benefit','')}</i>", styles["Normal"]))
            elements.append(Spacer(1, 10))

    # =========================================================
    # PAKETE
    # =========================================================

    packages = safe_list(offer.get("packages"))

    if packages:
        elements.append(Paragraph("<b>Empfohlene Pakete</b>", styles["Heading2"]))
        elements.append(Spacer(1, 10))

        for p in packages:
            label = p.get("name", "")

            if p.get("recommended"):
                label += " (Empfohlen)"

            elements.append(Paragraph(f"<b>{label}</b>", styles["Heading3"]))
            elements.append(Paragraph(p.get("description", ""), styles["Normal"]))
            elements.append(Paragraph(format_price(p.get("price", 0)), styles["Normal"]))

            for f in p.get("features", []):
                elements.append(Paragraph(f"• {f}", styles["Normal"]))

            elements.append(Spacer(1, 12))

    # =========================================================
    # GESAMTPREIS
    # =========================================================

    total = format_price(offer.get("price", offer.get("total", 0)))

    elements.append(Spacer(1, 20))
    elements.append(Paragraph(f"<b>Gesamtpreis: {total}</b>", styles["Heading2"]))

    # =========================================================
    # CTA (ABSCHLUSS)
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

    print(f"📄 PDF erstellt: {filename}")

    return filename