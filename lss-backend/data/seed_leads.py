from sqlalchemy.orm import Session
from database.session import SessionLocal
from database.models import Lead

leads = [
{"name":"Autohaus Becker","email":"info@autohaus-becker.de","phone":"02662 12345","message":"Komplette Marketing Website für unser Autohaus mit SEO und Kampagnen Landingpages","score":95,"status":"analyse"},
{"name":"Elektro Huber","email":"kontakt@elektro-huber.de","phone":"02662 44455","message":"Landingpage für Wärmepumpen Kampagne inklusive Google Ads","score":88,"status":"analyse"},
{"name":"Malerbetrieb Roth","email":"info@maler-roth.de","phone":"02662 334455","message":"Neue Website für unseren Malerbetrieb mit SEO","score":72,"status":"analyse"},
{"name":"Metallbau Schneider","email":"info@metallbau-schneider.de","phone":"02662 998877","message":"SEO Optimierung für unsere Firmenwebsite","score":60,"status":"analyse"},
{"name":"Bäckerei Wagner","email":"info@baeckerei-wagner.de","phone":"02662 554433","message":"Kleine Website für unsere Bäckerei","score":35,"status":"neu"},
{"name":"Fitnessstudio ProFit","email":"kontakt@profit-gym.de","phone":"02662 222111","message":"Website Relaunch plus Mitglieder Landingpage und Social Media Integration","score":90,"status":"angebot"}
]

def run():
    db: Session = SessionLocal()
    for l in leads:
        lead = Lead(
            name=l["name"],
            email=l["email"],
            phone=l["phone"],
            message=l["message"],
            score=l["score"],
            status=l["status"]
        )
        db.add(lead)
    db.commit()
    db.close()
    print("Test-Leads erstellt")

if __name__ == "__main__":
    run()