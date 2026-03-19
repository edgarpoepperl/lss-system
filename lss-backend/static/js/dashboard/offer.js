import { getLeadId, getAnswers, setItems, setPrice } from './state.js';
import { loadTrace } from './trace.js';
import { monitorLog } from './monitor.js';

// ===================================================
// OFFER PREVIEW LADEN
// ===================================================

export async function refreshOfferPreview() {
  const leadId = getLeadId();

  if (!leadId) {
    console.warn('Kein Lead ausgewählt');
    monitorLog('Kein Lead ausgewählt');
    return;
  }

  const answers = getAnswers() || {};

  console.log('🚀 OFFER REQUEST', { leadId, answers });

  try {
    const res = await fetch(`/offers/generate/${leadId}`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ answers })
    });

    // ------------------------------------------
    // ERROR HANDLING
    // ------------------------------------------

    if (!res.ok) {
      const errText = await res.text();

      console.error('❌ Offer Preview Fehler:', errText);
      monitorLog(`Offer Fehler (${res.status})`);

      return;
    }

    // ------------------------------------------
    // RESPONSE
    // ------------------------------------------

    const data = await res.json();

    console.log('✅ OFFER RESPONSE', data);

    // ------------------------------------------
    // STATE UPDATE
    // ------------------------------------------

    setItems(data.items || []);
    setPrice(data.total || 0);

    // ------------------------------------------
    // UI UPDATE
    // ------------------------------------------

    updateOfferUI(data);

    // ------------------------------------------
    // BUTTON AKTIVIEREN
    // ------------------------------------------

    const btnOffer = document.getElementById('btnOffer');

    if (btnOffer) {
      const total = Number(data.total || 0);

      btnOffer.disabled = total <= 0;
    }

    monitorLog(`Angebot berechnet → ${Number(data.total || 0).toFixed(2)} €`);

    await loadTrace();
  } catch (err) {
    console.error('🔥 OFFER EXCEPTION', err);
    monitorLog('Technischer Fehler im Angebot');
  }
}

// ===================================================
// UI UPDATE (SAUBER GETRENNT)
// ===================================================

function updateOfferUI(data) {
  const itemsBox = document.getElementById('analysisItems');
  const priceEl = document.getElementById('analysisPrice');

  if (itemsBox) {
    itemsBox.innerHTML = '';

    (data.items || []).forEach((i) => {
      const el = document.createElement('div');

      el.innerText = `${i.name || 'Unbekannt'} – ${Number(i.price || 0).toFixed(2)} €`;

      itemsBox.appendChild(el);
    });
  }

  if (priceEl) {
    priceEl.innerHTML = `<b>Projektpreis:</b> ${Number(data.total || 0).toFixed(2)} €`;
  }
}

// ===================================================
// FINAL OFFER (optional Trigger)
// ===================================================

export async function generateOffer() {
  window.generateOffer = generateOffer;
  const leadId = getLeadId();

  if (!leadId) {
    console.warn('Kein Lead');
    return;
  }

  const answers = getAnswers();

  console.log('📤 GENERATE OFFER FINAL', answers);

  const res = await fetch(`/offers/generate/${leadId}`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      answers: answers
    })
  });

  if (!res.ok) {
    const err = await res.text();
    console.error('❌ FINAL OFFER ERROR', err);
    return;
  }

  const data = await res.json();

  console.log('✅ FINAL OFFER', data);

  monitorLog('Angebot final erstellt');

  // 👉 OPTIONAL: PDF öffnen
  if (data.file) {
    window.open(data.file, '_blank');
  }
}
