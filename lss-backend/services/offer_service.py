# =========================================================
# OFFER SERVICE (FINAL – CLEAN & STABLE)
# =========================================================

from engines.decision_engine import decide_items
from engines.pricing_engine import calculate_price
from engines.package_engine import build_packages
from engines.offer_engine import build_offer

from services.context_builder import build_context
from services.rules_loader import load_rules


# =========================================================
# HAUPTFUNKTION
# =========================================================

def generate_offer(lead, analysis: dict, answers: dict, db):
    """
    Zentrale Orchestrierung:
    Lead → Context → Decision → Pricing → Packages → Offer
    """

    print("\n==============================")
    print("🚀 GENERATE OFFER START")
    print("==============================")

    # --------------------------------------------------
    # 1. CONTEXT
    # --------------------------------------------------

    context = build_context(analysis, answers, db)

    if not context:
        raise ValueError("❌ Kein Context erzeugt")

    # --------------------------------------------------
    # 3. DECISION ENGINE
    # --------------------------------------------------

    items, decision_context = decide_items(context, db)

    if not items:
        raise ValueError("❌ Keine Items entschieden")

    print("🧠 ITEMS:", items)

    # --------------------------------------------------
    # 4. PRICING (🔥 DB)
    # --------------------------------------------------

    total, breakdown = calculate_price(context, items, db)

    if total is None:
        raise ValueError("❌ Pricing fehlgeschlagen")

    # --------------------------------------------------
    # 5. PACKAGES
    # --------------------------------------------------

    packages = build_packages(breakdown, total, context)

    # --------------------------------------------------
    # 6. OFFER ENGINE
    # --------------------------------------------------

    offer = build_offer(
        lead=lead,
        context=context,
        breakdown=breakdown,
        total=total,
        packages=packages
    )

    # --------------------------------------------------
    # 7. METADATEN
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


# =========================================================
# DEBUG VERSION
# =========================================================

def generate_offer_debug(lead, analysis: dict, answers: dict, db):

    print("\n🐞 DEBUG MODE")

    context = build_context(analysis, answers, db)

    rules = load_rules("data/rules.json")

    items, decision_context = decide_items(context, rules)
    total, breakdown = calculate_price(context, items, db)
    packages = build_packages(breakdown, total, context)

    offer = build_offer(
        lead=lead,
        context=context,
        breakdown=breakdown,
        total=total,
        packages=packages
    )

    return {
        "context": context,
        "items": items,
        "decision_context": decision_context,
        "pricing": {
            "total": total,
            "breakdown": breakdown
        },
        "packages": packages,
        "offer": offer
    }


# =========================================================
# PDF GENERATION
# =========================================================

def generate_offer_with_pdf(lead, analysis: dict, answers: dict, db):

    from services.pdf_service import generate_offer_pdf

    offer = generate_offer(lead, analysis, answers, db)

    filename = f"angebot_{lead.id}.pdf"

    generate_offer_pdf(
        offer=offer,
        company=offer.get("meta", {}),
        meta={
            "customer_name": lead.name,
            "title": "Individuelles Angebot"
        },
        filename=f"static/{filename}"
    )

    return {
        "offer": offer,
        "pdf": filename
    }