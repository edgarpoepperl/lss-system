import {
  getWizardQuestions,
  setWizardQuestions,
  getWizardIndex,
  setWizardIndex,
  setAnswer,
  getProject
} from './state.js';

import { startAnalysis } from './analysis.js';
import { refreshOfferPreview } from './offer.js';
import { monitorLog } from "./monitor.js";
/* --------------------------------------------------
WIZARD START
-------------------------------------------------- */

export function renderQuestions(questions) {
  const project = getProject();

  if (!project) {
    console.warn('Wizard blockiert – keine Analyse vorhanden');
    monitorLog(`Wizard Antwort → ${q.key}: ${value}`);
    return;
  }

  setWizardQuestions(questions || []);
  setWizardIndex(0);

  renderWizardStep();
}

/* --------------------------------------------------
STEP RENDER
-------------------------------------------------- */

export function renderWizardStep() {
  const wizardQuestions = getWizardQuestions();
  const wizardIndex = getWizardIndex();

  if (!wizardQuestions.length) {
    console.warn('Keine Wizardfragen vorhanden');
    monitorLog(`Wizard Antwort → ${q.key}: ${value}`);
    return;
  }

  const q = wizardQuestions[wizardIndex];
  const box = document.getElementById('analysisQuestions');

  if (!box) {
    console.warn('analysisQuestions Container fehlt');
    monitorLog(`Wizard Antwort → ${q.key}: ${value}`);
    return;
  }

  let field = '';

  if (q.type === 'select') {
    field = `
<select id="answerField">
${(q.options || []).map((o) => `<option value="${o}">${o}</option>`).join('')}
</select>
`;
  } else if (q.type === 'radio') {
    field = (q.options || [])
      .map(
        (o) => `
<label>
<input type="radio" name="answerField" value="${o}">
${o}
</label>
`
      )
      .join('');
  } else {
    field = `<input type="text" id="answerField">`;
  }

  box.innerHTML = `

<div class="wizard-progress">
Frage ${wizardIndex + 1} von ${wizardQuestions.length}
</div>

<div class="question-row">

<div class="question-title">
${q.question || ''}
</div>

<div class="question-explanation">
${q.explanation || ''}
</div>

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

  const btnPrev = document.getElementById('wizardPrev');
  const btnNext = document.getElementById('wizardNext');

  if (btnPrev) btnPrev.onclick = prevQuestion;
  if (btnNext) btnNext.onclick = nextQuestion;
}

/* --------------------------------------------------
NEXT QUESTION
-------------------------------------------------- */

export async function nextQuestion() {
  const wizardQuestions = getWizardQuestions();
  const wizardIndex = getWizardIndex();

  const q = wizardQuestions[wizardIndex];

  let value = null;

  const field = document.getElementById('answerField');
  if (field) value = field.value;

  const radio = document.querySelector('input[name="answerField"]:checked');
  if (radio) value = radio.value;

  if (q?.key) {
    setAnswer(q.key, value);
  }

  if (wizardIndex < wizardQuestions.length - 1) {
    setWizardIndex(wizardIndex + 1);
    renderWizardStep();
  } else {
    await finishWizard();
  }
}

/* --------------------------------------------------
PREVIOUS QUESTION
-------------------------------------------------- */

export function prevQuestion() {
  const wizardIndex = getWizardIndex();

  if (wizardIndex > 0) {
    setWizardIndex(wizardIndex - 1);
    renderWizardStep();
  }
}

/* --------------------------------------------------
FINISH WIZARD
-------------------------------------------------- */

export async function finishWizard() {
  let project = getProject();

  // falls Analyse noch nicht existiert → automatisch starten
  if (!project) {
    console.log('Keine Analyse vorhanden → starte Analyse');

    await startAnalysis();
  }

  // danach Angebot neu berechnen
  await refreshOfferPreview();
}
