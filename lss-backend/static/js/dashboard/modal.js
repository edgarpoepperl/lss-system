import { setLeadId, resetWizard, setAnalysis } from './state.js';

// ===================================================
// MODAL ÖFFNEN
// ===================================================

export function openLeadModal(lead) {
  // -------------------------------
  // BUTTON RESET
  // -------------------------------

  const btn = document.getElementById('startAnalysisBtn');

  if (btn) {
    btn.disabled = false;
    btn.innerText = 'Analyse starten';
  }

  // -------------------------------
  // STATUS RESET
  // -------------------------------

  const status = document.getElementById('analysisStatus');

  if (status) {
    status.innerText = 'Status: Noch nicht analysiert';
  }

  // -------------------------------
  // ANALYSE RESET
  // -------------------------------

  setAnalysis(null);

  document.getElementById('analysisProject')?.replaceChildren();
  document.getElementById('analysisModules')?.replaceChildren();
  document.getElementById('analysisItems')?.replaceChildren();
  document.getElementById('analysisPhases')?.replaceChildren();

  const priceEl = document.getElementById('analysisPrice');
  if (priceEl) {
    priceEl.innerHTML = '<b>Projektpreis:</b> 0.00 €';
  }

  const explanationEl = document.getElementById('analysisExplanation');
  if (explanationEl) {
    explanationEl.innerHTML = '';
  }

  // -------------------------------
  // MODAL ANZEIGEN
  // -------------------------------

  const modal = document.getElementById('leadModal');
  if (!modal) return;

  setLeadId(lead.id);
  resetWizard();

  modal.style.display = 'flex';

  const nameEl = document.getElementById('modalName');
  if (nameEl) nameEl.innerText = lead.name || '';

  const metaEl = document.getElementById('modalMeta');
  if (metaEl) {
    metaEl.innerText = `${lead.email || ''} | ${lead.phone || ''} | Score ${lead.score || 0}`;
  }

  const messageEl = document.getElementById('modalMessage');
  if (messageEl) messageEl.innerText = lead.message || '';
}

// ===================================================
// MODAL SCHLIESSEN (NUR EINMAL!)
// ===================================================

export function closeLeadModal() {
  const modal = document.getElementById('leadModal');
  if (modal) modal.style.display = 'none';
}

// ===================================================
// GLOBAL (für HTML onclick)
// ===================================================

window.closeLeadModal = closeLeadModal;
