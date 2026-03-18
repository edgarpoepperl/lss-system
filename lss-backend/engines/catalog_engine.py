from sqlalchemy import text
from database.connection import engine


def load_services(service_ids):

    if not service_ids:
        return []

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT 
                    i.id,
                    i.name,
                    i.description,
                    p.price_net
                FROM catalog_items i
                LEFT JOIN catalog_prices p
                    ON p.catalog_item_id = i.id
                WHERE i.id = ANY(:ids)
            """),
            {"ids": service_ids}
        )

        items = []

        for row in result:

            items.append({
                "id": row.id,
                "name": row.name,
                "description": row.description,
                "price": float(row.price_net or 0)
            })

        return items


def load_bundle(bundle_id):

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT 
                    i.id,
                    i.name,
                    i.description,
                    p.price_net
                FROM catalog_bundle_items b
                JOIN catalog_items i
                    ON i.id = b.catalog_item_id
                LEFT JOIN catalog_prices p
                    ON p.catalog_item_id = i.id
                WHERE b.bundle_id = :bundle_id
                ORDER BY b.position
            """),
            {"bundle_id": bundle_id}
        )

        items = []

        for row in result:

            items.append({
                "id": row.id,
                "name": row.name,
                "description": row.description,
                "price": float(row.price_net or 0)
            })

        return items


def load_feature_items(feature):

    feature_map = {

        "seo": [3],
        "shop": [9],
        "booking": [10]

    }

    item_ids = feature_map.get(feature, [])

    if not item_ids:
        return []

    return load_services(item_ids)