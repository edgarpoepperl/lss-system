from typing import Dict, Any, List
from services.catalog_service import load_catalog_item
from engines.project_planner_engine import generate_project_structure
from engines.offer_tiers_engine import build_offer_tiers
from core.trace_logger import trace_step


def deduplicate_items(items: List[Dict]) -> List[Dict]:
    seen=set()
    result=[]
    for item in items:
        key=(item.get("id"),item.get("name"))
        if key in seen:
            continue
        seen.add(key)
        result.append(item)
    return result


def calculate_total(items: List[Dict]) -> float:
    total=0.0
    for item in items:
        total+=float(item.get("price",0))
    return round(total,2)


def format_offer_text(project:str,items:List[Dict],total:float)->str:
    lines=[]
    lines.append("Angebotsentwurf")
    lines.append("")
    lines.append(f"Projekt: {project}")
    lines.append("")
    lines.append("Leistungen")
    lines.append("")
    for item in items:
        lines.append(f"• {item['name']}")
        if item.get("description"):
            lines.append(item["description"])
        lines.append(f"Preis: {item['price']:.2f} €")
        lines.append("")
    lines.append("Gesamtpreis")
    lines.append("")
    lines.append(f"{total:.2f} € netto")
    return "\n".join(lines)


def apply_answers(items:List[Dict],answers:Dict[str,Any],db,lead_id=None):
    if not answers:
        return items
    normalized=items.copy()

    def has_item(term):
        term=term.lower()
        for i in normalized:
            if term in i["name"].lower():
                return True
        return False

    def add_item(name):
        item=load_catalog_item(name,db)
        if item and not has_item(name):
            normalized.append(item)

    def remove_item(term):
        term=term.lower()
        return[i for i in normalized if term not in i["name"].lower()]

    if answers.get("website_existing")=="Ja":
        normalized=remove_item("website")
    if answers.get("website_seo")=="Ja":
        add_item("SEO Grundoptimierung")
    if answers.get("website_content")=="Nein":
        add_item("Content Erstellung")
    if answers.get("website_social")=="Ja":
        add_item("Social Media Setup")

    if db and lead_id:
        trace_step(db,lead_id,"wizard_answers",{"answers":answers})

    return normalized


def build_offer(message:str,answers:Dict[str,Any],db,analysis=None)->Dict[str,Any]:
    if not analysis:
        raise ValueError("Offer Engine benötigt eine bestehende Analyse")

    lead_id=analysis.get("lead_id")
    project=analysis.get("project","Unbekannt")
    subtype=analysis.get("subtype","")
    modules=analysis.get("needs",[])

    items=[]
    analysis_items=analysis.get("items")

    if analysis_items:
        for item in analysis_items:
            if isinstance(item,dict):
                items.append({
                    "name":item.get("name"),
                    "price":float(item.get("price",0)),
                    "description":item.get("description")
                })

    # FALLBACK (ohne Catalog / Decision Engine)
    if not items:
        print("⚠️ Kein Catalog aktiv – nutze einfache Default-Items")

        if "Website" in project:
            items.append({
                "name": "Website Erstellung",
                "price": 1500,
                "description": "Konzeption, Design und Umsetzung"
            })

        if "seo" in modules:
            items.append({
                "name": "SEO Optimierung",
                "price": 500,
                "description": "Grundoptimierung für Suchmaschinen"
            })

    items=apply_answers(items,answers or {},db,lead_id)
    items=deduplicate_items(items)
    total=calculate_total(items)
    offer_tiers=build_offer_tiers(items,db)
    project_structure=generate_project_structure(project,subtype)
    offer_text=format_offer_text(project=project,items=items,total=total)

    if db and lead_id:
        trace_step(db,lead_id,"offer_generated",{"items":items,"total":total})

    return{
        "project":project,
        "subtype":subtype,
        "modules":modules,
        "items":items,
        "total":total,
        "analysis":analysis,
        "answers":answers or {},
        "offer_text":offer_text,
        "offer_tiers":offer_tiers,
        "project_phases":project_structure["phases"],
        "project_tasks":project_structure["tasks"]
    }