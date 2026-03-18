from fastapi import APIRouter
from pydantic import BaseModel

from engines.offer_engine import build_offer

router = APIRouter(prefix="/industry", tags=["Industry"])


class IndustryRequest(BaseModel):

    company_name: str
    project_title: str
    description: str
    domain_key: str


@router.post("/request-project")
def create_industry_project(data: IndustryRequest):

    offer = build_offer(
        message=data.description,
        answers={},
        db=db
    )

    return {
        "company": data.company_name,
        "project": data.project_title,
        "domain": data.domain_key,
        "generated_offer": offer
    }