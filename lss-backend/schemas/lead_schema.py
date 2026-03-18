from pydantic import BaseModel
from typing import Optional


class LeadCreate(BaseModel):

    company_name: str
    contact_person: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    website: Optional[str] = None

    industry: Optional[str] = None
    region: Optional[str] = None
    source: Optional[str] = None

    budget_min: Optional[float] = None
    budget_max: Optional[float] = None

    needs_website: bool = False
    needs_seo: bool = False
    needs_branding: bool = False