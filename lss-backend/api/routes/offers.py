from fastapi import APIRouter, Depends, Body, HTTPException
from sqlalchemy.orm import Session

from database.session import get_db
from database.models import Lead

from engines.offer_engine import build_offer
from services.lead_analysis_v2 import analyze_lead_v2
from engines.lead_state_engine import next_state_after_offer

router = APIRouter()


@router.post("/generate-offer/{lead_id}")
def generate_offer_for_lead(
    lead_id: int,
    payload: dict = Body(default={}),
    db: Session = Depends(get_db)
):

    # Lead laden
    lead = db.query(Lead).filter(Lead.id == lead_id).first()

    if not lead:
        raise HTTPException(status_code=404, detail="Lead nicht gefunden")

    answers = payload.get("answers", {}) or {}

    # Analyse prüfen
    analysis = lead.analysis

    # Falls noch keine Analyse existiert → automatisch erzeugen
    if not analysis:

        analysis = analyze_lead_v2(
            lead.message or "",
            db=db,
            lead_id=lead_id
        )

        lead.analysis = analysis
        lead.status = "analyse"

        db.commit()
        db.refresh(lead)

    # Status prüfen
    if lead.status not in ["analyse", "angebot"]:
        raise HTTPException(status_code=400, detail="Analyse fehlt")

    # Angebot generieren
    offer = build_offer(
        message=lead.message or "",
        answers=answers,
        db=db,
        analysis=analysis
    )

    # Status aktualisieren
    lead.status = next_state_after_offer()

    db.commit()

    return offer