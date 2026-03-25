# =========================================================
# PRICING ENGINE (DB VERSION)
# =========================================================

from database.models import CatalogItem


# =========================================================
# MAIN
# =========================================================

def calculate_price(context: dict, item_keys: list, db):

    print("\n💰 PRICING ENGINE START")

    breakdown = []
    total = 0

    for key in item_keys:

        # --------------------------------------------------
        # ITEM AUS DB HOLEN
        # --------------------------------------------------

        item = db.query(CatalogItem).filter(CatalogItem.key == key).first()

        if not item:
            print(f"⚠️ ITEM NICHT GEFUNDEN: {key}")
            continue

        base_price = item.base_price or 0
        unit = item.unit or "projekt"

        # --------------------------------------------------
        # MENGE BESTIMMEN
        # --------------------------------------------------

        if unit == "seite":
            qty = context.get("pages", 1)
        else:
            qty = 1

        price = base_price * qty
        total += price

        breakdown.append({
            "key": key,
            "name": item.name,
            "description": item.description,
            "unit": unit,
            "quantity": qty,
            "price": price
        })

        print(f"→ {item.name}: {price} €")

    print("💰 TOTAL:", total)

    return total, breakdown