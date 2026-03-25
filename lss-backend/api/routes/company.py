# =========================================================
# COMPANY PROFILE ROUTES
# =========================================================

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.session import get_db
from database.models import CompanyProfile

router = APIRouter()


# =========================================================
# GET COMPANY (erstes Profil laden)
# =========================================================

@router.get("/company")
def get_company(db: Session = Depends(get_db)):

    company = db.query(CompanyProfile).first()

    if not company:
        return {"message": "No company profile found"}

    return company


# =========================================================
# CREATE COMPANY
# =========================================================

@router.post("/company")
def create_company(data: dict, db: Session = Depends(get_db)):

    company = CompanyProfile(
        name=data.get("name"),
        industry=data.get("industry", "handwerk"),
        tone=data.get("tone", "bodenständig"),
        formality=data.get("formality", "sie"),
        style=data.get("style", "kurz"),
        closing_style=data.get("closing_style", "locker"),
        email=data.get("email"),
        phone=data.get("phone")
    )

    db.add(company)
    db.commit()
    db.refresh(company)

    return company


# =========================================================
# UPDATE COMPANY
# =========================================================

@router.put("/company/{company_id}")
def update_company(company_id: int, data: dict, db: Session = Depends(get_db)):

    company = db.query(CompanyProfile).filter(CompanyProfile.id == company_id).first()

    if not company:
        raise HTTPException(status_code=404, detail="Company not found")

    # Update Felder
    for key, value in data.items():
        if hasattr(company, key):
            setattr(company, key, value)

    db.commit()
    db.refresh(company)

    return company
