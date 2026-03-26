// =========================================================
// GLOBAL STATE
// =========================================================

window._leads = [];
window._activeLead = null;
window._questions = [];

// =========================================================
// INIT
// =========================================================

document.addEventListener('DOMContentLoaded', () => {
  console.log('🚀 INIT START');

  loadLeads();

  const closeBtn = document.getElementById('closeModal');
  if (closeBtn) closeBtn.addEventListener('click', closeModal);
});

// =========================================================
// LOAD LEADS
// =========================================================

async function loadLeads() {
  try {
    console.log("📡 LOAD LEADS");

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

  const row = e.target.closest('.lead-row');

  // -------------------------------
  // LEAD CLICK
  // -------------------------------
  if (row && row.dataset.id) {
    const lead = window._leads.find(l => String(l.id) === row.dataset.id);
    if (lead) openModal(lead);
    return;
  }

  // -------------------------------
  // LOAD QUESTIONS
  // -------------------------------
  if (e.target.id === 'prepareOfferBtn') {
    const lead = window._activeLead;
    if (!lead) return;

    try {
      const res = await fetch(`/questions/${lead.id}`);
      const questions = await res.json();

      window._questions = questions;
      renderQuestions(questions);

    } catch (err) {
      console.error('❌ QUESTION ERROR:', err);
    }

    return;
  }

  // -------------------------------
  // CREATE OFFER
  // -------------------------------
  if (e.target.id === 'createOfferBtn') {
    const lead = window._activeLead;
    if (!lead) return;

    const answers = collectAnswers();

    try {
      const res = await fetch(`/offers/create/${lead.id}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ answers })
      });

      const data = await res.json();
      renderFinalOffer(data);

    } catch (err) {
      console.error('❌ OFFER ERROR:', err);
    }

    return;
  }

  // -------------------------------
  // PDF ERSTELLEN (🔥 FIXED)
  // -------------------------------
  if (e.target.id === 'createPdfBtn') {

    const lead = window._activeLead;
    if (!lead) return;

    const answers = collectAnswers();

    try {
      const res = await fetch(`/offers/pdf/${lead.id}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ answers })
      });

      const data = await res.json();

      document.getElementById('offerResult').innerHTML = `
        <div style="padding:10px; background:#e6ffe6;">
          <b>PDF erstellt</b><br>
          <a href="/${data.pdf}" target="_blank">📄 Öffnen</a>
        </div>
      `;

    } catch (err) {
      console.error('❌ PDF ERROR:', err);
    }

    return;
  }

});

// =========================================================
// LIVE PREVIEW
// =========================================================

document.addEventListener('input', async (e) => {
  if (!e.target.classList.contains('question-input')) return;

  const lead = window._activeLead;
  if (!lead) return;

  const answers = collectAnswers();

  try {
    const res = await fetch(`/pricing/preview/${lead.id}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ answers })
    });

    if (!res.ok) return;

    const data = await res.json();
    updatePreview(data);

  } catch (err) {
    console.warn('⚠️ PREVIEW FAIL:', err);
  }
});

// =========================================================
// ANSWERS
// =========================================================

function collectAnswers() {
  const inputs = document.querySelectorAll('.question-input');
  const answers = {};

  inputs.forEach(input => {
    const key = input.dataset.key;
    const value = input.value.trim();
    if (value) answers[key] = value;
  });

  return answers;
}

// =========================================================
// PREVIEW UI
// =========================================================

function updatePreview(data) {
  const el = document.getElementById('offerPreview');
  if (!el) return;

  const price = data.price || 0;
  const breakdown = data.breakdown || [];
  const explanations = data.explanations || [];

  el.innerHTML = `
    <div style="padding:20px; background:#fff; border-radius:8px;">

      <h3>Ihr individuelles Angebot</h3>

      <div style="font-size:22px; font-weight:bold; color:#2a7f62;">
        Gesamtpreis: ${price} €
      </div>

      <div style="font-size:13px; color:#666; margin-top:8px;">
        Automatisch berechnet – jederzeit anpassbar.
      </div>

      <hr>

      ${breakdown.map(b => `
        <div style="display:flex; justify-content:space-between;">
          <span>${formatItem(b.name)}</span>
          <span>${b.price} €</span>
        </div>
      `).join("")}

      <hr>

      ${explanations.map(e => `
        <div style="margin-bottom:10px;">
          <b>${formatItem(e.name)}</b><br>
          ${e.explanation}<br>
          <i>${e.benefit}</i>
        </div>
      `).join("")}

    </div>
  `;
}

// =========================================================
// FINAL OFFER
// =========================================================

function renderFinalOffer(data) {
  const el = document.getElementById('offerResult');

  el.innerHTML = `
    <div style="padding:12px; background:#e6ffe6;">
      <b>Angebot erstellt</b><br>
      Gesamtpreis: ${data.price ?? 0} €<br><br>
      ${data.offer?.text || ''}
    </div>
  `;
}

// =========================================================
// MODAL
// =========================================================

function openModal(lead) {
  window._activeLead = lead;

  document.getElementById('modalName').textContent = lead.name || '-';
  document.getElementById('modalEmail').textContent = lead.email || '-';
  document.getElementById('modalPhone').textContent = lead.phone || '-';
  document.getElementById('modalMessage').textContent = lead.message || '-';
  document.getElementById('modalScore').textContent = lead.score ?? '-';

  document.getElementById('questionContainer').innerHTML = '';
  document.getElementById('offerPreview').innerHTML = '';
  document.getElementById('offerResult').innerHTML = '';

  document.getElementById('leadModal').classList.remove('hidden');
}

function closeModal() {
  document.getElementById('leadModal').classList.add('hidden');
}

// =========================================================
// QUESTIONS
// =========================================================

function renderQuestions(questions) {
  const container = document.getElementById('questionContainer');
  if (!container) return;

  container.innerHTML = '<h4>Details benötigt:</h4>';

  questions.forEach(q => {
    const div = document.createElement('div');

    div.innerHTML = `
      <label>${q.question}</label><br>
      <input class="question-input" data-key="${q.key}" /><br>
    `;

    container.appendChild(div);
  });

  container.innerHTML += `
    <button id="createOfferBtn">Angebot erstellen</button>
    <button id="createPdfBtn">PDF erstellen</button>
  `;
}

// =========================================================
// HELPER
// =========================================================

function formatItem(key) {
  return key.replace(/_/g, ' ');
}

function truncate(text, max = 80) {
  if (!text) return '-';
  return text.length > max ? text.substring(0, max) + '...' : text;
}