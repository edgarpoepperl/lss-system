from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.session import get_db
from database.models import Lead

router = APIRouter()


# ----------------------------------------
# GET LEADS (🔥 DAS BRAUCHT DEIN DASHBOARD)
# ----------------------------------------

@router.get("/leads")
def get_leads(db: Session = Depends(get_db)):

    leads = db.query(Lead).order_by(Lead.created_at.desc()).all()

    return [
        {
            "id": l.id,
            "name": l.name,
            "email": l.email,
            "phone": l.phone,
            "message": l.message,
            "category": l.category,
            "score": l.score,
            "status": l.status
        }
        for l in leads
    ]


# ----------------------------------------
# STATUS UPDATE (für Drag & Drop)
# ----------------------------------------

@router.post("/leads/{lead_id}/status")
def update_lead_status(
    lead_id: int,
    data: dict,
    db: Session = Depends(get_db)
):
    new_status = data.get("status")

    if not new_status:
        raise HTTPException(status_code=400, detail="Status fehlt")

    lead = db.query(Lead).filter(Lead.id == lead_id).first()

    if not lead:
        raise HTTPException(status_code=404, detail="Lead nicht gefunden")

    print(f"STATUS UPDATE: {lead.id} → {new_status}")

    lead.status = new_status

    db.commit()

    return {"success": True}