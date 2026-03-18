from sqlalchemy import text
from database.connection import engine


def load_project_type(project_key: str):

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT 
                    i.id,
                    i.name,
                    i.description,
                    p.price_net
                FROM project_type_items pti
                JOIN catalog_items i
                    ON i.id = pti.catalog_item_id
                LEFT JOIN catalog_prices p
                    ON p.catalog_item_id = i.id
                WHERE pti.project_type_key = :key
                ORDER BY pti.position_order
            """),
            {"key": project_key}
        )

        rows = result.fetchall()

    items = []

    for row in rows:

        items.append({
            "id": row.id,
            "name": row.name,
            "description": row.description,
            "price": float(row.price_net or 0)
        })

    return items


def load_project_phases(project_key: str):

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT phase_name
                FROM project_type_phases
                WHERE project_type_key = :key
                ORDER BY position_order
            """),
            {"key": project_key}
        )

        rows = result.fetchall()

    # 👉 Wenn DB leer → Fallback
    if not rows:
        return [
            "Analyse",
            "Konzeption",
            "Design",
            "Entwicklung",
            "Launch"
        ]

    return [row.phase_name for row in rows]


def load_project_tasks(project_key: str):

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT phase_name, task_name
                FROM project_type_tasks
                WHERE project_type_key = :key
                ORDER BY phase_name, position_order
            """),
            {"key": project_key}
        )

        rows = result.fetchall()

    tasks = {}

    for row in rows:

        phase = row.phase_name

        if phase not in tasks:
            tasks[phase] = []

        tasks[phase].append(row.task_name)

    return tasks


def load_task_estimates(project_key: str):

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT phase_name, task_name, estimated_hours
                FROM project_task_estimates
                WHERE project_type_key = :key
            """),
            {"key": project_key}
        )

        rows = result.fetchall()

    estimates = {}

    for row in rows:

        phase = row.phase_name

        if phase not in estimates:
            estimates[phase] = []

        estimates[phase].append({
            "task": row.task_name,
            "hours": float(row.estimated_hours)
        })

    return estimates


def load_task_roles(project_key: str):

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT phase_name, task_name, role_key
                FROM project_task_roles
                WHERE project_type_key = :key
            """),
            {"key": project_key}
        )

        rows = result.fetchall()

    roles = {}

    for row in rows:

        phase = row.phase_name

        if phase not in roles:
            roles[phase] = []

        roles[phase].append({
            "task": row.task_name,
            "role": row.role_key
        })

    return roles


def load_task_checklists(project_key: str):

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT
                    phase_name,
                    task_name,
                    checklist_item,
                    position_order
                FROM project_task_checklists
                WHERE project_type_key = :key
                ORDER BY phase_name, task_name, position_order
            """),
            {"key": project_key}
        )

        rows = result.fetchall()

    checklists = {}

    for row in rows:

        phase = row.phase_name
        task = row.task_name
        item = row.checklist_item

        if phase not in checklists:
            checklists[phase] = {}

        if task not in checklists[phase]:
            checklists[phase][task] = []

        checklists[phase][task].append(item)

    return checklists

def load_feature_items(feature: str):

    from engines.catalog_engine import load_services

    feature_map = {

        "seo": [3],        # SEO Grundoptimierung
        "shop": [9],       # Shop Modul
        "booking": [10],   # Terminbuchung
        "landingpage": [11],
        "branding": [12],
        "marketing": [13]

    }

    item_ids = feature_map.get(feature, [])

    if not item_ids:
        return []

    return load_services(item_ids)

def analyze_project_health(
    cost_breakdown,
    capacity,
    questions,
    risks,
    total_hours
):

    warnings = []
    recommendations = []

    # Kapazitätsprüfung
    for role, data in cost_breakdown.items():

        hours = data["hours"]

        if role not in capacity:
            continue

        weekly = capacity[role]["available"]

        if weekly == 0:
            warnings.append(f"Keine Kapazität für Rolle: {role}")
            recommendations.append(
                "Projektstart verschieben oder externe Unterstützung prüfen"
            )

        elif hours > weekly * 2:
            warnings.append(f"Hohe Auslastung für Rolle: {role}")

    # viele offene Fragen
    if len(questions) > 2:
        warnings.append("Viele Projektanforderungen sind noch unklar")
        recommendations.append("Kickoff-Workshop vor Projektstart durchführen")

    # bekannte Risiken
    if risks:
        warnings.append("Projekt enthält bekannte Risiken")

    # Projektgröße
    if total_hours > 80:
        recommendations.append("Projekt in mehrere Phasen aufteilen")

    risk_level = "low"

    if len(warnings) > 2:
        risk_level = "high"
    elif warnings:
        risk_level = "medium"

    return {
        "risk_level": risk_level,
        "warnings": warnings,
        "recommendations": recommendations
    }