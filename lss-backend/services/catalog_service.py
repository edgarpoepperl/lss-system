from sqlalchemy import text


def load_catalog_item(name, db):

    if not name:
        return None

    query = text("""
        SELECT
            i.id,
            i.name,
            COALESCE(i.description, '') AS description,
            COALESCE(p.price_net, 0) AS price_net
        FROM catalog_items i
        LEFT JOIN catalog_prices p
            ON p.catalog_item_id = i.id
           AND p.is_active = 1
        WHERE LOWER(i.name) LIKE LOWER(:name)
        ORDER BY i.id
        LIMIT 1
    """)

    row = db.execute(query, {"name": f"%{name}%"}).fetchone()

    if not row:
        return None

    return {
        "id": row.id,
        "name": row.name,
        "description": row.description,
        "price": float(row.price_net or 0)
    }


# --------------------------------------------------
# OPTIONAL: Mehrere Items laden (für später wichtig)
# --------------------------------------------------

def load_catalog_items(db):

    query = text("""
        SELECT
            i.id,
            i.name,
            COALESCE(i.description, '') AS description,
            COALESCE(p.price_net, 0) AS price_net
        FROM catalog_items i
        LEFT JOIN catalog_prices p
            ON p.catalog_item_id = i.id
           AND p.is_active = 1
        ORDER BY i.id
    """)

    rows = db.execute(query).fetchall()

    items = []

    for row in rows:
        items.append({
            "id": row.id,
            "name": row.name,
            "description": row.description,
            "price": float(row.price_net or 0)
        })

    return items