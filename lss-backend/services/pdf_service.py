from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm


def generate_offer_pdf(offer, company, meta, filename="angebot.pdf"):
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    elements = []

    # LOGO
    if company.get("logo"):
        elements.append(Image(company["logo"], width=4*cm, height=2*cm))
        elements.append(Spacer(1, 12))

    # FIRMA
    elements.append(Paragraph(f"<b>{company['name']}</b>", styles["Normal"]))
    elements.append(Paragraph(company["address"], styles["Normal"]))
    elements.append(Spacer(1, 12))

    # KUNDE / DATUM
    elements.append(Paragraph(f"Kunde: {meta['customer_name']}", styles["Normal"]))
    elements.append(Paragraph(f"Datum: {meta['date']}", styles["Normal"]))
    elements.append(Spacer(1, 12))

    # TITEL
    elements.append(Paragraph(meta["title"], styles["Title"]))
    elements.append(Spacer(1, 12))

    # EINLEITUNG
    elements.append(Paragraph(meta["intro"], styles["Normal"]))
    elements.append(Spacer(1, 12))

    # POSITIONEN
    for pos in offer["positions"]:
        elements.append(Paragraph(f"<b>{pos['title']}</b>: {pos['total']} €", styles["Normal"]))
        elements.append(Spacer(1, 6))

        for t in pos["tasks"]:
            line = f"- {t['task']} ({t['hours']}h x {t['rate']}€ = {t['cost']}€)"
            elements.append(Paragraph(line, styles["Normal"]))

        elements.append(Spacer(1, 12))

    # GESAMT
    elements.append(Paragraph(f"<b>Gesamt: {offer['total']} €</b>", styles["Heading2"]))
    elements.append(Spacer(1, 20))

    # ABSCHLUSS
    elements.append(Paragraph(meta["outro"], styles["Normal"]))

    doc.build(elements)

    return filename

if __name__ == "__main__":
    test_offer = {
        "positions": [
            {
                "title": "Test Modul",
                "tasks": [
                    {"task": "Test Task", "hours": 2, "rate": 100, "cost": 200}
                ],
                "total": 200
            }
        ],
        "total": 200
    }

    company = {
        "name": "Test Firma",
        "address": "Teststraße 1",
        "logo": None
    }

    meta = {
        "customer_name": "Max Mustermann",
        "date": "18.03.2026",
        "title": "Test Angebot",
        "intro": "Einleitung",
        "outro": "Abschluss"
    }

    print("STARTE PDF TEST")

    generate_offer_pdf(test_offer, company, meta, "./static/test.pdf")

    print("PDF TEST FERTIG")