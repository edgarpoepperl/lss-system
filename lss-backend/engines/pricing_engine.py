def calculate_price(context: dict, items: list, catalog: dict):
    """
    Berechnet Preise basierend auf:
    - context (z. B. pages, languages, complexity)
    - items (Decision Engine Output)
    - catalog (Preisdaten)

    Unterstützt:
    - fixed
    - per_unit
    - multiplier
    """

    print("\n💰 PRICING ENGINE START")
    print("Context:", context)
    print("Items:", items)

    total = 0.0
    breakdown = []

    # --------------------------------------------------
    # 1. ITEMS BERECHNEN
    # --------------------------------------------------

    for item_name in items:

        item = catalog.get(item_name)

        if not item:
            print(f"⚠️ ITEM NICHT IM KATALOG: {item_name}")
            continue

        calc_type = item.get("calc_type", "fixed")
        base_price = float(item.get("price", 0))
        depends_on = item.get("depends_on")

        value = 1
        price = 0.0

        # --------------------------------------------------
        # FIXED
        # --------------------------------------------------
        if calc_type == "fixed":
            price = base_price

        # --------------------------------------------------
        # PER UNIT (z. B. pages)
        # --------------------------------------------------
        elif calc_type == "per_unit":

            value = context.get(depends_on, 1)

            try:
                value = float(value)
            except:
                value = 1

            # 👉 Schutz gegen 0
            value = max(1, value)

            price = base_price * value

        # --------------------------------------------------
        # MULTIPLIER (nur merken, später anwenden)
        # --------------------------------------------------
        elif calc_type == "multiplier":
            continue  # später behandeln

        else:
            print(f"⚠️ UNBEKANNTER CALC_TYPE: {calc_type}")
            price = base_price

        breakdown.append({
            "name": item_name,
            "price": round(price, 2),
            "calc_type": calc_type,
            "unit": depends_on,
            "quantity": value
        })

        total += price

    # --------------------------------------------------
    # 2. MULTIPLIER ANWENDEN
    # --------------------------------------------------

    for item_name, item in catalog.items():

        if item.get("calc_type") == "multiplier":

            key = item.get("depends_on")
            factor = context.get(key, 1)

            try:
                factor = float(factor)
            except:
                factor = 1

            print(f"🔁 MULTIPLIER: {key} → {factor}")

            total *= factor

    # --------------------------------------------------
    # 3. MINDESTPREIS (optional)
    # --------------------------------------------------

    if total < 300:
        print("⚠️ MINDESTPREIS ANGEWENDET")
        total = 300

    # --------------------------------------------------
    # 4. FINAL
    # --------------------------------------------------

    total = round(total, 2)

    print("💰 FINAL TOTAL:", total)
    print("📋 BREAKDOWN:", breakdown)

    return total, breakdown