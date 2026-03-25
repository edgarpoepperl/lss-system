from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from pathlib import Path
import time

from services.pdf_service import generate_offer_pdf
from services.offer_service import generate_offer

router = APIRouter(prefix="/pdf", tags=["PDF"])


# Request Schema
class OfferRequest(BaseModel):
    message: str


@router.post("/generate-offer")
def generate_offer_pdf(request: OfferRequest):

    try:

        # Angebot generieren
        offer = generate_offer(request.message)

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Offer generation failed: {str(e)}"
        )

    # Ordner für PDFs
    pdf_dir = Path("generated_pdfs")
    pdf_dir.mkdir(exist_ok=True)

    # Dateiname erzeugen
    filename = pdf_dir / f"angebot_{int(time.time())}.pdf"

    try:

        # PDF erstellen
        create_pdf(offer, str(filename))

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"PDF generation failed: {str(e)}"
        )

    # Datei zurückgeben
    return FileResponse(
        path=str(filename),
        media_type="application/pdf",
        filename=filename.name
    )