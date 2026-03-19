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
// START
// ===================================================

export function renderQuestions(questions) {
  const project = getProject();

  if (!project) {
    console.warn('Keine Analyse vorhanden');
    return;
  }

  // 🔥 KEYS FIXEN (entscheidend!)
  const fixed = (questions || []).map((q) => {
    if (!q.key) {
      if (q.question?.includes('Website')) q.key = 'website';
      else if (q.question?.includes('SEO')) q.key = 'seo';
      else if (q.question?.includes('Seiten')) q.key = 'pages';
      else q.key = String(q.id);
    }
    return q;
  });

  setWizardQuestions(fixed);
  setWizardIndex(0);

  renderWizardStep();
}

// ===================================================
// RENDER STEP
// ===================================================

export function renderWizardStep() {
  const questions = getWizardQuestions();
  const index = getWizardIndex();

  if (!questions.length) return;

  const q = questions[index];
  const box = document.getElementById('analysisQuestions');

  if (!box) return;

  let field = '';

  // BOOLEAN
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

  // SELECT
  else if (q.type === 'select') {
    field = `
      <select id="answerField">
        ${(q.options || []).map((o) => `<option value="${o}">${o}</option>`).join('')}
      </select>
    `;
  }

  // NUMBER
  else if (q.type === 'number') {
    field = `<input type="number" id="answerField" />`;
  }

  // TEXT
  else {
    field = `<input type="text" id="answerField" />`;
  }

  // RENDER
  box.innerHTML = `
    <div class="wizard-progress">
      Frage ${index + 1} von ${questions.length}
    </div>

    <div class="question-row">
      <div class="question-title">${q.question || ''}</div>
      ${q.explanation ? `<div class="question-explanation">${q.explanation}</div>` : ''}
      <div class="question-field">${field}</div>
    </div>

    <div class="wizard-actions">
      <button id="wizardPrev" ${index === 0 ? 'disabled' : ''}>Zurück</button>
      <button id="wizardNext">
        ${index === questions.length - 1 ? 'Fertig' : 'Weiter'}
      </button>
    </div>
  `;

  // NAV EVENTS
  document.getElementById('wizardPrev')?.addEventListener('click', prevQuestion);
  document.getElementById('wizardNext')?.addEventListener('click', nextQuestion);

  // 🔥 LIVE EVENTS
  attachLiveEvents(q);
}

// ===================================================
// LIVE UPDATE
// ===================================================

let debounceTimer = null;

function attachLiveEvents(q) {
  if (!q) return;

  const key = q.key;

  // INPUT / SELECT
  const field = document.getElementById('answerField');

  if (field) {
    field.addEventListener('input', (e) => {
      liveUpdate(key, e.target.value);
    });

    field.addEventListener('change', (e) => {
      liveUpdate(key, e.target.value);
    });
  }

  // RADIO
  const radios = document.querySelectorAll('input[name="answerField"]');

  radios.forEach((r) => {
    r.addEventListener('change', () => {
      liveUpdate(key, r.value);
    });
  });
}

function liveUpdate(key, value) {
  if (!key) return;

  console.log('⚡ LIVE UPDATE', key, value);

  setAnswer(key, value);

  clearTimeout(debounceTimer);

  debounceTimer = setTimeout(() => {
    refreshOfferPreview();
  }, 300);

  monitorLog(`Live: ${key} → ${value}`);
}

// ===================================================
// NEXT
// ===================================================

export async function nextQuestion() {
  const questions = getWizardQuestions();
  const index = getWizardIndex();
  const q = questions[index];

  const key = q.key;

  let value = null;

  const field = document.getElementById('answerField');
  if (field) value = field.value;

  const radio = document.querySelector('input[name="answerField"]:checked');
  if (radio) value = radio.value;

  if (key) {
    setAnswer(key, value);
    await refreshOfferPreview();
  }

  if (index < questions.length - 1) {
    setWizardIndex(index + 1);
    renderWizardStep();
  } else {
    await finishWizard();
  }
}

// ===================================================
// PREV
// ===================================================

export function prevQuestion() {
  const index = getWizardIndex();

  if (index > 0) {
    setWizardIndex(index - 1);
    renderWizardStep();
  }
}

// ===================================================
// FINISH
// ===================================================

export async function finishWizard() {
  const project = getProject();

  if (!project) return;

  monitorLog('Wizard abgeschlossen');

  await refreshOfferPreview();
}
