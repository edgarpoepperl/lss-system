from typing import Dict, List

from engines.catalog_engine import load_services
from engines.project_engine import load_project_type, load_feature_items


def match_services(intent_data):

    # Falls jemand aus Versehen nur einen String übergibt
    if isinstance(intent_data, str):

        intent = intent_data
        features = []

    else:

        intent = intent_data.get("intent")
        features = intent_data.get("features", [])

    services = []

    # Website Projekte
    if intent in ["website", "website_relaunch"]:
        services.append("website_basis")

    # Shop
    if intent == "shop_project":
        services.append("shop_setup")

    # Features
    if "seo" in features:
        services.append("seo_setup")

    if "landingpage" in features:
        services.append("landingpage_design")

    if "branding" in features:
        services.append("branding_package")

    if "marketing" in features:
        services.append("marketing_setup")

    return services