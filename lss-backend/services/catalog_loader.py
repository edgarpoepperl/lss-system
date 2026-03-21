import csv

def load_catalog(path):
    catalog = {}

    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)

        for row in reader:

            # 👉 leere oder ungültige Zeilen überspringen
            if not row.get("name") or not row.get("price"):
                continue

            try:
                price = float(row["price"])
            except (ValueError, TypeError):
                continue

            catalog[row["name"]] = {
                "category": row.get("category"),
                "type": row.get("type"),
                "calc_type": row.get("calc_type"),
                "price": price,
                "depends_on": row.get("depends_on")
            }

    return catalog