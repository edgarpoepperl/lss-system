# =========================================================
# OFFER SERVICE (FINAL – CATALOG DRIVEN)
# =========================================================

from engines.decision_engine import decide_items
from engines.catalog_engine import load_catalog_items
from engines.pricing_engine import calculate_price
from engines.package_engine import build_packages
from engines.offer_engine import build_offer
from engines.explanation_engine import explain_items

from services.context_builder import build_context
from engines.upsell_engine import build_upsells

from sqlalchemy import text

# =========================================================
# HAUPTFUNKTION
# =========================================================

def generate_offer(lead, analysis: dict, answers: dict, db):

    print("\n==============================")
    print("🚀 GENERATE OFFER START")
    print("==============================")

    try:
        # --------------------------------------------------
        # 1. CONTEXT
        # --------------------------------------------------

        context = build_context(analysis, answers, db)

        # --------------------------------------------------
        # 2. DECISION ENGINE → ITEMS
        # --------------------------------------------------

        result = decide_items(context, db)

        if isinstance(result, tuple):
            items, decision_context = result
        else:
            items = result
            decision_context = {}

        print("🧠 ITEMS:", items)

        # --------------------------------------------------
        # 3. PRICING
        # --------------------------------------------------

        total, breakdown = calculate_price(items, context, db)

        print("💰 FINAL PRICE:", total)

        # --------------------------------------------------
        # 4. PACKAGES
        # --------------------------------------------------

        packages = build_packages(breakdown, total, context)

        # --------------------------------------------------
        # 5. EXPLANATIONS
        # --------------------------------------------------

        explanations = explain_items(items, context)

        # --------------------------------------------------
        # 🔥 6. UPSSELLS (JETZT ERST!)
        # --------------------------------------------------

        from engines.upsell_engine import build_upsells

        upsells = build_upsells(context, items, breakdown)

        # --------------------------------------------------
        # 7. OFFER
        # --------------------------------------------------

        offer = build_offer(
            lead=lead,
            context=context,
            breakdown=breakdown,
            total=total,
            packages=packages,
            explanations=explanations,
            upsells=upsells
        )

        # --------------------------------------------------
        # FINAL RETURN
        # --------------------------------------------------

        offer["price"] = total
        offer["total"] = total
        offer["items"] = items
        offer["breakdown"] = breakdown
        offer["packages"] = packages
        offer["explanations"] = explanations
        offer["upsells"] = upsells

        print("✅ OFFER ERSTELLT")
        print("==============================\n")

        return offer

    except Exception as e:
        print("❌ GENERATE ERROR:", e)

        return {
            "price": 0,
            "total": 0,
            "items": [],
            "breakdown": [],
            "packages": [],
            "explanations": [],
            "upsells": [],
            "text": "",
            "error": str(e)
        }


# =========================================================
# PDF GENERATION
# =========================================================

def generate_offer_with_pdf(lead, analysis, answers, db):

    from services.pdf_service import generate_offer_pdf

    offer = generate_offer(lead, analysis, answers, db)

    if offer.get("error"):
        return offer

    filename = f"static/angebot_{lead.id}.pdf"

    generate_offer_pdf(
        offer=offer,
        company=offer.get("meta", {}),
        meta={
            "customer_name": lead.name,
            "title": "Individuelles Angebot"
        },
        filename=filename
    )

    return {
        "price": offer.get("price", 0),
        "pdf": filename,
        "text": offer.get("text", ""),
        "items": offer.get("items", []),
        "breakdown": offer.get("breakdown", []),
        "packages": offer.get("packages", []),
        "explanations": offer.get("explanations", [])
    }


# =========================================================
# ANSWERS HELPER
# =========================================================

def get_answers_for_lead(lead_id, db):

    rows = db.execute(text("""
        SELECT question_key, answer
        FROM lead_answers
        WHERE lead_id = :lead_id
    """), {"lead_id": lead_id}).fetchall()

    answers = {}

    for r in rows:
        answers[str(r.question_key)] = r.answer

    return answers