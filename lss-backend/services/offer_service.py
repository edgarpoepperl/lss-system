# =========================================================
# OFFER SERVICE (FINAL – STABIL & SAUBER)
# =========================================================

from engines.decision_engine import decide_items
from engines.pricing_engine import calculate_price
from engines.package_engine import build_packages
from engines.offer_engine import build_offer
from engines.explanation_engine import explain_items

from services.context_builder import build_context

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

        if not context:
            raise ValueError("❌ Kein Context erzeugt")

        # --------------------------------------------------
        # 2. DECISION ENGINE
        # --------------------------------------------------

        result = decide_items(context, db)

        if isinstance(result, tuple):
            items, decision_context = result
        else:
            items = result
            decision_context = {}

        if not items or not isinstance(items, list):
            raise ValueError("❌ Keine gültigen Items entschieden")

        print("🧠 ITEMS:", items)

        # --------------------------------------------------
        # 3. PRICING
        # --------------------------------------------------

        price_result = calculate_price(items, context, db)

        # 🔥 wichtig: robust unpack
        if isinstance(price_result, tuple):
            total, breakdown = price_result
        else:
            raise ValueError("❌ Pricing liefert kein Tuple")

        if total is None:
            raise ValueError("❌ Pricing fehlgeschlagen")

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
        # 6. OFFER ENGINE
        # --------------------------------------------------

        offer = build_offer(
            lead=lead,
            context=context,
            breakdown=breakdown,
            total=total,
            packages=packages,
            explanations=explanations
        )

        # 🔥 WICHTIG: Daten fürs Frontend sichern
        offer["price"] = total
        offer["total"] = total
        offer["breakdown"] = breakdown
        offer["items"] = items
        offer["packages"] = packages
        offer["explanations"] = explanations

        # --------------------------------------------------
        # 7. META
        # --------------------------------------------------

        offer["meta"] = {
            "project": context.get("project"),
            "industry": context.get("industry"),
            "request_type": context.get("request_type"),
            "decision_context": decision_context
        }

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
            "text": "",
            "error": str(e)
        }


# =========================================================
# PDF GENERATION
# =========================================================

def generate_offer_with_pdf(lead, analysis, answers, db):

    from services.pdf_service import generate_offer_pdf

    offer = generate_offer(lead, analysis, answers, db)

    # ❌ Wenn Fehler → kein PDF erzeugen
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