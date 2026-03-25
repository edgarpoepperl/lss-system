# =========================================================
# DECISION ENGINE (DB VERSION)
# =========================================================

from database.models import DecisionRule
from engines.condition_engine import evaluate_condition

def decide_items(context: dict, db):

    print("\n🧠 DECISION ENGINE (DB)")

    project = context.get("project")
    industry = context.get("industry")

    print("Projekt:", project)
    print("Industry:", industry)

    rules = db.query(DecisionRule).order_by(DecisionRule.priority).all()

    selected_items = []

    for rule in rules:
        # Projekt-Filter
        if rule.project and rule.project != project:
            continue

        # Branchen-Filter
        if rule.industry and rule.industry != industry:
            continue

        # 🔥 CONDITION CHECK
        if not evaluate_condition(rule.condition, context):
            continue

        items = [i.strip() for i in rule.items.split(",")]
        selected_items.extend(items)

    # Duplikate entfernen
    selected_items = list(set(selected_items))

    print("Final Items:", selected_items)

    return selected_items, {"rules_used": len(rules)}