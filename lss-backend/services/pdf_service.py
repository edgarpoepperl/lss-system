# =========================================================
# PDF SERVICE (FINAL STABLE VERSION)
# =========================================================

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm

import os


# =========================================================
# MAIN FUNCTION
# =========================================================

def generate_offer_pdf(offer: dict, filename: str):

    print("\n📄 PDF GENERATION START")

    doc = SimpleDocTemplate(filename, pagesize=A4)
    styles = getSampleStyleSheet()

    elements = []

    # =========================================================
    # LOGO + HEADER
    # =========================================================

    if os.path.exists("static/logo/epoe_logo.png"):
        logo = Image("static/logo/epoe_logo.png", width=50*mm, height=20*mm)
        logo._restrictSize(50*mm, 20*mm)
        elements.append(logo)

    elements.append(Spacer(1, 10))

    elements.append(Paragraph("<b>EPOSS360 Angebot</b>", styles["Title"]))
    elements.append(Spacer(1, 5))

    elements.append(Paragraph(
        "Birkenstr. 13<br/>56581 Kurtscheid",
        styles["Normal"]
    ))

    elements.append(Spacer(1, 15))

    # =========================================================
    # EINLEITUNG
    # =========================================================

    text = offer.get("text", "")
    if text:
        elements.append(Paragraph(text.replace("\n", "<br/>"), styles["Normal"]))
        elements.append(Spacer(1, 15))

    # =========================================================
    # TABELLE
    # =========================================================

    table_data = [["Leistung", "Einzelpreis", "Menge", "Gesamt"]]

    for item in offer.get("breakdown", []):
        table_data.append([
            item.get("name", "-"),
            f"{item.get('unit_price', 0)} €",
            str(item.get("quantity", 1)),
            f"{item.get('price', 0)} €"
        ])

    table = Table(table_data, colWidths=[200, 80, 60, 100])

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (1, 1), (-1, -1), "RIGHT")
    ]))

    elements.append(table)
    elements.append(Spacer(1, 15))

    # =========================================================
    # GESAMTPREIS
    # =========================================================

    total = offer.get("total", 0)

    elements.append(Paragraph(
        f"<b>Gesamtpreis: {round(total, 2)} €</b>",
        styles["Heading2"]
    ))

    elements.append(Spacer(1, 10))

    # =========================================================
    # MWST HINWEIS
    # =========================================================

    elements.append(Paragraph(
        "Alle Preise verstehen sich zzgl. der gesetzlichen Mehrwertsteuer.",
        styles["Normal"]
    ))

    elements.append(Spacer(1, 20))

    # =========================================================
    # ABSCHLUSS
    # =========================================================

    elements.append(Paragraph(
        "Vielen Dank für Ihr Vertrauen.<br/>Wir freuen uns auf die Zusammenarbeit.",
        styles["Normal"]
    ))

    # =========================================================
    # BUILD PDF
    # =========================================================

    doc.build(elements)

    print("✅ PDF ERSTELLT:", filename)

    return filename