def calculate_total(items):

    total = 0

    for item in items:
        total += float(item.get("price", 0))

    return round(total, 2)


def clone_items(items):
    return [dict(i) for i in items]


def build_offer_tiers(items, db=None):

    if not items:
        return []

    basic_items = items.copy()
    basic_total = sum(float(i.get("price", 0)) for i in basic_items)

    pro_items = items.copy()
    premium_items = items.copy()

    for item in items:
        name = item.get("name","").lower()

        if "website" in name:
            pro_items.append({"name":"Conversion Optimierung","price":600})
            premium_items.append({"name":"Conversion Optimierung","price":600})
            premium_items.append({"name":"SEO Struktur","price":900})

        if "seo" in name:
            pro_items.append({"name":"Keyword Strategie","price":500})
            premium_items.append({"name":"Keyword Strategie","price":500})
            premium_items.append({"name":"Content Strategie","price":800})

    pro_total = sum(float(i.get("price",0)) for i in pro_items)
    premium_total = sum(float(i.get("price",0)) for i in premium_items)

    return [
        {"tier":"Basic","items":basic_items,"total":round(basic_total,2)},
        {"tier":"Professional","items":pro_items,"total":round(pro_total,2)},
        {"tier":"Premium","items":premium_items,"total":round(premium_total,2)}
    ]