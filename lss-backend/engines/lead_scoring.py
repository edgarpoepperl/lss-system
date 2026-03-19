def calculate_score(message: str = "", analysis: dict = None):
    score = 0

    message = (message or "").lower()

    # ----------------------------------
    # INTENT (Keywords)
    # ----------------------------------

    if "website" in message:
        score += 30

    if "seo" in message:
        score += 30

    if "shop" in message or "onlineshop" in message:
        score += 40

    # ----------------------------------
    # ANALYSE
    # ----------------------------------

    if analysis:
        needs = analysis.get("needs", [])
        score += len(needs) * 10

        confidence = analysis.get("confidence", 0)
        score += int(confidence * 30)

    # ----------------------------------
    # LIMIT
    # ----------------------------------

    return min(score, 100)