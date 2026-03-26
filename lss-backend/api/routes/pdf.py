# =========================================================
# PDF ROUTE (EPOSS360 – FINAL)
# =========================================================

from fastapi import APIRouter, Depends, Body, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from pathlib import Path

from database.session import get_db
from database.models import Lead

from services.offer_service import generate_offer

router = APIRouter()


# =========================================================
# PDF GENERIEREN
# =========================================================

@router.post("/{lead_id}")
def create_pdf(
    lead_id: int,
    data: dict = Body(...),
    db: Session = Depends(get_db)
):

    print("\n📄 PDF GENERATION START")

    # --------------------------------------------------
    # 1. LEAD LADEN
    # --------------------------------------------------

    lead = db.query(Lead).filter(Lead.id == lead_id).first()

    if not lead:
        raise HTTPException(status_code=404, detail="Lead nicht gefunden")

    answers = data.get("answers", {})

    # --------------------------------------------------
    # 2. OFFER GENERIEREN
    # --------------------------------------------------

    from services.lead_analysis_v2 import analyze_lead_v2

    analysis = analyze_lead_v2(lead)

    offer = generate_offer(lead, analysis, answers, db)

    if offer.get("error"):
        raise HTTPException(
            status_code=500,
            detail=f"Offer Fehler: {offer['error']}"
        )

    # --------------------------------------------------
    # 3. PDF PFAD
    # --------------------------------------------------

    pdf_dir = Path("static")
    pdf_dir.mkdir(exist_ok=True)

    filename = pdf_dir / f"angebot_{lead.id}.pdf"

    # --------------------------------------------------
    # 4. PDF ERSTELLEN
    # --------------------------------------------------

    try:
        from services.pdf_service import generate_offer_pdf

        generate_offer_pdf(
            offer=offer,
            company=offer.get("meta", {}),
            meta={
                "customer_name": lead.name,
                "title": "Individuelles Angebot"
            },
            filename=str(filename)
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"PDF Fehler: {str(e)}"
        )

    print("✅ PDF ERSTELLT:", filename)

    # --------------------------------------------------
    # 5. FILE RESPONSE
    # --------------------------------------------------

    return {
        "success": True,
        "pdf": str(filename)
    }