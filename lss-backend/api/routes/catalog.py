# =========================================================
# CATALOG ROUTES (CLEAN & STABLE)
# =========================================================

from fastapi import APIRouter, Depends, Body, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text

from database.session import get_db

router = APIRouter(prefix="/admin/catalog", tags=["catalog"])


# =========================================================
# UPDATE ITEM
# =========================================================

@router.post("/update-item")
def update_catalog_item(data: dict = Body(...), db: Session = Depends(get_db)):

    print("📥 DATA:", data)

    try:
        item_id = int(data.get("id"))
        name = (data.get("name") or "").strip()
        description = (data.get("description") or "").strip()
        price = float(data.get("price") or 0)

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Ungültige Daten: {e}")

    # --------------------------------------------------
    # VALIDATION
    # --------------------------------------------------

    if not item_id:
        raise HTTPException(status_code=400, detail="Item ID fehlt")

    # --------------------------------------------------
    # UPDATE (🔥 EINZIGE WAHRHEIT)
    # --------------------------------------------------

    db.execute(text("""
        UPDATE catalog_items
        SET name = :name,
            description = :description,
            price_net = :price
        WHERE id = :id
    """), {
        "id": item_id,
        "name": name,
        "description": description,
        "price": price
    })

    db.commit()

    print(f"✅ ITEM {item_id} gespeichert → {price} €")

    return {
        "success": True,
        "item_id": item_id,
        "price": price
    }


# =========================================================
# CREATE ITEM
# =========================================================

@router.post("/new")
def create_catalog_item(data: dict = Body(...), db: Session = Depends(get_db)):

    try:
        name = (data.get("name") or "").strip()
        description = (data.get("description") or "").strip()
        price = float(data.get("price") or 0)

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Ungültige Daten: {e}")

    if not name:
        raise HTTPException(status_code=400, detail="Name fehlt")

    db.execute(text("""
        INSERT INTO catalog_items (name, description, price_net)
        VALUES (:name, :description, :price)
    """), {
        "name": name,
        "description": description,
        "price": price
    })

    db.commit()

    print(f"✅ NEUE LEISTUNG: {name} ({price} €)")

    return {"success": True}


# =========================================================
# DELETE ITEM
# =========================================================

@router.get("/delete")
def delete_catalog_item(item_id: int, db: Session = Depends(get_db)):

    db.execute(text("""
        DELETE FROM catalog_items
        WHERE id = :id
    """), {"id": item_id})

    db.commit()

    print(f"🗑 ITEM GELÖSCHT: {item_id}")

    return {"success": True}

# =========================================================
# GET CATALOG (ADMIN PAGE DATA)
# =========================================================

@router.get("")
def get_catalog_page(db: Session = Depends(get_db)):

    rows = db.execute(text("""
        SELECT id, name, description, price_net
        FROM catalog_items
        ORDER BY id
    """)).fetchall()

    items = []

    for r in rows:
        items.append({
            "id": r.id,
            "name": r.name,
            "description": r.description,
            "price_net": float(r.price_net or 0)
        })

    print(f"📦 CATALOG ITEMS GELADEN: {len(items)}")

    return {"items": items}