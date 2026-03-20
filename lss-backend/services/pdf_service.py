from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm


# --------------------------------------------------
# FORMATIERUNG €
# --------------------------------------------------

def format_price(value: float) -> str:
    try:
        return f"{value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") + " €"
    except:
        return "0,00 €"


# --------------------------------------------------
# PDF GENERATOR
# --------------------------------------------------

def generate_offer_pdf(offer, company, meta, filename="angebot.pdf"):
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    elements = []

    # --------------------------------------------------
    # LOGO
    # --------------------------------------------------

    if company.get("logo"):
        elements.append(Image(company["logo"], width=4*cm, height=2*cm))
        elements.append(Spacer(1, 12))

    # --------------------------------------------------
    # FIRMA
    # --------------------------------------------------

    elements.append(Paragraph(f"<b>{company.get('name', '')}</b>", styles["Normal"]))
    elements.append(Paragraph(company.get("address", ""), styles["Normal"]))
    elements.append(Spacer(1, 12))

    # --------------------------------------------------
    # META
    # --------------------------------------------------

    elements.append(Paragraph(f"Kunde: {meta.get('customer_name', 'Unbekannt')}", styles["Normal"]))
    elements.append(Paragraph(f"Datum: {meta.get('date', '-')}", styles["Normal"]))
    elements.append(Spacer(1, 12))

    # --------------------------------------------------
    # TITEL
    # --------------------------------------------------

    elements.append(Paragraph(meta.get("title", "Angebot"), styles["Title"]))
    elements.append(Spacer(1, 12))

    # --------------------------------------------------
    # EINLEITUNG
    # --------------------------------------------------

    if meta.get("intro"):
        elements.append(Paragraph(meta["intro"], styles["Normal"]))
        elements.append(Spacer(1, 12))

    # --------------------------------------------------
    # POSITIONEN
    # --------------------------------------------------

    for pos in offer.get("positions", []):
        pos_total = format_price(pos.get("total", 0))

        elements.append(
            Paragraph(f"<b>{pos.get('title', '')}</b>: {pos_total}", styles["Normal"])
        )
        elements.append(Spacer(1, 6))

        for t in pos.get("tasks", []):

            # ----------------------------------
            # SAFE VALUES
            # ----------------------------------

            hours = t.get("hours") or 0
            rate_val = t.get("rate") or 0
            cost_val = t.get("cost") or 0

            task_name = t.get("task", "")

            # ----------------------------------
            # SAFE CAST
            # ----------------------------------

            try:
                hours = float(hours)
            except:
                hours = 0

            try:
                rate_val = float(rate_val)
            except:
                rate_val = 0

            cost = format_price(cost_val)

            # ----------------------------------
            # LOGIK
            # ----------------------------------

            if hours > 0 and rate_val > 0:
                rate = format_price(rate_val)
                line = f"- {task_name} ({int(hours)}h × {rate} = {cost})"
            else:
                line = f"- {task_name}: {cost}"

            # ----------------------------------
            # OUTPUT
            # ----------------------------------

            elements.append(Paragraph(line, styles["Normal"]))

    # --------------------------------------------------
    # GESAMT
    # --------------------------------------------------

    total = format_price(offer.get("total", 0))

    elements.append(
        Paragraph(f"<b>Gesamt: {total}</b>", styles["Heading2"])
    )
    elements.append(Spacer(1, 20))

    # --------------------------------------------------
    # ABSCHLUSS
    # --------------------------------------------------

    if meta.get("outro"):
        elements.append(Paragraph(meta["outro"], styles["Normal"]))

    doc.build(elements)

    return filename


# --------------------------------------------------
# TEST
# --------------------------------------------------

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