def generate_offer(result: dict, answers: dict = None):

    answers = answers or {}

    print("🧠 OFFER ANSWERS:", answers)

    positions = []
    total = 0

    modules = {}

    # ===================================================
    # 1. BASIS: TASKS AUS PROJECT ENGINE
    # ===================================================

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

    # ===================================================
    # 2. 🔥 DYNAMIK ÜBER ANSWERS
    # ===================================================

    # 👉 Seiten beeinflussen Preis
    pages = int(answers.get("pages", 1))

    if pages > 1:
        extra_pages_cost = (pages - 1) * 120  # dein Hebel

        modules.setdefault("Website", {
            "tasks": [],
            "total": 0
        })

        modules["Website"]["tasks"].append({
            "task": f"Zusätzliche Seiten ({pages})",
            "hours": 0,
            "rate": 0,
            "cost": extra_pages_cost
        })

        modules["Website"]["total"] += extra_pages_cost
        total += extra_pages_cost

    # 👉 SEO optional
    if answers.get("seo") == "Ja":

        seo_cost = 800

        modules.setdefault("SEO", {
            "tasks": [],
            "total": 0
        })

        modules["SEO"]["tasks"].append({
            "task": "SEO Grundoptimierung",
            "hours": 8,
            "rate": 100,
            "cost": seo_cost
        })

        modules["SEO"]["total"] += seo_cost
        total += seo_cost

    # ===================================================
    # 3. POSITIONEN BAUEN
    # ===================================================

    for module_name, data in modules.items():
        positions.append({
            "title": module_name,
            "tasks": data["tasks"],
            "total": round(data["total"], 2)
        })

    # ===================================================
    # 4. TEXT GENERIEREN
    # ===================================================

    lines = []
    lines.append("ANGEBOT")
    lines.append("")

    for pos in positions:
        lines.append(f"{pos['title']}: {pos['total']} €")

        for t in pos["tasks"]:
            lines.append(
                f"  - {t['task']} ({t.get('hours', 0)}h x {t.get('rate', 0)}€ = {t['cost']}€)"
            )

        lines.append("")

    lines.append(f"GESAMT: {round(total, 2)} €")

    return {
        "positions": positions,
        "total": round(total, 2),
        "text": "\n".join(lines)
    }