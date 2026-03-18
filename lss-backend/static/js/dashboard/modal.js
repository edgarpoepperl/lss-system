import { setLeadId, resetWizard } from './state.js';

export function openLeadModal(lead) {
  const modal = document.getElementById('leadModal');

  if (!modal) return;

  setLeadId(lead.id);
  resetWizard();

  modal.style.display = 'flex';

  document.getElementById('modalName').innerText = lead.name || '';

  document.getElementById('modalMeta').innerText =
    `${lead.email || ''} | ${lead.phone || ''} | Score ${lead.score || 0}`;

  document.getElementById('modalMessage').innerText = lead.message || '';
}

export function closeLeadModal() {
  const modal = document.getElementById('leadModal');

  if (modal) modal.style.display = 'none';
}

window.closeLeadModal = closeLeadModal;
