from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database.session import get_db
from services.offer_service import generate_offer

router = APIRouter(prefix="/industry", tags=["Industry"])


class IndustryRequest(BaseModel):
    company_name: str
    project_title: str
    description: str
    domain_key: str


@router.post("/request-project")
def create_industry_project(
    data: IndustryRequest,
    db: Session = Depends(get_db)
):

    try:
        offer = generate_offer(
            message=data.description,
            db=db
        )
    except Exception as e:
        print("❌ OFFER ERROR:", e)
        offer = {}

    return {
        "company": data.company_name,
        "project": data.project_title,
        "domain": data.domain_key,
        "generated_offer": offer
    }