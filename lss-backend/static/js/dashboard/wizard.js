import {
  getWizardQuestions,
  setWizardQuestions,
  getWizardIndex,
  setWizardIndex,
  setAnswer,
  getProject
} from './state.js';

import { refreshOfferPreview } from './offer.js';
import { monitorLog } from './monitor.js';

// ===================================================
// WIZARD START
// ===================================================

export function renderQuestions(questions) {
  const project = getProject();

  if (!project) {
    console.warn('Wizard blockiert – keine Analyse vorhanden');
    return;
  }

  setWizardQuestions(questions || []);
  setWizardIndex(0);

  renderWizardStep();
}

// ===================================================
// STEP RENDER
// ===================================================

export function renderWizardStep() {
  const wizardQuestions = getWizardQuestions();
  const wizardIndex = getWizardIndex();

  if (!wizardQuestions.length) {
    console.warn('Keine Wizardfragen vorhanden');
    return;
  }

  const q = wizardQuestions[wizardIndex];

  const box = document.getElementById('analysisQuestions');

  if (!box) {
    console.warn('analysisQuestions Container fehlt');
    return;
  }

  let field = '';

  // ------------------------------------------
  // BOOLEAN → RADIO JA/NEIN
  // ------------------------------------------

  if (q.type === 'boolean') {
    field = `
      <label>
        <input type="radio" name="answerField" value="Ja"> Ja
      </label>
      <label style="margin-left:10px;">
        <input type="radio" name="answerField" value="Nein"> Nein
      </label>
    `;
  }

  // ------------------------------------------
  // SELECT
  // ------------------------------------------
  else if (q.type === 'select') {
    field = `
      <select id="answerField">
        ${(q.options || []).map((o) => `<option value="${o}">${o}</option>`).join('')}
      </select>
    `;
  }

  // ------------------------------------------
  // NUMBER
  // ------------------------------------------
  else if (q.type === 'number') {
    field = `<input type="number" id="answerField">`;
  }

  // ------------------------------------------
  // DEFAULT → TEXT
  // ------------------------------------------
  else {
    field = `<input type="text" id="answerField">`;
  }

  // ------------------------------------------
  // RENDER
  // ------------------------------------------

  box.innerHTML = `

    <div class="wizard-progress">
      Frage ${wizardIndex + 1} von ${wizardQuestions.length}
    </div>

    <div class="question-row">

      <div class="question-title">
        ${q.question || ''}
      </div>

      ${
        q.explanation
          ? `
        <div class="question-explanation">
          ${q.explanation}
        </div>
      `
          : ''
      }

      <div class="question-field">
        ${field}
      </div>

    </div>

    <div class="wizard-actions">

      <button id="wizardPrev" ${wizardIndex === 0 ? 'disabled' : ''}>
        Zurück
      </button>

      <button id="wizardNext">
        ${wizardIndex === wizardQuestions.length - 1 ? 'Fertig' : 'Weiter'}
      </button>

    </div>

  `;

  // ------------------------------------------
  // EVENTS
  // ------------------------------------------

  document.getElementById('wizardPrev')?.addEventListener('click', prevQuestion);
  document.getElementById('wizardNext')?.addEventListener('click', nextQuestion);
}

// ===================================================
// NEXT QUESTION
// ===================================================

export async function nextQuestion() {
  const wizardQuestions = getWizardQuestions();
  const wizardIndex = getWizardIndex();

  const q = wizardQuestions[wizardIndex];

  let value = null;

  // TEXT / SELECT / NUMBER
  const field = document.getElementById('answerField');
  if (field) {
    value = field.value;
  }

  // RADIO überschreibt ggf.
  const radio = document.querySelector('input[name="answerField"]:checked');
  if (radio) {
    value = radio.value;
  }

  // speichern
  if (q?.key) {
    setAnswer(q.key, value);
    monitorLog(`Antwort: ${q.key} → ${value}`);
  }

  // nächste Frage
  if (wizardIndex < wizardQuestions.length - 1) {
    setWizardIndex(wizardIndex + 1);
    renderWizardStep();
  }

  // fertig
  else {
    await finishWizard();
  }
}

// ===================================================
// PREVIOUS QUESTION
// ===================================================

export function prevQuestion() {
  const wizardIndex = getWizardIndex();

  if (wizardIndex > 0) {
    setWizardIndex(wizardIndex - 1);
    renderWizardStep();
  }
}

// ===================================================
// FINISH WIZARD
// ===================================================

export async function finishWizard() {
  const project = getProject();

  if (!project) {
    console.warn('Kein Projekt vorhanden – Wizard beendet');
    return;
  }

  monitorLog('Wizard abgeschlossen');

  await refreshOfferPreview();
}
