import { loadLeads } from './leads.js';
import { initDropzones } from './dragdrop.js';
import { startAnalysis } from './analysis.js';
import { generateOffer } from './offer.js';
import { closeLeadModal, openLeadModal } from './modal.js';
import { nextQuestion, prevQuestion } from './wizard.js';

export async function initDashboard() {
  console.log("INIT DASHBOARD");

  // Globale Funktionen (Buttons etc.)
  window.startAnalysis = startAnalysis;
  window.generateOffer = generateOffer;
  window.closeLeadModal = closeLeadModal;
  window.nextQuestion = nextQuestion;
  window.prevQuestion = prevQuestion;

  // Drag & Drop aktivieren
  initDropzones();

  // Leads laden (und rendern)
  await loadLeads();
}