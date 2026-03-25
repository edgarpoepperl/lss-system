# =========================================================
# RULES API
# =========================================================

from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session

from database.session import get_db
from database.models import DecisionRule

router = APIRouter()


# =========================================================
# GET ALL RULES
# =========================================================

@router.get("/rules")
def get_rules(db: Session = Depends(get_db)):

    rules = db.query(DecisionRule).all()

    return rules


# =========================================================
# CREATE RULE
# =========================================================

@router.post("/rules")
def create_rule(
    data: dict = Body(...),
    db: Session = Depends(get_db)
):

    items = data.get("items")

    # 🔥 VALIDIERUNG
    if not items or not items.strip():
        raise HTTPException(
            status_code=400,
            detail="Items dürfen nicht leer sein (z.B. 'analysis,concept')"
        )

    rule = DecisionRule(
        project=data.get("project"),
        industry=data.get("industry"),
        condition=data.get("condition"),
        items=items,
        priority=data.get("priority", 1)
    )

    db.add(rule)
    db.commit()
    db.refresh(rule)

    return rule


# =========================================================
# DELETE RULE
# =========================================================

@router.delete("/rules/{rule_id}")
def delete_rule(rule_id: int, db: Session = Depends(get_db)):

    rule = db.query(DecisionRule).filter(DecisionRule.id == rule_id).first()

    if not rule:
        raise HTTPException(status_code=404, detail="Rule not found")

    db.delete(rule)
    db.commit()

    return {"success": True}

# =========================================================
# PREVIEW RULE
# =========================================================

from engines.condition_engine import evaluate_condition

@router.post("/rules/preview")
def preview_rule(data: dict = Body(...)):

    condition = data.get("condition")

    # 👉 Dummy Context (kann später dynamisch werden)
    context = {
        "pages": data.get("pages", 3),
        "features": data.get("features", ["seo"]),
        "request_type": data.get("request_type", "project"),
        "industry": data.get("industry", "default"),
        "project": data.get("project", "website"),
    }

    result = evaluate_condition(condition, context)

    return {
        "condition": condition,
        "context": context,
        "result": result
    }
    
# =========================================================
# PREVIEW OFFER (FULL PIPELINE)
# =========================================================

from services.offer_service import generate_offer

@router.post("/rules/preview-offer")
def preview_offer(data: dict = Body(...), db: Session = Depends(get_db)):

    # 👉 Fake Lead
    class DummyLead:
        name = "Testkunde"

    lead = DummyLead()

    # 👉 Fake Analyse
    analysis = {
        "project": data.get("project", "website"),
        "industry": data.get("industry", "default"),
        "needs": data.get("features", []),
        "message": "Preview Anfrage"
    }

    # 👉 Fake Answers
    answers = {
        "pages": data.get("pages", 3),
        "seo": "seo" in data.get("features", []),
    }

    offer = generate_offer(lead, analysis, answers, db)

    return offer