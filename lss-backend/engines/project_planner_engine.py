def generate_project_structure(project: str, subtype: str = None):

    phases = []
    tasks = {}


    if project == "Website Projekt":

        phases = [
            "Analyse",
            "Konzeption",
            "Design",
            "Entwicklung",
            "Testing",
            "Launch"
        ]

        tasks = {

            "Analyse": [
                "Zielgruppe definieren",
                "Projektziel festlegen"
            ],

            "Konzeption": [
                "Seitenstruktur entwickeln",
                "Conversion Konzept erstellen"
            ],

            "Design": [
                "Layout entwickeln",
                "Mobile Design erstellen"
            ],

            "Entwicklung": [
                "Frontend Entwicklung",
                "CMS Integration"
            ],

            "Testing": [
                "Browser Tests",
                "Mobile Tests"
            ],

            "Launch": [
                "Deployment",
                "Tracking Setup"
            ]

        }


    if subtype == "landingpage":

        tasks["Konzeption"].append("Kampagnenstruktur entwickeln")
        tasks["Design"].append("Conversion Layout erstellen")


    return {

        "phases": phases,
        "tasks": tasks

    }