# =========================================================
# CONDITION ENGINE (AND / OR SUPPORT)
# =========================================================

def evaluate_condition(condition: str, context: dict) -> bool:

    if not condition:
        return True

    try:
        condition = condition.strip()

        # --------------------------------------------------
        # 1. Klammern behandeln (rekursiv)
        # --------------------------------------------------

        if "(" in condition and ")" in condition:
            inner = extract_inner(condition)
            result = evaluate_condition(inner, context)

            # ersetzen mit True/False
            condition = condition.replace(f"({inner})", str(result))

            return evaluate_condition(condition, context)

        # --------------------------------------------------
        # 2. OR (niedrigste Priorität)
        # --------------------------------------------------

        if " OR " in condition:
            parts = condition.split(" OR ")
            return any(evaluate_condition(p, context) for p in parts)

        # --------------------------------------------------
        # 3. AND
        # --------------------------------------------------

        if " AND " in condition:
            parts = condition.split(" AND ")
            return all(evaluate_condition(p, context) for p in parts)

        # --------------------------------------------------
        # 4. EINZELNE REGEL
        # --------------------------------------------------

        return evaluate_simple(condition, context)

    except Exception as e:
        print("🔥 CONDITION ERROR:", condition, "|", e)
        return False


# =========================================================
# SIMPLE CONDITION
# =========================================================

def evaluate_simple(condition: str, context: dict) -> bool:

    condition = condition.strip()

    # == 
    if "==" in condition:
        key, value = condition.split("==")
        return str(context.get(key.strip())) == clean(value)

    # !=
    if "!=" in condition:
        key, value = condition.split("!=")
        return str(context.get(key.strip())) != clean(value)

    # >
    if ">" in condition:
        key, value = condition.split(">")
        return float(context.get(key.strip(), 0)) > float(value)

    # <
    if "<" in condition:
        key, value = condition.split("<")
        return float(context.get(key.strip(), 0)) < float(value)

    # includes (LIST)
    if " includes " in condition:
        key, value = condition.split(" includes ")
        field = context.get(key.strip(), [])

        if isinstance(field, list):
            return clean(value) in field

        return False

    # contains (TEXT)
    if " contains " in condition:
        key, value = condition.split(" contains ")
        field = str(context.get(key.strip(), "")).lower()
        return clean(value).lower() in field

    print("⚠️ UNBEKANNTE CONDITION:", condition)
    return False


# =========================================================
# HELPER
# =========================================================

def clean(value: str) -> str:
    return value.strip().replace("'", "").replace('"', "")


def extract_inner(condition: str) -> str:
    start = condition.find("(")
    end = condition.find(")")
    return condition[start + 1:end]