def generate_offer(result: dict):
    positions = []
    total = 0

    modules = {}

    for task in result.get("tasks", []):
        module = task["module"]

        if module not in modules:
            modules[module] = {
                "tasks": [],
                "total": 0
            }

        modules[module]["tasks"].append(task)
        modules[module]["total"] += task["cost"]
        total += task["cost"]

    for module_name, data in modules.items():
        positions.append({
            "title": module_name,
            "tasks": data["tasks"],
            "total": round(data["total"], 2)
        })

    # 👉 TEXT GENERIEREN
    lines = []
    lines.append("ANGEBOT")
    lines.append("")

    for pos in positions:
        lines.append(f"{pos['title']}: {pos['total']} €")

        for t in pos["tasks"]:
            lines.append(
                f"  - {t['task']} ({t['hours']}h x {t['rate']}€ = {t['cost']}€)"
            )

        lines.append("")

    lines.append(f"GESAMT: {round(total, 2)} €")

    return {
        "positions": positions,
        "total": round(total, 2),
        "text": "\n".join(lines)
    }