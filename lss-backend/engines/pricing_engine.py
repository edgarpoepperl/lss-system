def calculate_price(context, catalog, rules):

    project = context.get("project")
    rule = rules.get(project, {})

    items = []

    # Basis
    items += rule.get("include", [])
    items += rule.get("always", [])

    # Optionen
    for opt in context.get("options", []):
        items += rule.get("optional", {}).get(opt, [])

    # Features
    for feat in context.get("features", []):
        items += rule.get("features", {}).get(feat, [])

    total = 0
    breakdown = []

    for item_name in items:
        item = catalog[item_name]
        price = 0

        if item["calc_type"] == "fixed":
            price = item["price"]

        elif item["calc_type"] == "per_unit":
            key = item["depends_on"]
            value = context.get(key, 0)
            price = value * item["price"]

        elif item["calc_type"] == "monthly":
            price = item["price"]

        breakdown.append({
            "name": item_name,
            "price": price
        })

        total += price

    # Multiplikatoren
    for item in catalog.values():
        if item["calc_type"] == "multiplier":
            key = item["depends_on"]
            factor = context.get(key, 1)
            total *= factor

    return round(total, 2), breakdown

print("CONTEXT:", context)
print("ITEMS:", items)