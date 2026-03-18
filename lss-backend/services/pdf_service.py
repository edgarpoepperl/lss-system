import os

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4


def create_pdf(offer_text, filename):

    styles = getSampleStyleSheet()
    story = []

    # absoluter Pfad zum Logo
    base_dir = os.path.dirname(os.path.dirname(__file__))
    logo_path = os.path.join(base_dir, "static", "logo", "eposs360.png")

    # Logo hinzufügen (falls vorhanden)
    if os.path.exists(logo_path):
        logo = Image(logo_path, width=120, height=120)
        story.append(logo)
        story.append(Spacer(1, 20))

    # Angebotstext einfügen
    for line in offer_text.split("\n"):
        story.append(Paragraph(line, styles["Normal"]))
        story.append(Spacer(1, 5))

    # PDF erstellen
    doc = SimpleDocTemplate(filename, pagesize=A4)
    doc.build(story)