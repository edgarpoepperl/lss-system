from fastapi import APIRouter
from services.catalog_loader import load_catalog
from services.rules_loader import load_rules
from engines.pricing_engine import calculate_price

router = APIRouter()

# Daten einmal laden (Performance!)
catalog = load_catalog("data/catalog_v2.csv")
rules = load_rules("data/rules.json")


@router.post("/calculate")
def calculate(context: dict):

    if "project" not in context:
        return {
            "error": "project fehlt im Request"
        }

    total, breakdown = calculate_price(context, catalog, rules)

    return {
        "total": total,
        "breakdown": breakdown
    }