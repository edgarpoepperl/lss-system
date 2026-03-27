# =========================================================
# PRICING ROUTES (FIXED & CLEAN)
# =========================================================

from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session

from database.session import get_db
from database.models import Lead

from services.lead_analysis_v2 import analyze_lead
from services.context_builder import build_context

from engines.decision_engine import decide_items
from engines.pricing_engine import calculate_price
from engines.explanation_engine import explain_items

router = APIRouter(prefix="/pricing", tags=["pricing"])


# =========================================================
# PREVIEW OFFER (LIVE)
# =========================================================

@router.post("/preview/{lead_id}")
def preview_offer(
    lead_id: int,
    payload: dict = Body(default={}),
    db: Session = Depends(get_db)
):

    print("\n==============================")
    print("⚡ LIVE PRICING PREVIEW")
    print("==============================")

    # --------------------------------------------------
    # 1. LEAD
    # --------------------------------------------------

    lead = db.query(Lead).filter(Lead.id == lead_id).first()

    if not lead:
        raise HTTPException(status_code=404, detail="Lead nicht gefunden")

    # --------------------------------------------------
    # 2. ANSWERS
    # --------------------------------------------------

    answers = payload.get("answers", {}) or {}
    print("📝 ANSWERS:", answers)

    # --------------------------------------------------
    # 3. ANALYSIS
    # --------------------------------------------------

    analysis = analyze_lead(
        data=lead.message,
        lead=lead,
        db=db
    )

    # --------------------------------------------------
    # 4. CONTEXT
    # --------------------------------------------------

    context = build_context(analysis, answers, db)

    # --------------------------------------------------
    # 5. DECISION (NUR EINMAL!)
    # --------------------------------------------------

    result = decide_items(context, lead, db)

    if isinstance(result, tuple):
        items, _ = result
    else:
        items = result

    print("🧠 ITEMS:", items)

    # --------------------------------------------------
    # 6. PRICING (🔥 DIREKT MIT ITEMS!)
    # --------------------------------------------------

    total, breakdown = calculate_price(items, context, db)

    print("💰 PREVIEW TOTAL:", total)

    # --------------------------------------------------
    # 7. EXPLANATION
    # --------------------------------------------------

    explanations = explain_items(items, context)

    # --------------------------------------------------
    # 8. RESPONSE
    # --------------------------------------------------

    return {
        "price": total,
        "breakdown": breakdown,
        "items": items,
        "explanations": explanations
    }