# EPOSS360 – SYSTEM STATUS

## 1. SYSTEM-IDEE

EPOSS360 ist ein automatisiertes Angebots-System.

Ziel:
Leads automatisch analysieren, strukturierte Rückfragen stellen,
Kontext erzeugen und daraus Angebote generieren.

---

## 2. AKTUELLER FLOW

Lead →
Analyse (lead_analysis_v2) →
Fragen (project_questions DB) →
Antworten speichern →
Kontext →
Angebot (offer_service)

---

## 3. BESTEHENDE MODULE

### Backend
- FastAPI
- PostgreSQL
- SQLAlchemy

### Engines
- decision_engine
- pricing_engine
- offer_engine
- lead_analysis_v2

### Services
- offer_service
- question_engine

---

## 4. DATENBANK (RELEVANT)

### leads
Speichert eingehende Anfragen

### project_questions
Fragen je Projekt (z. B. website)

Felder:
- id
- project_key
- question
- type
- options
- position

### lead_answers
Speichert Antworten je Lead

---

## 5. AKTUELLER STAND

- Leads werden geladen ✔️
- Modal funktioniert ✔️
- Fragen werden geladen ✔️ (DB basiert)
- Antworten werden gespeichert ✔️
- Angebot wird erzeugt ✔️

Problem:
- Analyse erkennt Projekte noch ungenau
- Fragen sind noch nicht dynamisch genug

---

## 6. SYSTEMLOGIK

Wichtig:
NICHT Lead → Angebot

SONDERN:

Lead →
Analyse →
Fragen →
Kontext →
Decision →
Pricing →
Offer

---

## 7. NÄCHSTE SCHRITTE

1. Fragenlogik verbessern (abhängig / dynamisch)
2. Analyse verbessern (Projekt-Erkennung)
3. Antworten in Angebotslogik integrieren
4. Kontext-Builder aufbauen

---

## 8. ZUKUNFT

- Branchenlogik (Motorrad, SEO, Website)
- Adaptive Fragen
- Lernsystem (Feedback + Abschlüsse)
- Automatische Angebotsoptimierung

---

## 9. GRUNDPRINZIP

Das System wird nicht durch KI gut.

Sondern durch:
- Struktur
- Fragen
- Entscheidungslogik