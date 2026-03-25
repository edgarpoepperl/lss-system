# =========================================================
# CONDITION ENGINE
# =========================================================

def evaluate_condition(condition: str, context: dict) -> bool:
    """
    Mini-Regelsprache:
    - pages > 3
    - request_type == 'urgent'
    - 'seo' in features
    """

    if not condition:
        return True  # keine Bedingung → immer gültig

    try:
        # Kontext als Variablen verfügbar machen
        local_vars = {
            "pages": context.get("pages"),
            "features": context.get("features", []),
            "request_type": context.get("request_type"),
            "industry": context.get("industry"),
            "project": context.get("project"),
        }

        return eval(condition, {}, local_vars)

    except Exception as e:
        print("❌ CONDITION ERROR:", condition, e)
        return False
    