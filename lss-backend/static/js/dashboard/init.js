// =========================================================
// GLOBAL STATE
// =========================================================

window._leads = [];
window._activeLead = null;
window._questions = [];
window._answers = {};

// =========================================================
// INIT
// =========================================================

document.addEventListener('DOMContentLoaded', () => {
  console.log('🚀 INIT START');

  loadLeads();

  const closeBtn = document.getElementById('closeModal');
  if (closeBtn) {
    closeBtn.addEventListener('click', closeModal);
  }
});

// =========================================================
// LOAD LEADS
// =========================================================

async function loadLeads() {
  console.log('📡 LOAD LEADS');

  try {
    const res = await fetch('/leads');
    const leads = await res.json();

    window._leads = leads;

    renderLeads(leads);
  } catch (err) {
    console.error('❌ LOAD ERROR:', err);
  }
}

// =========================================================
// RENDER LEADS
// =========================================================

function renderLeads(leads) {
  const container = document.getElementById('leadTableBody');

  if (!container) return;

  container.innerHTML = '';

  leads.forEach((lead) => {
    const row = document.createElement('div');
    row.className = 'lead-row';
    row.dataset.id = lead.id;

    row.innerHTML = `
      <div>•</div>
      <div>${lead.name || '-'}</div>
      <div>${truncate(lead.message)}</div>
      <div>${lead.email || '-'}</div>
      <div>-</div>
    `;

    container.appendChild(row);
  });
}

// =========================================================
// GLOBAL CLICK HANDLER
// =========================================================

document.addEventListener('click', async (e) => {
  // --------------------------------------------------
  // 1. LEAD CLICK
  // --------------------------------------------------

  const row = e.target.closest('.lead-row');

  if (row && row.dataset.id) {
    const id = row.dataset.id;

    const lead = window._leads.find((l) => String(l.id) === id);

    if (lead) {
      openModal(lead);
    }

    return;
  }

  // --------------------------------------------------
  // 2. PREPARE OFFER (FRAGEN LADEN)
  // --------------------------------------------------

  if (e.target.id === 'prepareOfferBtn') {
    const lead = window._activeLead;

    console.log('❓ Fragen laden für:', lead);

    const res = await fetch(`/questions/${lead.id}`);
    const questions = await res.json();

    window._questions = questions;

    renderQuestions(questions);

    return;
  }

  // --------------------------------------------------
  // 3. INPUT ÄNDERUNG → SPEICHERN
  // --------------------------------------------------

  if (e.target.classList.contains('question-input')) {
    const key = e.target.dataset.key;
    const value = e.target.value;

    window._answers[key] = value;

    const lead = window._activeLead;

    // 🔥 direkt speichern
    await fetch(`/questions/answers/${lead.id}`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        question_key: key,
        answer: value
      })
    });

    console.log('💾 Antwort gespeichert:', key, value);
  }

  // --------------------------------------------------
  // 4. ANGEBOT ERSTELLEN
  // --------------------------------------------------

  if (e.target.id === 'createOfferBtn') {
    const lead = window._activeLead;

    console.log('📦 Angebot erstellen mit Antworten:', window._answers);

    try {
      const res = await fetch(`/offers/create/${lead.id}`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          answers: window._answers
        })
      });

      const data = await res.json();

      document.getElementById('offerResult').innerHTML = `
        <div style="padding:10px; background:#e6ffe6;">
          <b>Angebot erstellt</b><br>
          Preis: ${data.price} €
        </div>
      `;
    } catch (err) {
      console.error(err);
    }

    return;
  }
});

// =========================================================
// MODAL
// =========================================================

function openModal(lead) {
  window._activeLead = lead;
  window._answers = {};

  document.getElementById('modalName').textContent = lead.name || '-';
  document.getElementById('modalEmail').textContent = lead.email || '-';
  document.getElementById('modalPhone').textContent = lead.phone || '-';
  document.getElementById('modalMessage').textContent = lead.message || '-';
  document.getElementById('modalScore').textContent = lead.score ?? '-';

  // UI reset
  document.getElementById('questionContainer').innerHTML = '';
  document.getElementById('offerResult').innerHTML = '';

  document.getElementById('leadModal').classList.remove('hidden');
}

function closeModal() {
  document.getElementById('leadModal').classList.add('hidden');
}

// =========================================================
// QUESTIONS RENDER
// =========================================================

function renderQuestions(questions) {
  const container = document.getElementById('questionContainer');

  if (!container) return;

  container.innerHTML = '<h4>Details benötigt:</h4>';

  questions.forEach((q) => {
    const div = document.createElement('div');

    div.innerHTML = `
      <label>${q.question}</label><br>
      <input 
        class="question-input"
        data-key="${q.key}"
        style="width:100%; margin-bottom:10px;" 
      />
    `;

    container.appendChild(div);
  });

  container.innerHTML += `
    <button id="createOfferBtn" style="margin-top:10px;">
      Angebot jetzt erstellen
    </button>
  `;
}

// =========================================================
// HELPER
// =========================================================

function truncate(text, max = 80) {
  if (!text) return '-';
  return text.length > max ? text.substring(0, max) + '...' : text;
}
