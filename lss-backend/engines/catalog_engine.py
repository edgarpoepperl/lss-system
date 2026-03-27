# =========================================================
# CATALOG ENGINE (FINAL – CORE SYSTEM)
# =========================================================

from sqlalchemy import text


# =========================================================
# LOAD ITEMS FROM DB
# =========================================================

def load_catalog_items(context, lead, db):

    lead.current_engine = "catalog_engine"
    lead.status = "catalog"
    db.commit()

    print("\n📦 CATALOG ENGINE START")

    if not items:
        print("⚠️ Keine Items übergeben")
        return []

    result = []

    for key in items:

        row = db.execute(text("""
            SELECT 
                i.id,
                i.key,
                i.name,
                i.description,
                i.benefit,
                COALESCE(p.price_net, 0) as price_net
            FROM catalog_items i
            LEFT JOIN catalog_prices p 
                ON i.id = p.catalog_item_id
                AND p.is_active = true
            WHERE i.key = :key
            LIMIT 1
        """), {"key": key}).fetchone()

        if not row:
            print(f"⚠️ ITEM NICHT GEFUNDEN: {key}")
            continue

        result.append({
            "key": row.key,
            "name": row.name,
            "description": row.description or "",
            "benefit": row.benefit or "",
            "price": float(row.price_net or 0)
        })

    print(f"✅ {len(result)} Catalog Items geladen")
    return result