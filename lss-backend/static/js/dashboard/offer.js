import { getLeadId, getAnswers, setItems, setPrice } from './state.js';
import { loadTrace } from './trace.js';
import { monitorLog } from './monitor.js';

export async function refreshOfferPreview() {
  const leadId = getLeadId();

  if (!leadId) {
    console.warn('Kein Lead ausgewählt');
    return;
  }

  const res = await fetch(`/generate-offer/${leadId}`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      answers: getAnswers()
    })
  });

  if (!res.ok) {
      const err = await res.text();
      console.error('Offer Preview Fehler', err);
      return;
  }

  const data = await res.json();

  setItems(data.items || []);
  setPrice(data.total || 0);

  const itemsBox = document.getElementById('analysisItems');

  itemsBox.innerHTML = '';

  (data.items || []).forEach((i) => {
    const el = document.createElement('div');

    el.innerText = `${i.name} – ${Number(i.price || 0).toFixed(2)} €`;

    itemsBox.appendChild(el);
  });

  document.getElementById('analysisPrice').innerHTML = `<b>Projektpreis:</b> ${Number(data.total || 0).toFixed(2)} €`;

  const btnOffer = document.getElementById('btnOffer');

  if (btnOffer) btnOffer.disabled = false;

  monitorLog(`Angebot berechnet → ${Number(data.total || 0).toFixed(2)} €`);

  await loadTrace();
}

export async function generateOffer() {
  await refreshOfferPreview();
}
