from engines.offer_engine import build_offer

# --------------------------------------------------
# FAKE LEAD
# --------------------------------------------------

class Lead:
    name = "Max Mustermann"
    message = "Ich brauche eine neue Website für meinen Betrieb"

lead = Lead()

# --------------------------------------------------
# CONTEXT (mit deinem neuen Firmenprofil!)
# --------------------------------------------------

context = {
    "request_type": "project",
    "industry": "handwerk",
    "message": lead.message,
    "company": {
        "name": "Muster Dachbau GmbH",
        "tone": "bodenständig",
        "style": "kurz",
        "formality": "sie",
        "closing_style": "locker"
    }
}

# --------------------------------------------------
# FAKE BREAKDOWN
# --------------------------------------------------

breakdown = [
    {"key": "analysis", "price": 300, "quantity": 1},
    {"key": "concept", "price": 500, "quantity": 1},
    {"key": "dev_per_page", "price": 1200, "quantity": 5}
]

total = 2000

# --------------------------------------------------
# FAKE PACKAGES
# --------------------------------------------------

packages = [
    {"name": "Basic", "price": 1500, "description": "Einstieg"},
    {"name": "Pro", "price": 2000, "description": "Empfohlen", "recommended": True},
    {"name": "Premium", "price": 2700, "description": "Alles drin"}
]

# --------------------------------------------------
# TEST
# --------------------------------------------------

offer = build_offer(lead, context, breakdown, total, packages)

print("\n========================")
print("🔥 INTRO:")
print(offer["intro"])

print("\n🎯 GOALS:")
print(offer["goals"])

print("\n💬 CLOSING:")
print(offer["closing"])
print("========================\n")

print("\n📦 POSITIONEN:")

for p in offer["positions"]:
    print(f"- {p['title']}")
    print(f"  {p['description']}")
    print(f"  {p['detail']} → {p['price']} €\n")
    
print("\n❓ EINWÄNDE:")

for o in offer["objections"]:
    print(f"- {o['title']}")
    print(f"  {o['text']}\n")

print("\n🚀 CLOSING:")
print(offer["closing"])

print("\n🧾 FULL OFFER:\n")
print(offer["full_text"])