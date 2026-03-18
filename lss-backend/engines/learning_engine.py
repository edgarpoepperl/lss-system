from sqlalchemy import text
from database.connection import engine


def load_learning_factor(project_key: str):

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT estimated_hours, actual_hours
                FROM project_learning
                WHERE project_type_key = :key
            """),
            {"key": project_key}
        )

        rows = result.fetchall()

    if not rows:
        return {
            "factor": 1.0,
            "samples": 0
        }

    total_factor = 0.0
    count = 0

    for row in rows:

        estimated = float(row.estimated_hours or 0)
        actual = float(row.actual_hours or 0)

        if estimated > 0:
            total_factor += actual / estimated
            count += 1

    if count == 0:
        return {
            "factor": 1.0,
            "samples": 0
        }

    factor = total_factor / count

    return {
        "factor": round(factor, 2),
        "samples": count
    }