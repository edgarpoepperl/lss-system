import re

def generate_keywords(name: str, description: str):

    text = f"{name} {description}".lower()

    words = re.findall(r"[a-zA-ZäöüÄÖÜß]+", text)

    base = set(words)

    synonyms = {
        "website": ["homepage","webseite","internetseite"],
        "logo": ["firmenlogo","markenlogo","brandlogo"],
        "seo": ["google ranking","suchmaschinenoptimierung"],
        "design": ["gestaltung","grafikdesign"],
        "flyer": ["prospekt","werbeflyer"],
    }

    keywords = set(base)

    for word in base:
        if word in synonyms:
            keywords.update(synonyms[word])

    return list(keywords)[:15]