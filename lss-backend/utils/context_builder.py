def build_context(answers: dict, analysis: dict):

    context = {}

    # --------------------------------------------------
    # BASIS
    # --------------------------------------------------

    context["project"] = analysis.get("project") or "website"

    # --------------------------------------------------
    # PARAMETER
    # --------------------------------------------------

    context["pages"] = int(
        answers.get("pages") or
        answers.get("seiten") or
        5
    )

    context["languages"] = int(
        answers.get("languages") or 1
    )

    context["complexity"] = float(
        answers.get("complexity") or 1
    )
    
    # --------------------------------------------------
    # BRANCHE
    # --------------------------------------------------

    context["industry"] = (
        analysis.get("industry") or
        answers.get("industry") or
        "default"
    )

    # --------------------------------------------------
    # FEATURES
    # --------------------------------------------------

    features = []

    if answers.get("seo") is True:
        features.append("seo")

    if answers.get("content") is True:
        features.append("content")

    context["features"] = features

    # --------------------------------------------------
    # OPTIONS
    # --------------------------------------------------

    options = []

    if answers.get("cms") is True:
        options.append("cms")

    if answers.get("performance") is True:
        options.append("performance")

    context["options"] = options

    return context