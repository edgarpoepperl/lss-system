import sys
import os

# 👉 wichtig für Imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from database.session import SessionLocal
from database.models import Lead
from datetime import datetime

from services.lead_analysis_v2 import analyze_lead_v2
from engines.lead_scoring import calculate_score

import random

db = SessionLocal()

# --------------------------------------------------
# TESTDATEN
# --------------------------------------------------

messages = [
    "Ich brauche eine Website",
    "Neue Website mit SEO",
    "Website für mein Unternehmen",
    "Landingpage für Kampagne",
    "SEO Optimierung für bestehende Seite",
    "Google Ranking verbessern",
    "Kompletter Relaunch meiner Website",
    "Website + Content + SEO",
    "Online Marketing Unterstützung",
    "Ich brauche mehr Kunden über Google",
]

names = [
    "Max Mustermann",
    "Anna Schmidt",
    "Peter Müller",
    "Laura Becker",
    "Jonas Weber",
    "Sophie Wagner",
    "Thomas Fischer",
    "Julia Hoffmann",
    "Daniel Koch",
    "Lisa Bauer",
]


# --------------------------------------------------
# GENERATOR
# --------------------------------------------------

def create_leads(n=30):

    for i in range(n):

        message = random.choice(messages)
        name = random.choice(names)

        # --------------------------------------------------
        # 1. ANALYSE (🔥 VOR LEAD!)
        # --------------------------------------------------

        try:
            analysis = analyze_lead_v2(message, db=db, lead_id=None) or {}
        except Exception as e:
            print("⚠️ ANALYSE ERROR:", e)
            analysis = {}

        # --------------------------------------------------
        # 2. SCORE
        # --------------------------------------------------

        try:
            score = calculate_score(
                message=message,
                analysis=analysis
            )
        except Exception as e:
            print("⚠️ SCORE ERROR:", e)
            score = 0

        # --------------------------------------------------
        # 3. LEAD ERSTELLEN
        # --------------------------------------------------

        lead = Lead(
            name=name,
            email=f"user{i}@example.com",
            phone="0123456789",
            message=message,
            status="new",  # 👉 wichtig: kein Chaos mehr
            created_at=datetime.utcnow(),
            analysis=analysis,
            score=score
        )

        db.add(lead)

        print(f"➕ Lead {i+1}: {name} | Score: {score}")

    db.commit()

    print(f"\n✅ {n} Leads erfolgreich erstellt")


# --------------------------------------------------
# MAIN
# --------------------------------------------------

if __name__ == "__main__":
    create_leads(50)