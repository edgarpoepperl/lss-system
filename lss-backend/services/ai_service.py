from anthropic import Anthropic

# Anthropic Client
client = Anthropic()


def generate_offer(data: dict):

    # Daten sicher auslesen
    name = data.get("name", "")
    email = data.get("email", "")
    phone = data.get("phone", "")
    message = data.get("message", "")

    prompt = f"""
Du bist Vertriebsberater einer Agentur.

Kunde:
Name: {name}
Email: {email}
Telefon: {phone}

Anfrage:
{message}

Erstelle ein professionelles Angebot für folgende Leistungen:

- Webdesign
- SEO
- Printdesign
- Konzeption

Strukturiere das Angebot sauber mit:

1. Einleitung
2. Leistungsbeschreibung
3. Nutzen für den Kunden
4. Empfehlung der nächsten Schritte
"""

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=800,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.content[0].text