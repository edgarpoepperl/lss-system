from engines.semantic_engine import detect_semantic_project
from engines.intent_scoring_engine import score_lead_intent
from core.trace_logger import trace_step

def analyze_lead_v2(message: str, db=None, lead_id=None) -> dict:
    
    msg = (message or "").lower().strip()

    project = "Unbekannt"
    subtype = None
    needs = []

    existing_assets = {
        "website": False,
        "content": False
    }

    score = 0
    confidence = 0.0


    # --------------------------------------------------
    # KEYWORD SIGNALS
    # --------------------------------------------------

    website_signals = [
        "website",
        "webseite",
        "homepage",
        "landingpage",
        "landing page",
        "kampagne",
        "verkaufsseite",
        "conversion",
        "funnel"
    ]

    seo_signals = [
        "seo",
        "google",
        "ranking",
        "sichtbarkeit"
    ]

    content_signals = [
        "texte",
        "bilder",
        "content",
        "inhalte"
    ]

    existing_website_signals = [
        "bestehende website",
        "unsere website",
        "meine website",
        "website überarbeiten",
        "relaunch"
    ]


    # --------------------------------------------------
    # KEYWORD ANALYSE
    # --------------------------------------------------

    if any(signal in msg for signal in website_signals):

        project = "Website Projekt"
        confidence = 0.7
        score += 50


    if "landingpage" in msg or "landing page" in msg:

        subtype = "landingpage"
        confidence = max(confidence, 0.8)
        score += 20


    if any(signal in msg for signal in seo_signals):

        if "seo" not in needs:
            needs.append("seo")

        score += 10


    if any(signal in msg for signal in content_signals):

        if "content" not in needs:
            needs.append("content")

        score += 10


    if any(signal in msg for signal in existing_website_signals):

        existing_assets["website"] = True


    # --------------------------------------------------
    # SEMANTIC ANALYSE
    # --------------------------------------------------

    semantic = detect_semantic_project(message)

    if semantic["confidence"] > 0.65:

        if semantic["project"] == "website":
            project = "Website Projekt"

        if semantic["project"] == "landingpage":
            project = "Website Projekt"
            subtype = "landingpage"

        if semantic["project"] == "seo":
            if "seo" not in needs:
                needs.append("seo")

        confidence = max(confidence, semantic["confidence"])
        score += 20

    intent = score_lead_intent(message)

    # --------------------------------------------------
    # RESULT
    # --------------------------------------------------

    result = {
        "project": project,
        "subtype": subtype,
        "needs": needs,
        "existing_assets": existing_assets,
        "confidence": confidence,
        "score": score,
        "intent_score": intent["intent_score"],
        "lead_category": intent["lead_category"]
    }

    print("TRACE TEST", lead_id)

    if db is not None and lead_id is not None:
        trace_step(db, lead_id, "analysis", result)

    from engines.decision_engine import decide_items

    items = decide_items(result, db)
    result["items"] = items

    return result