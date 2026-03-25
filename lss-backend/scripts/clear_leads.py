from database.session import SessionLocal
from database.models import Lead

db = SessionLocal()

def clear():
    deleted = db.query(Lead).delete()
    db.commit()
    print(f"🧹 {deleted} Leads gelöscht")

if __name__ == "__main__":
    clear()