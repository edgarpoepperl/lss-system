import csv
from sqlalchemy import create_engine, text

DATABASE_URL = "postgresql://localhost/postgres"

engine = create_engine(DATABASE_URL)

with engine.connect() as conn:

    with open("data/catalog_v1.csv", newline="", encoding="utf-8") as f:

        reader = csv.DictReader(f)

        for row in reader:

            conn.execute(text("""
                INSERT INTO catalog_items
                (category, name, description, keywords, base_price, unit, domain)
                VALUES
                (:category, :name, :description, :keywords, :base_price, :unit, :domain)
            """), {

                "category": row["category"],
                "name": row["name"],
                "description": row["description"],
                "keywords": row["keywords"],
                "base_price": row["base_price"],
                "unit": row["unit"],
                "domain": row["domain"]
            })

    conn.commit()

print("Katalog erfolgreich importiert.")