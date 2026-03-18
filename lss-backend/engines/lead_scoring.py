def calculate_score(message):

    message = message.lower()

    score = 0

    if "website" in message:
        score += 25

    if "shop" in message or "onlineshop" in message:
        score += 35

    if "landingpage" in message:
        score += 20

    if "seo" in message:
        score += 20

    if "google" in message or "ads" in message:
        score += 10

    if "marketing" in message:
        score += 10

    if "branding" in message:
        score += 15

    if "logo" in message:
        score += 10

    if "flyer" in message:
        score += 5

    if "dringend" in message or "schnell" in message:
        score += 10


    # SKALIERUNG AUF 100
    score = int((score / 55) * 100)

    if score > 100:
        score = 100

    return score