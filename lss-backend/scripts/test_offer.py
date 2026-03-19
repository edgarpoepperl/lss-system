from engines.intent_engine import detect_intent
from engines.project_engine import build_project
from services.offer_service import generate_offer
from services.pdf_service import generate_offer_pdf

company = {
    "name": "Edgar Pöpperl",
    "address": "Musterstraße 1, 12345 Musterstadt",
    "logo": None  # später Pfad zur Datei
}

meta = {
    "title": "Angebot Website & SEO",
    "intro": "Vielen Dank für Ihre Anfrage. Nachfolgend finden Sie unser Angebot.",
    "outro": "Wir freuen uns auf die Zusammenarbeit.",
    "customer_name": "Max Mustermann",
    "date": "18.03.2026"
}

pdf = generate_offer_pdf(offer, company, meta)

print("PDF erstellt:", pdf)