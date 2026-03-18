from fastapi import APIRouter, Request, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import text
import re

from database.session import get_db
from services.keyword_service import generate_keywords


router = APIRouter(prefix="/admin", tags=["Admin"])
templates = Jinja2Templates(directory="templates")


# ---------------------------------------------------
# KEY GENERATOR
# ---------------------------------------------------

def generate_key(name: str) -> str:

    key = name.lower()
    key = key.replace("ä", "ae")
    key = key.replace("ö", "oe")
    key = key.replace("ü", "ue")
    key = key.replace("ß", "ss")

    key = re.sub(r"[^a-z0-9]+", "-", key)
    key = key.strip("-")

    return key


# ---------------------------------------------------
# HELPER: KEYWORD NORMALIZE
# ---------------------------------------------------

def clean_keyword(keyword: str):

    kw = keyword.strip().lower()

    kw = kw.replace(",", "")
    kw = kw.replace(".", "")

    return kw

# ------------------------------
# tester
# ------------------------------

@router.get("/admin/questions")
def admin_questions(db: Session = Depends(get_db)):

    print("DB TEST START")

    test = db.execute(text("SELECT current_database();")).fetchone()
    print("CONNECTED DB:", test)

    test2 = db.execute(text("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_name='project_questions';
    """)).fetchall()

    print("TABLE EXISTS:", test2)

    questions = db.execute(text("""
        SELECT *
        FROM project_questions
        ORDER BY project_key, position
    """)).fetchall()

    return {"questions": [dict(row._mapping) for row in questions]}

# ---------------------------------------------------
# LEISTUNGSKATALOG ANZEIGEN
# ---------------------------------------------------

@router.get("/catalog", response_class=HTMLResponse)
def admin_catalog(request: Request, db: Session = Depends(get_db)):

    items = db.execute(text("""
        SELECT
            i.id,
            i.key,
            i.name,
            i.description,
            COALESCE(p.price_net,0) AS price_net,
            (
                SELECT array_agg(k.keyword ORDER BY k.keyword)
                FROM catalog_keywords k
                WHERE k.catalog_item_id = i.id
            ) AS keywords
        FROM catalog_items i
        LEFT JOIN catalog_prices p
            ON p.catalog_item_id = i.id
           AND p.is_active = true
        ORDER BY i.id
    """)).fetchall()

    return templates.TemplateResponse(
        "admin_catalog.html",
        {
            "request": request,
            "items": items
        }
    )


# ---------------------------------------------------
# NEUE LEISTUNG
# ---------------------------------------------------

@router.post("/catalog/new")
def create_catalog_item(
    name: str = Form(...),
    description: str = Form(""),
    price: float = Form(...),
    db: Session = Depends(get_db)
):

    item_key = generate_key(name)

    existing = db.execute(text("""
        SELECT COUNT(*) AS count
        FROM catalog_items
        WHERE key = :key
    """), {
        "key": item_key
    }).fetchone()

    if existing and existing.count > 0:
        item_key = f"{item_key}-{existing.count + 1}"

    result = db.execute(text("""
        INSERT INTO catalog_items
        (key, name, description)
        VALUES (:key,:name,:description)
        RETURNING id
    """), {
        "key": item_key,
        "name": name,
        "description": description
    })

    item_id = result.fetchone().id

    db.execute(text("""
        INSERT INTO catalog_prices
        (catalog_item_id, price_net, price_list, is_active)
        VALUES (:id,:price,'standard',true)
    """), {
        "id": item_id,
        "price": price
    })

    # automatische Keywords

    keywords = generate_keywords(name, description)

    for kw in keywords:

        kw = clean_keyword(kw)

        if not kw:
            continue

        db.execute(text("""
            INSERT INTO catalog_keywords
            (catalog_item_id, keyword)
            VALUES (:id,:keyword)
            ON CONFLICT DO NOTHING
        """), {
            "id": item_id,
            "keyword": kw
        })

    db.commit()

    return RedirectResponse("/admin/catalog", status_code=303)


# ---------------------------------------------------
# NAME + BESCHREIBUNG ÄNDERN
# ---------------------------------------------------

@router.post("/catalog/update-item")
def update_catalog_item(
    item_id: int = Form(...),
    name: str = Form(...),
    description: str = Form(""),
    db: Session = Depends(get_db)
):

    db.execute(text("""
        UPDATE catalog_items
        SET name = :name,
            description = :description
        WHERE id = :id
    """), {
        "id": item_id,
        "name": name,
        "description": description
    })

    db.commit()

    return RedirectResponse("/admin/catalog", status_code=303)


# ---------------------------------------------------
# PREIS ÄNDERN
# ---------------------------------------------------

@router.post("/catalog/update-price")
def update_price(
    item_id: int = Form(...),
    price: float = Form(...),
    db: Session = Depends(get_db)
):

    updated = db.execute(text("""
        UPDATE catalog_prices
        SET price_net = :price
        WHERE catalog_item_id = :id
        AND is_active = true
    """), {
        "id": item_id,
        "price": price
    })

    if updated.rowcount == 0:

        db.execute(text("""
            INSERT INTO catalog_prices
            (catalog_item_id,price_net,price_list,is_active)
            VALUES (:id,:price,'standard',true)
        """), {
            "id": item_id,
            "price": price
        })

    db.commit()

    return RedirectResponse("/admin/catalog", status_code=303)


# ---------------------------------------------------
# KEYWORD HINZUFÜGEN
# ---------------------------------------------------

@router.post("/catalog/add-keyword")
def add_keyword(
    item_id: int = Form(...),
    keyword: str = Form(...),
    db: Session = Depends(get_db)
):

    kw = clean_keyword(keyword)

    if not kw:
        return RedirectResponse("/admin/catalog", status_code=303)

    exists = db.execute(text("""
        SELECT 1
        FROM catalog_keywords
        WHERE catalog_item_id = :id
        AND keyword = :keyword
        LIMIT 1
    """), {
        "id": item_id,
        "keyword": kw
    }).fetchone()

    if not exists:

        db.execute(text("""
            INSERT INTO catalog_keywords
            (catalog_item_id,keyword)
            VALUES (:id,:keyword)
        """), {
            "id": item_id,
            "keyword": kw
        })

        db.commit()

    return RedirectResponse("/admin/catalog", status_code=303)


# ---------------------------------------------------
# KEYWORD LÖSCHEN
# ---------------------------------------------------

@router.post("/catalog/delete-keyword")
def delete_keyword(
    item_id: int = Form(...),
    keyword: str = Form(...),
    db: Session = Depends(get_db)
):

    db.execute(text("""
        DELETE FROM catalog_keywords
        WHERE catalog_item_id = :id
        AND keyword = :keyword
    """), {
        "id": item_id,
        "keyword": keyword
    })

    db.commit()

    return RedirectResponse("/admin/catalog", status_code=303)


# ---------------------------------------------------
# LEISTUNG LÖSCHEN
# ---------------------------------------------------

@router.post("/catalog/delete")
def delete_item(
    item_id: int = Form(...),
    db: Session = Depends(get_db)
):

    db.execute(text("""
        DELETE FROM catalog_keywords
        WHERE catalog_item_id = :id
    """), {"id": item_id})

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


# ---------------------------------------------------
# KI KEYWORDS
# ---------------------------------------------------

@router.post("/catalog/generate-keywords")
def generate_catalog_keywords(
    item_id: int = Form(...),
    name: str = Form(...),
    description: str = Form(""),
    db: Session = Depends(get_db)
):

    keywords = generate_keywords(name, description)

    for kw in keywords:

        kw = clean_keyword(kw)

        if not kw:
            continue

        exists = db.execute(text("""
            SELECT 1
            FROM catalog_keywords
            WHERE catalog_item_id = :id
            AND keyword = :keyword
            LIMIT 1
        """), {
            "id": item_id,
            "keyword": kw
        }).fetchone()

        if not exists:

            db.execute(text("""
                INSERT INTO catalog_keywords
                (catalog_item_id,keyword)
                VALUES (:id,:keyword)
            """), {
                "id": item_id,
                "keyword": kw
            })

    db.commit()

    return RedirectResponse("/admin/catalog", status_code=303)


# ---------------------------------------------------
# KI PANEL
# ---------------------------------------------------

@router.get("/ai", response_class=HTMLResponse)
def admin_ai_panel(request: Request):

    return templates.TemplateResponse(
        "admin_ai.html",
        {"request": request}
    )


# ---------------------------------------------------
# INTENT TRAINER
# ---------------------------------------------------

@router.get("/intent", response_class=HTMLResponse)
def admin_intent_trainer(request: Request, db: Session = Depends(get_db)):

    examples = db.execute(text("""
        SELECT id, example_text, intent_key
        FROM intent_training
        ORDER BY id DESC
    """)).fetchall()

    return templates.TemplateResponse(
        "admin_intent.html",
        {
            "request": request,
            "examples": examples
        }
    )


@router.post("/intent/add")
def add_intent_example(
    example_text: str = Form(...),
    intent_key: str = Form(...),
    db: Session = Depends(get_db)
):

    db.execute(text("""
        INSERT INTO intent_training
        (example_text,intent_key)
        VALUES (:text,:intent)
    """), {
        "text": example_text,
        "intent": intent_key
    })

    db.commit()

    return RedirectResponse("/admin/intent", status_code=303)


# ---------------------------------------------------
# DASHBOARD
# ---------------------------------------------------

@router.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request):
    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "title": "Dashboard",
            "headline": "Dashboard",
            "subline": "Leads, Pipeline und Vertriebsübersicht"
        }
    )
    
# ---------------------------------------------------
# Questions
# ---------------------------------------------------

@router.get("/questions", response_class=HTMLResponse)
def admin_questions(request: Request, db: Session = Depends(get_db)):

    questions = db.execute(text("""
        SELECT *
        FROM project_questions
        ORDER BY project_key, position
    """)).fetchall()

    return templates.TemplateResponse(
    "admin_questions.html",
    {
        "request": request,
        "questions": questions,
        "title": "Projektfragen",
        "headline": "Projektfragen",
        "subline": "Projektanalyse präzisieren"
    }
)
    
@router.post("/questions/add")
def add_question(
    project_key: str = Form(...),
    industry_key: str = Form("general"),
    question_key: str = Form(...),
    question: str = Form(...),
    explanation: str = Form(""),
    answer_type: str = Form("select"),
    options: str = Form(""),
    position: int = Form(10),
    required: bool = Form(False),
    db: Session = Depends(get_db)
):

    options_json = None

    if options:
        options_json = options.split("|")

    db.execute(text("""
        INSERT INTO project_questions
        (question_key,project_key,industry_key,question,explanation,answer_type,options_json,required,position)
        VALUES
        (:question_key,:project_key,:industry_key,:question,:explanation,:answer_type,:options_json,:required,:position)
    """),{
        "question_key": question_key,
        "project_key": project_key,
        "industry_key": industry_key,
        "question": question,
        "explanation": explanation,
        "answer_type": answer_type,
        "options_json": options_json,
        "required": required,
        "position": position
    })

    db.commit()

    return RedirectResponse("/admin/questions", status_code=303)

@router.post("/questions/delete")
def delete_question(
    id: int = Form(...),
    db: Session = Depends(get_db)
):

    db.execute(text("""
        DELETE FROM project_questions
        WHERE id = :id
    """),{"id":id})

    db.commit()

    return RedirectResponse("/admin/questions", status_code=303)

