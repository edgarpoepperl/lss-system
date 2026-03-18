from sqlalchemy import text
from database.connection import engine


def load_compliance(domain_key: str):

    with engine.connect() as conn:

        profile = conn.execute(
            text("""
            SELECT profile_name
            FROM compliance_profiles
            WHERE domain_key = :domain
            LIMIT 1
            """),
            {"domain": domain_key}
        ).fetchone()

        if not profile:
            return {}

        documents = conn.execute(
            text("""
            SELECT document_name, description
            FROM compliance_documents
            WHERE profile_name = :profile
            """),
            {"profile": profile.profile_name}
        ).fetchall()

    docs = []

    for doc in documents:

        docs.append({
            "name": doc.document_name,
            "description": doc.description
        })

    return {
        "profile": profile.profile_name,
        "documents": docs
    }