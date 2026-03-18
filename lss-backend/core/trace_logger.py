from sqlalchemy import text
import json


def trace_step(db, lead_id, step, data):

    if db is None:
        return

    if lead_id is None:
        return

    db.execute(
        text("""
        INSERT INTO system_trace (lead_id, step, data)
        VALUES (:lead_id, :step, :data)
        """),
        {
            "lead_id": lead_id,
            "step": step,
            "data": json.dumps(data)   # <- WICHTIG
        }
    )

    db.commit()