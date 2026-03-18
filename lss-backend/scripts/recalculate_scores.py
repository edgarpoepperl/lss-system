
from database.session import SessionLocal
from database.models import Lead
from engines.lead_scoring import calculate_score

db = SessionLocal()

leads = db.query(Lead).all()

for lead in leads:

    if not lead.message:
        continue

    new_score = calculate_score(lead.message)

    lead.score = new_score

    print(f"Lead {lead.id}: {new_score}")

db.commit()

print("Scores wurden neu berechnet.")
