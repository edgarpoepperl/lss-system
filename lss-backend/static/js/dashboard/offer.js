import { getLeadId, getAnswers } from './state.js';
import { monitorLog } from './monitor.js';
import { loadLeads } from './leads.js';

// =========================================================
// STATE
// =========================================================

let offerRunning = false;

export function isOfferRunning() {
  return offerRunning;
}

// =========================================================
// UI HELPERS
// =========================================================

function setStatus(text) {
  const el = document.getElementById('offerStatus');
  if (el) el.innerText = text;
}

function setButton(state) {
  const btn = document.getElementById('btnOffer');
  if (!btn) return;

  switch (state) {
    case 'loading':
      btn.disabled = true;
      btn.innerText = 'Berechne...';
      break;

    case 'done':
      btn.disabled = false;
      btn.innerText = 'Angebot neu erstellen';
      break;

    case 'error':
      btn.disabled = false;
      btn.innerText = 'Erneut versuchen';
      break;

    default:
      btn.disabled = false;
      btn.innerText = 'Angebot erstellen';
  }
}

// =========================================================
// GENERATE OFFER
// =========================================================

export async function generateOffer(updatePipeline = true) {
  const leadId = getLeadId();
  const answers = getAnswers();

  if (!leadId) {
    console.warn('❌ Keine Lead-ID');
    return;
  }

  // 👉 verhindert Spam bei Live-Berechnung
  if (offerRunning && !updatePipeline) return;

  offerRunning = true;

  if (updatePipeline) {
    setButton('loading');
    setStatus('Angebot wird erstellt...');
  }

  console.log('💰 OFFER START', leadId, answers);

  try {
    const res = await fetch(`http://127.0.0.1:8000/generate-offer/${leadId}`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ answers })
    });

    if (!res.ok) {
      console.error('❌ OFFER HTTP ERROR:', res.status);

      setButton('error');
      setStatus(`Fehler (${res.status})`);
      monitorLog(`Angebot fehlgeschlagen (${res.status})`);

      return;
    }

    const data = await res.json();

    console.log('✅ OFFER RESULT:', data);

    if (!data || typeof data !== 'object') {
      console.error('❌ UNGÜLTIGES ANGEBOT', data);
      return;
    }

    monitorLog('Angebot berechnet');

    // =====================================================
    // 🔥 PREIS AKTUALISIEREN
    // =====================================================

    const priceEl = document.getElementById('analysisPrice');

    if (priceEl) {
      priceEl.innerHTML = `<b>Projektpreis:</b> ${Number(data.total || 0).toFixed(2)} €`;
    }

    // =====================================================
    // 🔥 ITEMS AKTUALISIEREN
    // =====================================================

    const itemsEl = document.getElementById('analysisItems');

    if (itemsEl) {
      itemsEl.innerHTML = '';

      (data.items || []).forEach((i) => {
        const div = document.createElement('div');
        div.textContent = `${i.name} – ${Number(i.price || 0).toFixed(2)} €`;
        itemsEl.appendChild(div);
      });
    }

    // =====================================================
    // 🔥 PDF LINK
    // =====================================================

    if (data.file) {
      const link = document.getElementById('offerDownload');

      if (link) {
        link.href = data.file;
        link.style.display = 'block';
      }
    }

    // =====================================================
    // 🔥 PIPELINE UPDATE (nur final)
    // =====================================================

    if (updatePipeline) {
      await loadLeads();
      setButton('done');
      setStatus('Angebot fertig');
    }
  } catch (err) {
    console.error('🔥 OFFER EXCEPTION', err);

    setButton('error');
    setStatus('Technischer Fehler');

    monitorLog('Angebot Fehler');
  } finally {
    offerRunning = false;
  }
}

export function updatePriceUI(result) {
  const breakdownEl = document.getElementById('priceBreakdown');
  if (!breakdownEl) return;

  breakdownEl.innerHTML = '';

  result.items.forEach((item, index) => {
    const explanation = result.explanations?.[index]?.explanation || '';
    const benefit = result.explanations?.[index]?.benefit || '';
    const source = result.decision?.[index]?.source || 'system';

    const badge = source === 'user' ? '👤 ausgewählt' : '🧠 empfohlen';

    const row = document.createElement('div');

    row.innerHTML = `
            <div style="margin-bottom:12px;">
                <b>${item.name}</b>: ${item.price} €
                <div style="font-size:11px; color:#999;">
                    ${badge}
                </div>
                <div style="font-size:12px; color:#666;">
                    ${explanation}
                </div>
                <div style="font-size:12px; color:#2a7;">
                    ${benefit}
                </div>
            </div>
        `;

    breakdownEl.appendChild(row);
  });
}
