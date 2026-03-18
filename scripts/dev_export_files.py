import shutil
import os

FILES = [

"engines/offer_engine.py",
"engines/decision_engine.py",
"engines/project_planner_engine.py",
"engines/semantic_engine.py",

"services/lead_analysis_v2.py",

"api/routes/offers.py",
"api/routes/leads.py",

"static/js/dashboard/wizard.js",
"static/js/dashboard/analysis.js",
"static/js/dashboard/offer.js",
"static/js/dashboard/state.js"

]

DEST = "devmemory/files"

os.makedirs(DEST, exist_ok=True)

for f in FILES:

    if os.path.exists(f):

        target = os.path.join(DEST, os.path.basename(f))

        shutil.copy(f, target)

        print("Exportiert:", f)

print("Dateiexport abgeschlossen")