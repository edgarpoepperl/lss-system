import { setAnswer, setAnswers, getAnswers } from './state.js';

// =========================================================
// RENDER WIZARD
// =========================================================

export function renderQuestions(questions = []) {
  console.log('🧩 renderQuestions INPUT:', questions);

  const container = document.getElementById('wizardContainer');

  if (!container) {
    console.error('❌ wizardContainer fehlt');
    return;
  }

  container.innerHTML = '';

  // =====================================================
  // FRAGEN
  // =====================================================

  questions.forEach((q) => {
    const wrapper = document.createElement('div');
    wrapper.style.marginBottom = '12px';

    const label = document.createElement('div');
    label.innerText = q.question;
    label.style.fontWeight = 'bold';

    wrapper.appendChild(label);

    let input;

    // BOOLEAN → SELECT
    if (q.type === 'boolean') {
      input = document.createElement('select');

      input.innerHTML = `
        <option value="">Bitte wählen</option>
        <option value="yes">Ja</option>
        <option value="no">Nein</option>
      `;

      input.addEventListener('change', (e) => {
        setAnswer(q.key, e.target.value);
        console.log('Antwort:', q.key, e.target.value);
      });
    }

    // NUMBER → INPUT
    else if (q.type === 'number') {
      input = document.createElement('input');
      input.type = 'number';
      input.placeholder = 'z.B. 5';

      input.addEventListener('input', (e) => {
        setAnswer(q.key, e.target.value);
        console.log('Antwort:', q.key, e.target.value);
      });
    }

    // DEFAULT → TEXT
    else {
      input = document.createElement('input');
      input.type = 'text';

      input.addEventListener('input', (e) => {
        setAnswer(q.key, e.target.value);
      });
    }

    input.style.marginTop = '5px';
    input.style.width = '100%';

    wrapper.appendChild(input);
    container.appendChild(wrapper);
  });

  // =====================================================
  // BUTTON (🔥 DAS HAT DIR GEFEHLT)
  // =====================================================

  const btn = document.createElement('button');

  btn.innerText = 'Angebot berechnen';
  btn.className = 'btn-primary';
  btn.style.marginTop = '15px';

  btn.addEventListener('click', async () => {
    const answers = getAnswers();

    console.log('🚀 WIZARD COMPLETE:', answers);

    if (!window.generateOffer) {
      console.error('❌ generateOffer nicht verfügbar');
      return;
    }

    await window.generateOffer();
  });

  container.appendChild(btn);

  console.log('✅ Wizard vollständig gerendert');
}
