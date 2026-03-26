# =========================================================
# ADMIN ROUTES (FINAL STABLE VERSION)
# =========================================================

from fastapi import APIRouter, Depends, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy.orm import Session
from sqlalchemy import text
from fastapi.templating import Jinja2Templates

from database.session import get_db

templates = Jinja2Templates(directory="templates")

router = APIRouter(prefix="/admin")


# =========================================================
# KATALOG ANZEIGEN (🔥 MIT PREIS JOIN)
# =========================================================

@router.get("/catalog", response_class=HTMLResponse)
def admin_catalog(request: Request, db: Session = Depends(get_db)):

    rows = db.execute(text("""
        SELECT 
            ci.id,
            ci.name,
            ci.description,
            COALESCE(cp.price_net, 0) AS price
        FROM catalog_items ci
        LEFT JOIN catalog_prices cp 
            ON cp.catalog_item_id = ci.id 
            AND cp.is_active = true
        ORDER BY ci.id
    """)).fetchall()

    items = []

    for r in rows:
        print("DEBUG ITEM:", r.id, r.price)  # 👈 GANZ WICHTIG

        items.append({
            "id": r.id,
            "name": r.name,
            "description": r.description,
            "price": float(r.price or 0)
        })

    return templates.TemplateResponse(
        "admin_catalog.html",
        {
            "request": request,
            "items": items
        }
    )


# =========================================================
# ITEM UPDATE (🔥 SPEICHERT PREIS RICHTIG)
# =========================================================

@router.post("/catalog/update-item")
def update_catalog_item(
    id: int = Form(...),
    name: str = Form(...),
    description: str = Form(""),
    price: float = Form(...),
    db: Session = Depends(get_db)
):

    print(f"💾 UPDATE ITEM {id} → {price} €")

    # --------------------------------------------------
    # 1. ITEM UPDATE
    # --------------------------------------------------

    db.execute(text("""
        UPDATE catalog_items
        SET name = :name,
            description = :description
        WHERE id = :id
    """), {
        "id": id,
        "name": name,
        "description": description
    })

    # --------------------------------------------------
    # 2. ALTE PREISE DEAKTIVIEREN
    # --------------------------------------------------

    db.execute(text("""
        UPDATE catalog_prices
        SET is_active = false
        WHERE catalog_item_id = :id
    """), {"id": id})

    # --------------------------------------------------
    # 3. NEUEN PREIS SPEICHERN
    # --------------------------------------------------

    db.execute(text("""
        INSERT INTO catalog_prices (catalog_item_id, price_net, is_active)
        VALUES (:id, :price, true)
    """), {
        "id": id,
        "price": price
    })

    db.commit()

    print(f"✅ ITEM {id} gespeichert")

    return RedirectResponse("/admin/catalog", status_code=303)


# =========================================================
# NEUE LEISTUNG
# =========================================================

@router.post("/catalog/new")
def create_catalog_item(
    name: str = Form(...),
    description: str = Form(""),
    price: float = Form(...),
    db: Session = Depends(get_db)
):

    result = db.execute(text("""
        INSERT INTO catalog_items (name, description)
        VALUES (:name, :description)
        RETURNING id
    """), {
        "name": name,
        "description": description
    })

    item_id = result.fetchone().id

    db.execute(text("""
        INSERT INTO catalog_prices (catalog_item_id, price_net, is_active)
        VALUES (:id, :price, true)
    """), {
        "id": item_id,
        "price": price
    })

    db.commit()

    return RedirectResponse("/admin/catalog", status_code=303)


# =========================================================
# ITEM LÖSCHEN
# =========================================================

@router.post("/catalog/delete")
def delete_item(
    item_id: int = Form(...),
    db: Session = Depends(get_db)
):

    db.execute(text("""
        DELETE FROM catalog_prices
        WHERE catalog_item_id = :id
    """), {"id": item_id})

    db.execute(text("""
        DELETE FROM catalog_items
        WHERE id = :id
    """), {"id": item_id})

    db.commit()

    return RedirectResponse("/admin/catalog", status_code=303)


# =========================================================
# DASHBOARD
# =========================================================

@router.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request):

    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request
        }
    )