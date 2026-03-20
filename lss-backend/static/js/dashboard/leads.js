export async function loadLeads() {
  console.log('LOAD LEADS');

  const res = await fetch('/leads');
  const leads = await res.json();

  console.log('🔥 LEADS:', leads);

  // 👉 ALLE COLUMNS LEEREN
  document.querySelectorAll('.lead-list').forEach((col) => {
    col.innerHTML = '';
  });

  // 👉 STATUS MAPPING
  const map = {
    neu: 'new',
    analyse: 'analysis',
    angebot: 'offer',
    gesendet: 'sent',
    gewonnen: 'won',
    verloren: 'lost'
  };

  // 👉 SORTIERUNG NACH SCORE (🔥 WICHTIG)
  leads.sort((a, b) => (b.score || 0) - (a.score || 0));

  leads.forEach((lead) => {
    let status = lead.status || 'new';
    status = map[status] || status;

    const score = lead.score ?? 0;

    console.log('👉 LEAD:', lead.name, 'STATUS:', status, 'SCORE:', score);

    const column = document.querySelector(`.pipeline-column[data-status="${status}"] .lead-list`);

    if (!column) {
      console.warn('❌ Keine Column für Status:', status);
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
    // UI (NEU)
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

    card.addEventListener('click', () => {
      window.openLeadModal(lead);
      lead.sort;
    });

    column.appendChild(card);
  });
}
