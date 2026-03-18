def score_lead_intent(message: str) -> dict:

    msg = (message or "").lower()

    score = 0

    urgency_signals = [
        "schnell",
        "dringend",
        "sofort",
        "zeitnah"
    ]

    buying_signals = [
        "angebot",
        "kosten",
        "preis",
        "angebot erstellen"
    ]

    project_signals = [
        "wir brauchen",
        "wir möchten",
        "wir planen",
        "projekt"
    ]

    budget_signals = [
        "budget",
        "kostenrahmen"
    ]

    if any(s in msg for s in project_signals):
        score += 30

    if any(s in msg for s in buying_signals):
        score += 30

    if any(s in msg for s in urgency_signals):
        score += 20

    if any(s in msg for s in budget_signals):
        score += 20


    # Lead Kategorie

    if score >= 70:
        category = "A"

    elif score >= 40:
        category = "B"

    else:
        category = "C"


    return {
        "intent_score": score,
        "lead_category": category
    }
    