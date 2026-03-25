# =========================================================
# PACKAGE ENGINE (FIXED & SMART)
# =========================================================

def build_packages(breakdown: list, total: float, context: dict = None):
    """
    Baut verkaufsoptimierte Pakete:
    - Basic (Einstieg)
    - Pro (Empfohlen)
    - Premium (High-End / Decoy)
    """

    print("\n📦 PACKAGE ENGINE START")
    print("TOTAL:", total)

    # --------------------------------------------------
    # SAFETY
    # --------------------------------------------------

    try:
        total = float(total)
    except:
        total = 0.0

    breakdown = breakdown or []

    # --------------------------------------------------
    # FEATURE LIST
    # --------------------------------------------------

    all_features = [b.get("name", "") for b in breakdown]

    # 👉 Wichtigste Items extrahieren (erste 2–3)
    core_features = all_features[:3]

    # 👉 Erweiterte Features
    extended_features = all_features

    # --------------------------------------------------
    # BASIC (Einstieg)
    # --------------------------------------------------

    basic_price = round(total * 0.75, 2)

    basic = {
        "name": "Basic",
        "price": basic_price,
        "description": "Für einen schnellen Einstieg mit solider Basis.",
        "features": core_features
    }

    # --------------------------------------------------
    # PRO (🔥 Fokus – Default Wahl)
    # --------------------------------------------------

    pro = {
        "name": "Pro",
        "price": round(total, 2),
        "description": "Die beste Balance aus Preis und Leistung.",
        "features": extended_features,
        "recommended": True  # 🔥 wichtig fürs UI
    }

    # --------------------------------------------------
    # PREMIUM (🔥 Decoy / Ankerpreis)
    # --------------------------------------------------

    premium_price = round(total * 1.35, 2)

    premium = {
        "name": "Premium",
        "price": premium_price,
        "description": "Maximale Performance und Priorisierung.",
        "features": [
            *extended_features,
            "Priorisierte Umsetzung",
            "Erweiterte Optimierung",
            "Performance Boost"
        ]
    }

    # --------------------------------------------------
    # EDGE CASE: MINI PROJEKTE
    # --------------------------------------------------

    if total < 800:
        print("⚠️ KLEINES PROJEKT → Packages angepasst")

        basic["price"] = round(total * 0.9, 2)
        premium["price"] = round(total * 1.2, 2)

    # --------------------------------------------------
    # FINAL
    # --------------------------------------------------

    packages = [basic, pro, premium]

    print("📦 FINAL PACKAGES:", packages)

    return packages