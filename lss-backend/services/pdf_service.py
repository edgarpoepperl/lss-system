from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
import os
from datetime import datetime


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
    # DEFAULTS (verhindert deine bisherigen Fehler)
    # --------------------------------------------------

    company = company or {}
    meta = meta or {}

    meta.setdefault("date", datetime.now().strftime("%d.%m.%Y"))
    meta.setdefault("title", "Angebot")
    meta.setdefault("customer_name", "Unbekannt")

    # --------------------------------------------------
    # LOGO (FIX: SVG wird ignoriert → optional PNG nutzen)
    # --------------------------------------------------

    logo_path = company.get("logo") or "./static/logo/epoe_logo.png"

    if os.path.exists(logo_path):
        try:
            elements.append(Image(logo_path, width=5 * cm, height=1 * cm))
            elements.append(Spacer(1, 12))
        except:
            pass

    # --------------------------------------------------
    # FIRMA
    # --------------------------------------------------

    elements.append(Paragraph(f"<b>{company.get('name', '')}</b>", styles["Normal"]))
    elements.append(Paragraph(company.get("address", ""), styles["Normal"]))
    elements.append(Spacer(1, 12))

    # --------------------------------------------------
    # META
    # --------------------------------------------------

    elements.append(Paragraph(f"Kunde: {meta.get('customer_name')}", styles["Normal"]))
    elements.append(Paragraph(f"Datum: {meta.get('date')}", styles["Normal"]))
    elements.append(Spacer(1, 12))

    # --------------------------------------------------
    # TITEL
    # --------------------------------------------------

    elements.append(Paragraph(f"<b>{meta.get('title')}</b>", styles["Title"]))
    elements.append(Spacer(1, 12))

    # --------------------------------------------------
    # EINLEITUNG
    # --------------------------------------------------

    if meta.get("intro"):
        elements.append(Paragraph(f"<i>{meta.get('intro')}</i>", styles["Normal"]))
        elements.append(Spacer(1, 12))

    # --------------------------------------------------
    # POSITIONEN
    # --------------------------------------------------

    for pos in offer.get("positions", []):

        pos_title = pos.get("title", "")
        pos_total = format_price(pos.get("total", 0))

        # Titel
        elements.append(Paragraph(f"<b>{pos_title}</b>", styles["Heading3"]))
        elements.append(Spacer(1, 4))

        # Positionspreis
        elements.append(Paragraph(f"Gesamt: {pos_total}", styles["Normal"]))
        elements.append(Spacer(1, 8))

        # Tasks
        for t in pos.get("tasks", []):

            task_name = t.get("task", "")
            hours = t.get("hours") or 0
            rate_val = t.get("rate") or 0
            cost_val = t.get("cost") or 0

            # SAFE CAST
            try:
                hours = float(hours)
            except:
                hours = 0

            try:
                rate_val = float(rate_val)
            except:
                rate_val = 0

            cost = format_price(cost_val)

            # LOGIK (kein 0h × 0€ Müll mehr)
            if hours > 0 and rate_val > 0:
                rate = format_price(rate_val)
                line = f"- {task_name} ({int(hours)}h × {rate} = {cost})"
            else:
                line = f"- {task_name}: {cost}"

            elements.append(Paragraph(line, styles["Normal"]))
            elements.append(Spacer(1, 4))

        elements.append(Spacer(1, 12))

    # --------------------------------------------------
    # GESAMT
    # --------------------------------------------------

    total = format_price(offer.get("total", 0))

    elements.append(Spacer(1, 10))
    elements.append(
        Paragraph(
            f"<font size=14><b>Gesamtpreis: {total}</b></font>",
            styles["Heading2"]
        )
    )

    elements.append(Spacer(1, 20))

    # --------------------------------------------------
    # ABSCHLUSS
    # --------------------------------------------------

    if meta.get("outro"):
        elements.append(Paragraph(meta.get("outro"), styles["Normal"]))

    # --------------------------------------------------
    # BUILD
    # --------------------------------------------------

    doc.build(elements)

    return filename