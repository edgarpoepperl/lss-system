export async function loadLeads() {
  console.log('🚀 LOAD LEADS');

  try {
    const res = await fetch('/leads');

    if (!res.ok) {
      console.error('❌ API ERROR:', res.status);
      return;
    }

    const leads = await res.json();
    console.log('🔥 LEADS:', leads);

    // 👉 ALLE COLUMNS LEEREN
    document.querySelectorAll('.lead-list').forEach((col) => {
      col.innerHTML = '';
    });

    // 👉 SORTIERUNG NACH SCORE (🔥 WICHTIG)
    leads.sort((a, b) => (b.score || 0) - (a.score || 0));

    leads.forEach((lead) => {
      // ----------------------------------
      // STATUS NORMALISIEREN (🔥 FIX)
      // ----------------------------------

      let status = (lead.status || 'new').toLowerCase();

      // 👉 Fallback für alte deutsche Werte
      const statusMap = {
        neu: 'new',
        analyse: 'analysis',
        angebot: 'offer',
        gesendet: 'sent',
        gewonnen: 'won',
        verloren: 'lost'
      };

      status = statusMap[status] || status;

      const score = lead.score ?? 0;

      console.log('👉 LEAD:', lead.name, 'STATUS:', status, 'SCORE:', score);

      const column = document.querySelector(`.pipeline-column[data-status="${status}"] .lead-list`);

      if (!column) {
        console.warn('❌ STATUS MATCH FAIL:', status, lead);
        return;
      }

      const card = document.createElement('div');

      // ----------------------------------
      // SCORE LOGIK
      // ----------------------------------

      let scoreClass = 'score-cold';

      if (score >= 80) {
        scoreClass = 'score-hot';
      } else if (score >= 50) {
        scoreClass = 'score-warm';
      }

      card.className = `lead-card ${scoreClass}`;
      card.draggable = true;

      card.dataset.id = lead.id;
      card.dataset.status = status;

      // ----------------------------------
      // UI
      // ----------------------------------

      card.innerHTML = `
        <div class="lead-header">
          <div class="lead-title">${lead.name || 'Unbekannt'}</div>
        </div>

        <div class="lead-message">
          ${lead.message || ''}
        </div>

        <div class="lead-footer">
          <div class="lead-score">Score: ${score}</div>
        </div>
      `;

      // ----------------------------------
      // DRAG
      // ----------------------------------

      card.addEventListener('dragstart', (e) => {
        e.dataTransfer.setData('text/plain', lead.id);
        card.classList.add('dragging');
      });

      card.addEventListener('dragend', () => {
        card.classList.remove('dragging');
      });

      // ----------------------------------
      // CLICK
      // ----------------------------------

      card.addEventListener('click', () => {
        if (window.openLeadModal) {
          window.openLeadModal(lead);
        }
      });

      column.appendChild(card);
    });

    console.log('✅ LOAD LEADS DONE');
  } catch (err) {
    console.error('💥 LOAD LEADS CRASH:', err);
  }
}
