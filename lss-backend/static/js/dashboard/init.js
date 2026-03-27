// =========================================================
// GLOBAL STATE
// =========================================================
document.removeEventListener('input', handleInput);
document.addEventListener('input', handleInput);

const state = {
  leads: [],
  activeLead: null,
  questions: []
};

// =========================================================
// INIT
// =========================================================

document.addEventListener('DOMContentLoaded', () => {
  console.log('🚀 INIT START');

  loadLeads();
  bindGlobalEvents();
});

// =========================================================
// GLOBAL EVENTS (ZENTRAL!)
// =========================================================

function bindGlobalEvents() {
  document.addEventListener('click', handleClick);
  document.addEventListener('input', handleInput);
}

// =========================================================
// CLICK HANDLER (ROBUST)
// =========================================================

async function handleClick(e) {
  const target = e.target;

  // DEBUG
  // console.log('CLICK:', target);

  // =============================
  // MODAL CLOSE
  // =============================
  if (target.closest('#closeModal')) {
    closeModal();
    return;
  }

  // =============================
  // LEAD CLICK
  // =============================
  const row = target.closest('.lead-row');
  if (row && row.dataset.id) {
    const lead = state.leads.find((l) => String(l.id) === row.dataset.id);
    if (lead) openModal(lead);
    return;
  }

  // =============================
  // LOAD QUESTIONS
  // =============================
  if (target.closest('#prepareOfferBtn')) {
    await loadQuestions();
    return;
  }

  // =============================
  // CREATE OFFER
  // =============================
  if (target.closest('.btn-create-offer')) {
    await createOffer();
    return;
  }

  // =============================
  // CREATE PDF
  // =============================
  if (target.closest('.btn-create-pdf')) {
    await createPDF();
    return;
  }

  // =============================
  // SAVE ITEM (ADMIN)
  // =============================
  const saveBtn = target.closest('.save-item');
  if (saveBtn) {
    await saveCatalogItem(saveBtn);
    return;
  }
}

// =========================================================
// INPUT HANDLER (LIVE PREVIEW)
// =========================================================

let previewTimeout;

function handleInput(e) {
  if (!e.target.classList.contains('question-input')) return;

  clearTimeout(previewTimeout);

  previewTimeout = setTimeout(runPreview, 400);
}

// =========================================================
// LOAD LEADS
// =========================================================

async function loadLeads() {
  try {
    const res = await fetch('/leads');
    const leads = await res.json();

    state.leads = leads;
    renderLeads(leads);

    console.log('✅ Leads geladen:', leads.length);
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
      <div>${lead.status || '-'}</div>
    `;

    container.appendChild(row);
  });
}

// =========================================================
// MODAL
// =========================================================

function openModal(lead) {
  state.activeLead = lead;

  document.getElementById('modalName').textContent = lead.name || '-';
  document.getElementById('modalEmail').textContent = lead.email || '-';
  document.getElementById('modalPhone').textContent = lead.phone || '-';
  document.getElementById('modalMessage').textContent = lead.message || '-';
  document.getElementById('modalScore').textContent = lead.score ?? '-';

  clearModal();

  document.getElementById('leadModal').classList.remove('hidden');
}

function closeModal() {
  document.getElementById('leadModal').classList.add('hidden');
}

function clearModal() {
  document.getElementById('questionContainer').innerHTML = '';
  document.getElementById('offerPreview').innerHTML = '';
  document.getElementById('offerResult').innerHTML = '';
}

// =========================================================
// QUESTIONS
// =========================================================

async function loadQuestions() {
  const lead = state.activeLead;
  if (!lead) return;

  try {
    const res = await fetch(`/questions/${lead.id}`);
    const questions = await res.json();

    state.questions = questions;
    renderQuestions(questions);
  } catch (err) {
    console.error('❌ QUESTION ERROR:', err);
  }
}

function renderQuestions(questions) {
  const container = document.getElementById('questionContainer');
  if (!container) return;

  container.innerHTML = '<h4>Details benötigt:</h4>';

  questions.forEach((q) => {
    const div = document.createElement('div');

    div.innerHTML = `
      <label>${q.question}</label><br>
      <input class="question-input" data-key="${q.key}" /><br>
    `;

    container.appendChild(div);
  });

  container.innerHTML += `
    <button class="btn-create-offer">Angebot erstellen</button>
    <button class="btn-create-pdf">PDF erstellen</button>
  `;
}

// =========================================================
// OFFER
// =========================================================

async function createOffer() {
  const lead = state.activeLead;
  if (!lead) return;

  const answers = collectAnswers();

  console.log('🔥 OFFER START');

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
}

// =========================================================
// PDF
// =========================================================

async function createPDF() {
  const lead = state.activeLead;
  if (!lead) return;

  const answers = collectAnswers();

  console.log('🔥 PDF START');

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
}

// =========================================================
// PREVIEW
// =========================================================

async function runPreview() {
  const lead = state.activeLead;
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
}

// =========================================================
// ANSWERS
// =========================================================

function collectAnswers() {
  const inputs = document.querySelectorAll('.question-input');
  const answers = {};

  inputs.forEach((input) => {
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

  const breakdown = data.breakdown || [];

  el.innerHTML = `
    <div style="padding:20px; background:#fff; border-radius:8px;">
      <h3>Ihr individuelles Angebot</h3>

      ${breakdown
        .map(
          (b) => `
        <div style="display:flex; justify-content:space-between;">
          <span>${formatItem(b.name)}</span>
          <span>${b.price} €</span>
        </div>
      `
        )
        .join('')}

      <hr>
      <b>Gesamt: ${data.price || 0} €</b>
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
      Gesamtpreis: ${data.total ?? data.price ?? 0} €<br><br>
      ${data.text || ''}
    </div>
  `;
}

// =========================================================
// ADMIN SAVE
// =========================================================

async function saveCatalogItem(btn) {
  const id = btn.dataset.id;
  const inputs = document.querySelectorAll(`[data-id="${id}"][data-field]`);

  const formData = new FormData();
  formData.append('id', id);

  inputs.forEach((input) => {
    const field = input.dataset.field;
    if (!field) return;

    formData.append(field, input.value);
  });

  try {
    const res = await fetch('/admin/catalog/update-item', {
      method: 'POST',
      body: formData
    });

    if (!res.ok) throw new Error();

    btn.innerText = '✅';

    setTimeout(() => {
      btn.innerText = '💾';
    }, 1000);
  } catch (err) {
    console.error('❌ SAVE ERROR:', err);
    alert('Speichern fehlgeschlagen');
  }
}

// =========================================================
// HELPERS
// =========================================================

function formatItem(key) {
  return key ? key.replace(/_/g, ' ') : '';
}

function truncate(text, max = 80) {
  if (!text) return '-';
  return text.length > max ? text.substring(0, max) + '...' : text;
}
