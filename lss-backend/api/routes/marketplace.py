import json
from fastapi import APIRouter
from pydantic import BaseModel
from sqlalchemy import text

from database.connection import engine
from services.offer_service import generate_offer

router = APIRouter(prefix="/marketplace", tags=["Marketplace"])


class MarketplaceRequest(BaseModel):

    title: str
    description: str
    domain_key: str


@router.post("/create-project")
def create_project(data: MarketplaceRequest):

    project_data = build_offer(
        message=data.description,
        answers={},
        db=db
    )

    project_json = json.dumps(project_data)

    with engine.connect() as conn:

        result = conn.execute(
            text("""
            INSERT INTO marketplace_projects
            (title, description, domain_key, project_data)
            VALUES (:title, :description, :domain, :project)
            RETURNING id
            """),
            {
                "title": data.title,
                "description": data.description,
                "domain": data.domain_key,
                "project": project_json
            }
        )

    project_id = result.fetchone().id

    project_id = result.fetchone().id

    return {
        "project_id": project_id,
        "status": "created"
    }


@router.get("/projects")
def list_projects():

    with engine.connect() as conn:

        result = conn.execute(
            text("""
            SELECT id, title, domain_key, status
            FROM marketplace_projects
            WHERE status='open'
            """)
        )

        rows = result.fetchall()

    return rows


@router.post("/accept-project")
def accept_project(project_id: int, contractor_id: int):

    with engine.connect() as conn:

        conn.execute(
            text("""
            INSERT INTO project_assignments
            (project_id, contractor_id)
            VALUES (:p, :c)
            """),
            {"p": project_id, "c": contractor_id}
        )

        conn.execute(
            text("""
            UPDATE marketplace_projects
            SET status='assigned'
            WHERE id=:p
            """),
            {"p": project_id}
        )

    return {"status": "assigned"}
