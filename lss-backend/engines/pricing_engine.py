# =========================================================
# PRICING ENGINE (DB VERSION)
# =========================================================

from database.models import CatalogItem
from sqlalchemy import text

# =========================================================
# MAIN
# =========================================================

def calculate_price(items, context, db):

    print("\n💰 PRICING ENGINE START")

    total = 0
    breakdown = []

    pages = context.get("pages", 1)

    for item in items:

        row = db.execute(text("""
            SELECT name, base_price, unit
            FROM catalog_items
            WHERE key = :key
        """), {"key": item}).fetchone()

        if not row:
            print(f"⚠️ ITEM NICHT GEFUNDEN: {item}")
            continue

        price = row.base_price

        # 👉 Seitenlogik
        if row.unit == "seite":
            price *= pages

        total += price

        breakdown.append({
            "key": item,
            "name": row.name,
            "price": price
        })

        print(f"→ {item}: {price} €")

    print("💰 TOTAL:", total)

    return total, breakdown