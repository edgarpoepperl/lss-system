# =========================================================
# CSV UPLOAD ROUTE
# =========================================================

from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
import csv
import io

from sqlalchemy.orm import Session
from database.session import get_db
from database.models import CatalogItem

router = APIRouter()


# =========================================================
# UPLOAD CSV
# =========================================================

@router.post("/upload/catalog")
async def upload_catalog(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Nur CSV erlaubt")

    content = await file.read()
    decoded = content.decode("utf-8")

    reader = csv.DictReader(io.StringIO(decoded))

    inserted = 0

    for row in reader:

        item = CatalogItem(
            key=row.get("key"),
            name=row.get("name"),
            category=row.get("category"),
            description=row.get("description"),
            base_price=float(row.get("base_price") or 0),
            unit=row.get("unit") or "projekt"
        )

        db.add(item)
        inserted += 1

    db.commit()

    return {
        "success": True,
        "inserted": inserted
    }