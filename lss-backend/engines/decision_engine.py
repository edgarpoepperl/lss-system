# =========================================================
# DECISION ENGINE (DB VERSION)
# =========================================================

from sqlalchemy import text


def decide_items(context: dict, lead=None, db=None):

    print("\n🧠 DECISION ENGINE DB START")

    project = context.get("project", "general")
    features = context.get("features", []) or []
    answers = context.get("answers", {}) or {}

    print("→ Project:", project)
    print("→ Features:", features)

    # --------------------------------------------------
    # RULES LADEN
    # --------------------------------------------------

    rows = db.execute(text("""
        SELECT *
        FROM decision_rules
        WHERE project = :project
        ORDER BY priority ASC
    """), {"project": project}).fetchall()

    items = []

    # --------------------------------------------------
    # REGELN AUSWERTEN
    # --------------------------------------------------

    for r in rows:

        condition = (r.condition or "always").strip()

        add_items = False

        # ------------------------------------------
        # ALWAYS
        # ------------------------------------------

        if condition == "always":
            add_items = True

        # ------------------------------------------
        # FEATURE
        # ------------------------------------------

        elif condition.startswith("feature:"):
            feature = condition.split(":")[1]
            if feature in features:
                add_items = True

        # ------------------------------------------
        # ANSWER
        # ------------------------------------------

        elif condition.startswith("answer:"):
            try:
                key, val = condition.split(":")[1].split("=")
                if answers.get(key) == val:
                    add_items = True
            except:
                pass

        # ------------------------------------------
        # ITEMS HINZUFÜGEN
        # ------------------------------------------

        if add_items:
            rule_items = [i.strip() for i in r.items.split(",") if i.strip()]
            items.extend(rule_items)

            print(f"✔ Regel angewendet: {condition} → {rule_items}")

    # --------------------------------------------------
    # DUPLIKATE ENTFERNEN
    # --------------------------------------------------

    items = list(dict.fromkeys(items))

    print("🧠 FINAL ITEMS:", items)

    return items, context