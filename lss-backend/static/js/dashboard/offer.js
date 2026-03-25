import { getLeadId, getAnswers, setItems, setPrice } from './state.js';
import { monitorLog } from './monitor.js';
import { loadLeads } from './leads.js';

// =========================================================
// STATE
// =========================================================

let offerRunning = false;

// =========================================================
// UI BUTTON
// =========================================================

function setButton(state) {
  const btn = document.getElementById('btnOffer');
  if (!btn) return;

  if (state === 'loading') {
    btn.disabled = true;
    btn.innerText = 'Berechne...';
  } else if (state === 'done') {
    btn.disabled = false;
    btn.innerText = 'Angebot neu erstellen';
  } else if (state === 'error') {
    btn.disabled = false;
    btn.innerText = 'Erneut versuchen';
  } else {
    btn.disabled = false;
    btn.innerText = 'Angebot erstellen';
  }
}

// =========================================================
// NORMALIZE ANSWERS (🔥 HIER PASSIERT DIE MAGIE)
// =========================================================

function normalizeAnswers(raw) {
  return {
    pages: Number(raw.q_2 || raw.pages || 1),
    seo: raw.q_3 === 'yes' || raw.seo === true,
    content: raw.content === true
  };
}

// =========================================================
// MAIN
// =========================================================

export async function generateOffer() {
  const leadId = getLeadId();
  const rawAnswers = getAnswers();

  if (!leadId) {
    console.warn('❌ Keine Lead-ID');
    return;
  }

  if (offerRunning) return;
  offerRunning = true;

  const answers = normalizeAnswers(rawAnswers);

  console.log('🧠 RAW ANSWERS:', rawAnswers);
  console.log('🧠 NORMALIZED:', answers);

  setButton('loading');

  try {
    const res = await fetch(`/generate-offer/${leadId}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ answers })
    });

    if (!res.ok) {
      throw new Error(`HTTP ${res.status}`);
    }

    const data = await res.json();

    console.log('💰 OFFER RESULT:', data);

    // =====================================================
    // STATE
    // =====================================================

    setItems(data.items || []);
    setPrice(data.total || 0);

    // =====================================================
    // UI: PRICE
    // =====================================================

    const priceEl = document.getElementById('analysisPrice');

    if (priceEl) {
      priceEl.innerHTML = `<b>Projektpreis:</b> ${Number(data.total || 0).toFixed(2)} €`;
    }

    // =====================================================
    // UI: ITEMS (BREAKDOWN)
    // =====================================================

    const itemsEl = document.getElementById('analysisItems');

    if (itemsEl) {
      itemsEl.innerHTML = '';

      (data.items || []).forEach((i) => {
        const div = document.createElement('div');

        div.style.marginBottom = '10px';

        div.innerHTML = `
          <b>${i.name}</b><br>
          ${Number(i.base_price || 0).toFixed(2)} € × ${i.quantity || 1}
          = <b>${Number(i.price || 0).toFixed(2)} €</b>
        `;

        itemsEl.appendChild(div);
      });
    }

    // =====================================================
    // UI: EXPLANATION
    // =====================================================

    const explanationEl = document.getElementById('analysisExplanation');

    if (explanationEl) {
      explanationEl.innerHTML = '';

      (data.explanations || []).forEach((e) => {
        const div = document.createElement('div');
        div.style.marginBottom = '8px';
        div.textContent = e;
        explanationEl.appendChild(div);
      });
    }

    // =====================================================
    // UI: PACKAGES
    // =====================================================

    const packagesEl = document.getElementById('analysisPackages');

    if (packagesEl) {
      packagesEl.innerHTML = '';

      (data.packages || []).forEach((p) => {
        const div = document.createElement('div');

        div.style.border = '1px solid #ddd';
        div.style.padding = '10px';
        div.style.marginBottom = '10px';

        div.innerHTML = `
          <b>${p.name}</b><br>
          ${Number(p.price || 0).toFixed(2)} €
        `;

        packagesEl.appendChild(div);
      });
    }

    monitorLog('Angebot berechnet');

    await loadLeads();

    setButton('done');
  } catch (err) {
    console.error('❌ OFFER ERROR:', err);
    setButton('error');
  } finally {
    offerRunning = false;
  }
}
