import { loadLeads } from './leads.js';
import { initDropzones } from './dragdrop.js';
import { startAnalysis } from './analysis.js';
import { generateOffer } from './offer.js';
import { closeLeadModal, openLeadModal } from './modal.js';

// =========================================================
// INIT DASHBOARD
// =========================================================

export async function initDashboard() {
  console.log('🔥 INIT DASHBOARD');

  // --------------------------------------------------
  // GLOBAL FUNCTIONS (für HTML Zugriff)
  // --------------------------------------------------

  window.openLeadModal = openLeadModal;
  window.closeLeadModal = closeLeadModal;

  // --------------------------------------------------
  // DRAG & DROP
  // --------------------------------------------------

  initDropzones();

  // --------------------------------------------------
  // LEADS LADEN
  // --------------------------------------------------

  await loadLeads();

  // --------------------------------------------------
  // 🔥 BUTTON EVENTS (JETZT ERST!)
  // --------------------------------------------------

  bindButtons();
}

// =========================================================
// BUTTON EVENTS
// =========================================================

function bindButtons() {
  console.log('🔗 Binde Button Events');

  const analysisBtn = document.getElementById('startAnalysisBtn');
  const offerBtn = document.getElementById('btnOffer');

  if (analysisBtn) {
    analysisBtn.addEventListener('click', () => {
      console.log('🟢 Analyse Button geklickt');
      startAnalysis();
    });
  } else {
    console.warn('❌ startAnalysisBtn nicht gefunden');
  }

  if (offerBtn) {
    offerBtn.addEventListener('click', () => {
      console.log('🟢 Angebot Button geklickt');
      generateOffer();
    });
  } else {
    console.warn('❌ btnOffer nicht gefunden');
  }
}
