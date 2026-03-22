import csv


def load_catalog(path: str) -> dict:
    """
    Lädt den Leistungskatalog aus CSV.

    Unterstützt:
    - fixed
    - per_unit
    - multiplier

    Gibt zurück:
    {
        "design_per_page": {
            "category": "web",
            "price": 120.0,
            "calc_type": "per_unit",
            "depends_on": "pages"
        }
    }
    """

    catalog = {}

    try:
        with open(path, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)

            for row in reader:

                name = (row.get("name") or "").strip()

                if not name:
                    print("⚠️ LEERE ZEILE IM KATALOG")
                    continue

                # --------------------------------------------------
                # SAFE PARSING
                # --------------------------------------------------

                try:
                    price = float(row.get("price") or 0)
                except:
                    print(f"⚠️ PREIS FEHLER BEI {name}")
                    price = 0

                calc_type = (row.get("calc_type") or "fixed").strip()

                depends_on = row.get("depends_on")
                if depends_on:
                    depends_on = depends_on.strip()
                else:
                    depends_on = None

                category = (row.get("category") or "general").strip()

                # --------------------------------------------------
                # BUILD ITEM
                # --------------------------------------------------

                catalog[name] = {
                    "category": category,
                    "price": price,
                    "calc_type": calc_type,
                    "depends_on": depends_on
                }

        # --------------------------------------------------
        # DEBUG OUTPUT
        # --------------------------------------------------

        print("\n==============================")
        print("📦 KATALOG GELADEN")
        print("==============================")

        for k, v in catalog.items():
            print(f"{k}: {v}")

        print(f"\n✅ {len(catalog)} Items geladen\n")

    except FileNotFoundError:
        print(f"❌ KATALOG NICHT GEFUNDEN: {path}")

    except Exception as e:
        print(f"❌ KATALOG FEHLER: {str(e)}")

    return catalog