# =========================================================
# DECISION ENGINE (HYBRID: CORE + DB)
# =========================================================

from database.models import DecisionRule
from engines.condition_engine import evaluate_condition


def decide_items(context: dict, db):

    print("\n🧠 DECISION ENGINE (HYBRID)")

    project = context.get("project")
    industry = context.get("industry")
    pages = context.get("pages", 1)
    features = context.get("features", [])
    has_website = context.get("has_website")
    request_type = context.get("request_type")

    print("Projekt:", project)
    print("Industry:", industry)

    items = []
    rules_used = []

    # ==================================================
    # 1. CORE LOGIK (IMMER)
    # ==================================================

    items.append("analysis")
    items.append("concept")

    rules_used.append("core_analysis")
    rules_used.append("core_concept")

    # --------------------------------------------------
    # WEBSITE BASIS
    # --------------------------------------------------

    if project == "website":

        if pages >= 1:
            items.append("dev_per_page")
            items.append("design_per_page")
            rules_used.append("core_pages")

        if has_website != "Ja":
            items.append("project_base")
            rules_used.append("core_new_site")

    # --------------------------------------------------
    # FEATURES
    # --------------------------------------------------

    if "seo" in features:
        items.append("seo_setup")
        rules_used.append("core_seo_setup")

        if pages > 1:
            items.append("seo_per_page")
            rules_used.append("core_seo_pages")

    if "content" in features:
        items.append("content_per_page")
        rules_used.append("core_content")

    # --------------------------------------------------
    # OPTIMIERUNG
    # --------------------------------------------------

    if request_type == "optimization":
        items.append("analysis")
        rules_used.append("core_optimization")

    # ==================================================
    # 2. DB RULES (ERWEITERUNG)
    # ==================================================

    db_rules_used = 0

    if db:
        rules = db.query(DecisionRule).order_by(DecisionRule.priority).all()

        for rule in rules:

            # Projekt-Filter
            if rule.project and rule.project != project:
                continue

            # Branchen-Filter
            if rule.industry and rule.industry != industry:
                continue

            # Condition prüfen
            if not evaluate_condition(rule.condition, context):
                continue

            rule_items = [i.strip() for i in rule.items.split(",")]

            items.extend(rule_items)

            db_rules_used += 1
            rules_used.append(f"db_rule_{rule.id}")

    # ==================================================
    # 3. CLEANUP
    # ==================================================

    items = list(set(items))  # Duplikate raus

    print("🧠 FINAL ITEMS:", items)

    return items, {
        "rules_used": rules_used,
        "db_rules_used": db_rules_used,
        "pages": pages,
        "features": features,
        "request_type": request_type
    }