def calculate_score(message: str = "", analysis: dict = None):
    score = 0

    message = (message or "").lower()

    # ----------------------------------
    # 1. INTENT (Was will er?)
    # ----------------------------------

    if "website" in message:
        score += 25

    if "seo" in message:
        score += 25

    if "shop" in message or "onlineshop" in message:
        score += 35

    # ----------------------------------
    # 2. KAUFABSICHT (Gold!)
    # ----------------------------------

    if any(word in message for word in [
        "brauche", "suche", "möchte", "will", "benötige"
    ]):
        score += 20

    # ----------------------------------
    # 3. DRINGLICHKEIT
    # ----------------------------------

    if any(word in message for word in [
        "sofort", "dringend", "schnell", "zeitnah"
    ]):
        score += 15

    # ----------------------------------
    # 4. BUDGET-HINWEISE
    # ----------------------------------

    if any(word in message for word in [
        "budget", "preis", "kosten", "angebot"
    ]):
        score += 10

    # ----------------------------------
    # 5. ANALYSE (KI)
    # ----------------------------------

    if analysis:
        needs = analysis.get("needs", [])
        score += len(needs) * 8

        confidence = analysis.get("confidence", 0)
        score += int(confidence * 25)

    # ----------------------------------
    # 6. KOMPLEXITÄT (mehr Seiten = mehr Wert)
    # ----------------------------------

    try:
        pages = int(analysis.get("pages", 0)) if analysis else 0
        if pages > 10:
            score += 10
        if pages > 20:
            score += 10
    except:
        pass

    # ----------------------------------
    # LIMIT
    # ----------------------------------

    return min(score, 100)