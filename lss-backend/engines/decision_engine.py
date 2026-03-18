from sqlalchemy import text


def decide_items(analysis, db):

    project = analysis.get("project")
    needs = analysis.get("needs", [])
    subtype = analysis.get("subtype")

    item_ids = []

    # ----------------------------------------
    # WEBSITE PROJEKT
    # ----------------------------------------

    if project == "Website Projekt":

        # Basis oder Business
        if "seo" in needs:
            item_ids.append(2)  # Website Business
        else:
            item_ids.append(1)  # Website Basis

        # SEO
        if "seo" in needs:
            item_ids.append(3)

        # Landingpage
        if subtype == "landingpage":
            item_ids.append(4)

        # Content
        if "content" in needs:
            item_ids.append(8)

    # ----------------------------------------
    # DUPLIKATE ENTFERNEN
    # ----------------------------------------

    item_ids = list(dict.fromkeys(item_ids))

    return item_ids