EPOSS360 – Systemarchitektur
1. Grundidee des Systems

EPOSS360 ist ein KI-gestütztes Vertriebs- und Angebots-System.

Das System verarbeitet eingehende Leads automatisch und wandelt diese in strukturierte Projekte um.

Der Kernprozess ist:

Lead → Analyse → Projekt → Aufwand → Angebot → Pipeline

Das System unterstützt Vertrieb, Planung und Angebotserstellung.

2. Hauptsystemfluss

Der zentrale Ablauf im System ist:

Lead wird erfasst
↓
KI analysiert den Leadtext
↓
Projektart wird erkannt
↓
Passende Leistungen werden gefunden
↓
Projektstruktur wird erzeugt
↓
Aufwand und Rollen werden berechnet
↓
Kapazität wird geprüft
↓
Projektzeitplan wird erstellt
↓
Angebot wird generiert
↓
PDF Angebot wird erstellt
↓
Pipeline wird aktualisiert
3. Backend Architektur

Das Backend basiert auf FastAPI und ist in mehrere Systembereiche aufgeteilt.

api/
core/
database/
engines/
services/
schemas/
templates/
static/

Jeder Bereich hat eine klar definierte Aufgabe.

4. API Layer

Ordner:

api/routes

Dieser Layer stellt die REST API bereit.

Hier werden Requests verarbeitet und an Engines oder Services weitergeleitet.

Wichtige Routen
leads.py
ai.py
admin.py
dashboard.py
pdf.py
industry.py
marketplace.py

Beispielfluss:

POST /analyze-lead/{id}
↓
ai.py
↓
Offer Engine
5. Core Layer

Ordner:

core/

Der Core enthält systemweite Infrastruktur.

Beispiele:

config.py
auth.py
security.py
logging.py

Aufgaben:

Konfiguration

Authentifizierung

Sicherheit

Logging

6. Database Layer

Ordner:

database/

Dieser Bereich enthält alles für Datenbankzugriffe.

Dateien
connection.py
session.py
models.py
Aufgaben

DB Verbindung

SQLAlchemy Models

Session Management

7. Engines (KI und Logik)

Ordner:

engines/

Engines enthalten die intelligente Systemlogik.

Sie analysieren Daten und treffen Entscheidungen.

Intent Engine
intent_engine.py

Aufgabe:

Erkennung der Projektart aus Leadtext.

Beispiel:

"Wir brauchen eine neue Website"
→ intent: webdesign
Matching Engine
matching_engine.py

Aufgabe:

Passende Leistungen zum Projekt finden.

Beispiel:

Intent: webdesign
→ Website Basis
→ SEO Setup
→ Hosting
Intelligence Engine
intelligence_engine.py

Aufgabe:

Leadanalyse.

Extrahiert:

Projekt
Scope
Module
Risiken
Fragen
Offer Engine
offer_engine.py

Zentrale Angebotslogik.

Aufgaben:

Leistungen laden
Projektstruktur bestimmen
Aufwand berechnen
Rollenkosten berechnen
Kapazität prüfen
Projektzeitplan erzeugen
Angebotstext erstellen

Hauptfunktion:

build_offer_v2(message)
Timeline Engine
timeline_engine.py

Aufgabe:

Erstellung des Projektzeitplans.

Beispiel:

Analyse
Konzeption
Design
Entwicklung
Launch
8. Services (Infrastruktur)

Ordner:

services/

Services stellen externe Funktionen bereit.

Sie enthalten keine Projektlogik.

Beispiele
pdf_service.py
email_service.py
keyword_service.py
ai_service.py
project_pdf_service.py
PDF Service

Erzeugt Angebots-PDFs.

Email Service

Versendet Angebote oder Followups.

Keyword Service

Generiert Keywords für Leistungen.

AI Service

Kommunikation mit externen KI-Systemen.

9. Frontend

Das Frontend basiert aktuell auf Server Side Templates.

Ordner:

templates/

Beispiele:

dashboard_saas.html
admin_catalog.html
admin_ai.html
lead-form.html

CSS befindet sich in:

static/css/style.css
10. Dashboard

Das Dashboard zeigt die Vertriebs-Pipeline.

Kanban Pipeline:

Neu
Analyse
Angebot
Gesendet
Gewonnen
Verloren

Leads werden geladen über:

GET /leads

Statusänderung erfolgt über:

PATCH /leads/{id}/status
11. Angebotsprozess

Der Angebotsprozess läuft intern so:

Lead Nachricht
↓
analyze_lead()
↓
detect_intent()
↓
detect_services()
↓
Projektstruktur
↓
Aufwandsschätzung
↓
Rollenkosten
↓
Kapazitätsplanung
↓
Projektzeitplan
↓
Offer Text
↓
PDF Angebot
12. Zukunft des Systems

Die nächsten Entwicklungsschritte sind:

Projektklassifikation

Automatische Erkennung von:

Projektart
Budgetklasse
Komplexität
KI Projektplanung

Automatische Generierung von:

Projektphasen
Aufgaben
Aufwand
Zeitplan
Automatisierte Angebote
Lead
↓
Analyse
↓
Projekt
↓
Preis
↓
PDF Angebot
↓
Email Versand
13. Systemziel

EPOSS360 entwickelt sich zu einem:

KI-gestützten Vertriebs- und Angebots-System

Das System unterstützt Unternehmen dabei:

Leads zu analysieren

Projekte zu planen

Angebote automatisch zu erstellen

Vertriebsprozesse zu steuern