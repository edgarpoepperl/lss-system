# =========================================================
# PACKAGE ENGINE (FIXED & SAFE)
# =========================================================

def build_packages(breakdown, total, context):

    print("\n📦 PACKAGE ENGINE START")
    print("TOTAL:", total)

    packages = [
        {
            "name": "Basic",
            "price": round(total * 0.75, 2),
            "description": "Für einen schnellen Einstieg mit solider Basis.",
            "recommended": False
        },
        {
            "name": "Pro",
            "price": round(total, 2),
            "description": "Die beste Balance aus Preis und Leistung.",
            "recommended": True
        },
        {
            "name": "Premium",
            "price": round(total * 1.35, 2),
            "description": "Maximale Performance und Priorisierung.",
            "recommended": False
        }
    ]

    print("📦 FINAL PACKAGES:", packages)

    return packages