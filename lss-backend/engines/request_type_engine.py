def detect_request_type(message: str) -> str:

    if not message:
        return "general"

    msg = message.lower()

    # --------------------------------------------------
    # EVENT
    # --------------------------------------------------
    if any(word in msg for word in [
        "hochzeit", "event", "feier", "geburtstag", "veranstaltung"
    ]):
        return "event"

    # --------------------------------------------------
    # PREISANFRAGE
    # --------------------------------------------------
    if any(word in msg for word in [
        "preis", "kosten", "angebot", "was kostet"
    ]):
        return "price"

    # --------------------------------------------------
    # NOTFALL / SCHNELL
    # --------------------------------------------------
    if any(word in msg for word in [
        "dringend", "sofort", "notfall", "schnell"
    ]):
        return "urgent"

    # --------------------------------------------------
    # OPTIMIERUNG / BESTAND
    # --------------------------------------------------
    if any(word in msg for word in [
        "bestehende", "optimieren", "verbessern", "seo"
    ]):
        return "optimization"

    # --------------------------------------------------
    # STANDARD PROJEKT
    # --------------------------------------------------
    return "project"