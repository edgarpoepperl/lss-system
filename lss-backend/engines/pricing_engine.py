# =========================================================
# SMART PRICING ENGINE (FINAL)
# =========================================================

from sqlalchemy import text


def calculate_price(items, context, db):

    print("\n💰 SMART PRICING ENGINE START")

    total = 0
    breakdown = []

    pages = int(context.get("pages", 1))

    # --------------------------------------------------
    # FIX: Items können STRINGS sein
    # --------------------------------------------------

    item_keys = []

    for item in items:
        if isinstance(item, dict):
            item_keys.append(item.get("key"))
        else:
            item_keys.append(item)

    print("🧠 ITEM KEYS:", item_keys)

    # --------------------------------------------------
    # LOAD PRICES FROM DB
    # --------------------------------------------------

    rows = db.execute(text("""
        SELECT 
            ci.key,
            ci.name,
            COALESCE(cp.price_net, 0) as price
        FROM catalog_items ci
        LEFT JOIN catalog_prices cp 
            ON cp.catalog_item_id = ci.id
            AND cp.is_active = true
    """)).fetchall()

    catalog = {r.key: r for r in rows}

    # --------------------------------------------------
    # CALCULATION
    # --------------------------------------------------

    for key in item_keys:

        item = catalog.get(key)

        if not item:
            print("⚠️ ITEM NICHT GEFUNDEN:", key)
            continue

        base_price = float(item.price or 0)

        # --------------------------------------------------
        # 🔥 MENGENLOGIK
        # --------------------------------------------------

        quantity = 1

        if key in ["design_per_page", "dev_per_page", "seo_per_page", "content_page"]:
            quantity = pages

        # später erweiterbar:
        # if key == "landingpages":
        #     quantity = context.get("landingpages", 1)

        price = base_price * quantity

        # --------------------------------------------------
        # SUMME
        # --------------------------------------------------

        total += price

        breakdown.append({
            "key": key,
            "name": item.name,
            "unit_price": base_price,
            "quantity": quantity,
            "price": price
        })

        print(f"→ {key}: {base_price} × {quantity} = {price}")

    print("💰 TOTAL:", total)

    return total, breakdown