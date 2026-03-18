import importlib
from sqlalchemy import text


def check_module(module_name):

    try:
        importlib.import_module(module_name)
        print(f"[OK] Modul geladen: {module_name}")
        return True

    except Exception as e:
        print(f"[ERROR] Modulproblem: {module_name}")
        print(e)
        return False


def check_function(module_name, function_name):

    try:
        module = importlib.import_module(module_name)

        if hasattr(module, function_name):
            print(f"[OK] Funktion vorhanden: {module_name}.{function_name}")
            return True

        else:
            print(f"[ERROR] Funktion fehlt: {module_name}.{function_name}")
            return False

    except Exception as e:
        print(f"[ERROR] Modul nicht ladbar: {module_name}")
        print(e)
        return False


def check_table(db, table_name):

    try:

        result = db.execute(
            text(f"SELECT to_regclass('{table_name}')")
        ).fetchone()

        if result[0] is None:
            print(f"[ERROR] Tabelle fehlt: {table_name}")
            return False

        print(f"[OK] Tabelle vorhanden: {table_name}")
        return True

    except Exception as e:
        print(f"[ERROR] Tabellenprüfung fehlgeschlagen: {table_name}")
        print(e)
        return False


def run_system_health_check(db):

    print("\n==============================")
    print("EPOSS360 SYSTEM HEALTH CHECK")
    print("==============================\n")

    modules = [
        "engines.offer_engine",
        "engines.decision_engine",
        "services.lead_analysis_v2",
        "engines.semantic_engine"
    ]

    functions = [
        ("engines.decision_engine", "decide_items"),
        ("services.lead_analysis_v2", "analyze_lead_v2")
    ]

    tables = [
        "leads",
        "system_trace",
        "offers"
    ]

    ok = True

    for m in modules:
        if not check_module(m):
            ok = False

    for module, func in functions:
        if not check_function(module, func):
            ok = False

    for t in tables:
        if not check_table(db, t):
            ok = False

    if ok:
        print("\nSYSTEM STATUS: OK\n")

    else:
        print("\nSYSTEM STATUS: ERRORS FOUND\n")

    return ok
