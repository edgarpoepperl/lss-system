from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from database.session import get_db
from database.models import Lead

router = APIRouter()


@router.get("/debug/lead/{lead_id}")
def debug_lead(lead_id: int, db: Session = Depends(get_db)):

    lead = db.query(Lead).filter(Lead.id == lead_id).first()

    if not lead:
        return {"error": "Lead not found"}

    rows = db.execute(
        text("""
        SELECT step, data, created_at
        FROM system_trace
        WHERE lead_id = :lead_id
        ORDER BY created_at
        """),
        {"lead_id": lead_id}
    ).fetchall()

    trace = []

    for r in rows:
        trace.append({
            "step": r.step,
            "data": r.data,
            "created_at": str(r.created_at)
        })

    return {

        "lead": {
            "id": lead.id,
            "name": lead.name,
            "email": lead.email,
            "message": lead.message
        },

        "trace": trace

    }