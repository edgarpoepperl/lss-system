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

  leads.forEach((lead) => {
    let status = lead.status || 'new';
    status = map[status] || status;

    console.log('👉 LEAD:', lead.name, 'STATUS:', status);

    const column = document.querySelector(`.pipeline-column[data-status="${status}"] .lead-list`);

    if (!column) {
      console.warn('❌ Keine Column für Status:', status);
      return;
    }

    const card = document.createElement('div');

    let scoreClass = 'score-cold';

    if (lead.score >= 70) {
      scoreClass = 'score-hot';
    } else if (lead.score >= 40) {
      scoreClass = 'score-warm';
    }

    card.className = `lead-card ${scoreClass}`;
    card.draggable = true;

    card.dataset.id = lead.id;
    card.dataset.status = status;

    card.innerHTML = `
      <div class="lead-name">${lead.name}</div>
      <div class="lead-email">${lead.email}</div>
      <div class="lead-message">${lead.message}</div>
      <div class="lead-score">Score: ${lead.score || 0}</div>
    `;

    // 👉 DRAG
    card.addEventListener('dragstart', (e) => {
      e.dataTransfer.setData('text/plain', lead.id);
      card.classList.add('dragging');
    });

    card.addEventListener('dragend', () => {
      card.classList.remove('dragging');
    });

    // 👉 CLICK
    card.addEventListener('click', () => {
      window.openLeadModal(lead);
    });

    column.appendChild(card);
  });
}
