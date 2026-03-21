import { getAnalysis, setAnswer, getAnswers } from './state.js';
import { monitorLog } from './monitor.js';
import { generateOffer } from './offer.js';

// =========================================================
// STATE
// =========================================================

let questions = [];
let currentIndex = 0;
let debounceTimer = null;

// =========================================================
// INIT
// =========================================================

export function renderQuestions(q) {
  console.log('🧩 renderQuestions INPUT:', q);
  if (!q.key) {
    console.warn('❌ Frage ohne Key', q);
  }
  if (!Array.isArray(q) || q.length === 0) {
    console.warn('❌ Keine gültigen Fragen');
    return;
  }

  questions = q;
  currentIndex = 0;

  renderWizardStep();
}

// =========================================================
// RENDER STEP
// =========================================================

function renderWizardStep() {
  const container =
  document.getElementById('analysisQuestions') ||
  document.getElementById('wizardContainer');

  if (!container) {
    console.warn('❌ Container fehlt');
    return;
  }

  container.innerHTML = '';

  const q = questions[currentIndex];
  if (!q) return;

  const wrapper = document.createElement('div');
  wrapper.className = 'wizard-step';

  const title = document.createElement('div');
  title.className = 'wizard-question';
  title.textContent = q.question || 'Frage';

  const inputWrapper = document.createElement('div');
  inputWrapper.className = 'wizard-input';

  const answers = getAnswers();
  let input;

  // =====================================================
  // INPUT TYPES
  // =====================================================

  if (q.type === 'boolean') {
    input = document.createElement('select');

    [
      { label: 'Ja', value: 'true' },
      { label: 'Nein', value: 'false' }
    ].forEach(opt => {
      const o = document.createElement('option');
      o.value = opt.value;
      o.textContent = opt.label;
      input.appendChild(o);
    });

    if (answers[q.key] !== undefined) {
      input.value = String(answers[q.key]);
    }

  } else if (q.type === 'number') {
    input = document.createElement('input');
    input.type = 'number';
    input.value = answers[q.key] || '';

  } else {
    input = document.createElement('input');
    input.type = 'text';
    input.value = answers[q.key] || '';
  }

  // =====================================================
  // 🔥 STABILE LIVE-BERECHNUNG (DEBOUNCE)
  // =====================================================

  input.addEventListener('input', () => {
    let value = input.value;

    if (q.type === 'number') value = Number(value || 0);
    if (q.type === 'boolean') value = value === 'true';

    setAnswer(q.key, value);

    monitorLog(`Antwort: ${q.key} = ${value}`);

    // 👉 verhindert Dauer-Reload
    clearTimeout(debounceTimer);

    debounceTimer = setTimeout(async () => {
      console.log('💰 Live-Angebot berechnen...');

      try {
        await generateOffer(false); // 🔥 WICHTIG → KEIN Reload
      } catch (e) {
        console.error('❌ Live Fehler', e);
      }
    }, 500);
  });

  inputWrapper.appendChild(input);

  // =====================================================
  // NAVIGATION
  // =====================================================

  const nav = document.createElement('div');
  nav.className = 'wizard-nav';

  const prevBtn = document.createElement('button');
  prevBtn.textContent = 'Zurück';
  prevBtn.disabled = currentIndex === 0;
  prevBtn.onclick = prevQuestion;

  const nextBtn = document.createElement('button');
  nextBtn.textContent =
    currentIndex === questions.length - 1 ? 'Fertig' : 'Weiter';

  nextBtn.onclick = nextQuestion;

  nav.appendChild(prevBtn);
  nav.appendChild(nextBtn);

  // =====================================================
  // APPEND
  // =====================================================

  wrapper.appendChild(title);
  wrapper.appendChild(inputWrapper);
  wrapper.appendChild(nav);

  container.appendChild(wrapper);
}

// =========================================================
// NAVIGATION
// =========================================================

export function nextQuestion() {
  if (currentIndex < questions.length - 1) {
    currentIndex++;
    renderWizardStep();
  } else {
    finishWizard();
  }
}

export function prevQuestion() {
  if (currentIndex > 0) {
    currentIndex--;
    renderWizardStep();
  }
}

// =========================================================
// FINISH
// =========================================================

function finishWizard() {
  const answers = getAnswers();
  const analysis = getAnalysis();

  console.log('✅ WIZARD DONE');
  console.log('ANSWERS:', answers);
  console.log('ANALYSIS:', analysis);

  monitorLog('Wizard abgeschlossen');

  const container = document.getElementById('analysisQuestions');

  if (container) {
    container.innerHTML = `
      <div class="wizard-done">
        <b>Fertig!</b><br>
        Angebot wurde berechnet.
      </div>
    `;
  }

  // 👉 EINMAL final speichern + Pipeline updaten
  generateOffer(true);
}