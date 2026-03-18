from typing import Dict, List


# ------------------------------------------------
# PROJECT DETECTION
# ------------------------------------------------

def detect_project(message: str) -> str:

    msg = message.lower()

    if "website" in msg or "homepage" in msg:
        return "Website Projekt"

    if "seo" in msg or "google" in msg:
        return "SEO Projekt"

    if "flyer" in msg or "print" in msg:
        return "Print Projekt"

    if "social" in msg or "instagram" in msg:
        return "Social Media Projekt"

    if "branding" in msg or "marke" in msg or "logo" in msg:
        return "Branding Projekt"

    return "Allgemeines Projekt"


# ------------------------------------------------
# SCOPE DETECTION
# ------------------------------------------------

def detect_scope(message: str) -> str:

    msg = message.lower()

    small_keywords = [
        "klein",
        "einfach",
        "nur eine seite",
        "landingpage"
    ]

    large_keywords = [
        "shop",
        "plattform",
        "portal",
        "mit login",
        "system"
    ]

    for k in large_keywords:
        if k in msg:
            return "complex"

    for k in small_keywords:
        if k in msg:
            return "basic"

    return "business"


# ------------------------------------------------
# MODULE DETECTION
# ------------------------------------------------

def detect_modules(message: str, project: str) -> List[str]:

    msg = message.lower()

    modules = []

    if project == "Website Projekt":

        modules.append("Website Modul")

        if "seo" in msg or "google" in msg:
            modules.append("SEO Modul")

        if "text" in msg or "content" in msg:
            modules.append("Content Modul")

        if "kontakt" in msg or "formular" in msg:
            modules.append("Kontakt Modul")

    if project == "SEO Projekt":

        modules.append("SEO Modul")

    if project == "Print Projekt":

        modules.append("Print Modul")

    if project == "Social Media Projekt":

        modules.append("Social Media Modul")

    if project == "Branding Projekt":

        modules.append("Branding Modul")

    return modules


# ------------------------------------------------
# QUESTION GENERATOR
# ------------------------------------------------

def generate_questions(message: str, project: str) -> List[str]:

    msg = message.lower()

    questions = []

    if project == "Website Projekt":

        if "seite" not in msg:
            questions.append(
                "Wie viele Seiten soll die Website ungefähr enthalten?"
            )

        if "inhalt" not in msg and "text" not in msg:
            questions.append(
                "Gibt es bereits Inhalte oder sollen diese erstellt werden?"
            )

        if "domain" not in msg:
            questions.append(
                "Existiert bereits eine Domain und ein Hosting?"
            )

    if project == "SEO Projekt":

        questions.append(
            "Welche Keywords sind für Ihr Unternehmen besonders wichtig?"
        )

    if project == "Print Projekt":

        questions.append(
            "Welche Auflage soll gedruckt werden?"
        )

    return questions


# ------------------------------------------------
# RISK DETECTION
# ------------------------------------------------

def detect_risks(message: str, project: str) -> List[str]:

    msg = message.lower()

    risks = []

    if "dringend" in msg or "sofort" in msg:
        risks.append(
            "Sehr kurze Projektzeit könnte zu erhöhtem Aufwand führen."
        )

    if "bis nächste woche" in msg:
        risks.append(
            "Termin sehr knapp – Projektplanung prüfen."
        )

    if project == "Website Projekt" and "shop" in msg:

        risks.append(
            "E-Commerce Projekte benötigen meist erweiterten Funktionsumfang."
        )

    return risks


# ------------------------------------------------
# MAIN ANALYSIS FUNCTION
# ------------------------------------------------

def analyze_lead(message: str) -> Dict:

    project = detect_project(message)

    scope = detect_scope(message)

    modules = detect_modules(message, project)

    questions = generate_questions(message, project)

    risks = detect_risks(message, project)

    return {
        "project": project,
        "scope": scope,
        "modules": modules,
        "questions": questions,
        "risks": risks
    }