import { loadLeads } from './leads.js';

export function initDropzones() {
  console.log('INIT DRAG & DROP');

  const columns = document.querySelectorAll('.pipeline-column');

  columns.forEach((col) => {
    const status = col.dataset.status;

    if (!status) {
      console.warn('⚠️ Column ohne data-status');
      return;
    }

    const leadList = col.querySelector('.lead-list');

    if (!leadList) {
      console.warn('❌ Keine lead-list in Column:', status);
      return;
    }

    // ----------------------------------
    // DRAG OVER (WICHTIG!)
    // ----------------------------------

    col.addEventListener('dragover', (e) => {
      e.preventDefault(); // 🔥 OHNE DAS KEIN DROP
      col.classList.add('drag-over');
    });

    col.addEventListener('dragleave', () => {
      col.classList.remove('drag-over');
    });

    // ----------------------------------
    // DROP (AUF COLUMN!)
    // ----------------------------------

    col.addEventListener('drop', async (e) => {
      e.preventDefault();
      col.classList.remove('drag-over');

      const leadId = e.dataTransfer.getData('text/plain');
      const newStatus = col.dataset.status;

      console.log('DROP:', leadId, '→', newStatus);

      if (!leadId || !newStatus) {
        console.warn('❌ Drop ungültig');
        return;
      }

      const card = document.querySelector(`[data-id="${leadId}"]`);

      if (!card) {
        console.warn('❌ Karte nicht gefunden');
        return;
      }

      const oldStatus = card.dataset.status;

      if (oldStatus === newStatus) {
        console.warn('⚠️ Kein Statuswechsel');
        return;
      }

      // ----------------------------------
      // 🔥 VISUELL SOFORT BEWEGEN
      // ----------------------------------

      const targetList = col.querySelector('.lead-list');

      targetList.appendChild(card);
      card.dataset.status = newStatus;

      card.classList.add('dragging');

      // ----------------------------------
      // BACKEND
      // ----------------------------------

      try {
        const res = await fetch(`/leads/${leadId}/status`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({
            status: newStatus
          })
        });

        if (!res.ok) {
          console.error('❌ Backend Fehler:', res.status);
          await loadLeads();
          return;
        }

        console.log('✅ Status gespeichert');
      } catch (err) {
        console.error('❌ Netzwerkfehler:', err);
        await loadLeads();
      } finally {
        card.classList.remove('dragging');
      }
    });
  });
}
