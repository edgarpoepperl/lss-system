from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4


def create_project_pdf(data: dict, filepath: str):

    styles = getSampleStyleSheet()

    elements = []

    elements.append(Paragraph("Projektplan", styles["Title"]))
    elements.append(Spacer(1, 20))

    elements.append(Paragraph(f"Projekt: {data['project']}", styles["Heading2"]))
    elements.append(Spacer(1, 20))

    elements.append(Paragraph("Leistungen", styles["Heading3"]))

    for item in data["items"]:
        elements.append(
            Paragraph(f"{item['name']} – {item['price']} €", styles["Normal"])
        )

    elements.append(Spacer(1, 20))

    elements.append(Paragraph("Projektphasen", styles["Heading3"]))

    for phase in data["phases"]:
        elements.append(Paragraph(phase["name"], styles["Normal"]))

    elements.append(Spacer(1, 20))

    elements.append(Paragraph("Timeline", styles["Heading3"]))

    timeline_data = [["Phase", "Start", "Ende"]]

    for t in data["timeline"]:
        timeline_data.append([t["phase"], t["start"], t["end"]])

    table = Table(timeline_data)

    elements.append(table)

    doc = SimpleDocTemplate(filepath, pagesize=A4)

    doc.build(elements)