from sentence_transformers import SentenceTransformer, util


# --------------------------------------------------
# MODEL
# --------------------------------------------------

model = SentenceTransformer("all-MiniLM-L6-v2")


# --------------------------------------------------
# SEMANTIC PATTERNS
# --------------------------------------------------

PROJECT_PATTERNS = {

    "website": [
        "Wir brauchen eine neue Website",
        "Unsere Website ist veraltet",
        "Wir möchten einen neuen Internetauftritt",
        "Unsere Firma braucht eine Homepage",
        "Wir möchten unsere Webseite neu erstellen"
    ],

    "landingpage": [
        "Wir brauchen eine Kampagnenseite",
        "Wir möchten eine Seite zur Kundengewinnung",
        "Wir brauchen eine Verkaufsseite",
        "Eine Landingpage für unsere Kampagne",
        "Eine Seite um Kunden zu gewinnen"
    ],

    "seo": [
        "Wir wollen bei Google besser gefunden werden",
        "Unsere Seite soll bei Google ranken",
        "Wir brauchen mehr Sichtbarkeit",
        "Wir möchten in Google weiter oben erscheinen",
        "Unsere Website soll mehr Besucher bekommen"
    ]

}


# --------------------------------------------------
# EMBEDDINGS PRECOMPUTE
# --------------------------------------------------

pattern_embeddings = {}

for key, examples in PROJECT_PATTERNS.items():
    pattern_embeddings[key] = model.encode(examples)


# --------------------------------------------------
# SEMANTIC DETECTION
# --------------------------------------------------

def detect_semantic_project(message: str):

    if not message:
        return {
            "project": None,
            "confidence": 0.0
        }

    msg_embedding = model.encode(message)

    best_match = None
    best_score = 0

    for project_key, embeddings in pattern_embeddings.items():

        score = util.cos_sim(msg_embedding, embeddings).max()

        if score > best_score:
            best_score = float(score)
            best_match = project_key


    return {

        "project": best_match,
        "confidence": best_score

    }