import { openLeadModal } from './modal.js';
import { setLeadId } from './state.js';

export async function loadLeads() {
  console.log('LOAD LEADS');

  try {
    const res = await fetch('/leads');

    if (!res.ok) {
      console.error('Leads API Fehler:', res.status);
      return;
    }

    const leads = await res.json();
    console.log('Leads geladen:', leads.length);

    // -------------------------------
    // Spalten
    // -------------------------------
    const columns = {
      neu: document.getElementById('col-neu'),
      analyse: document.getElementById('col-analyse'),
      angebot: document.getElementById('col-angebot'),
      gesendet: document.getElementById('col-gesendet'),
      gewonnen: document.getElementById('col-gewonnen'),
      verloren: document.getElementById('col-verloren')
    };

    // -------------------------------
    // Spalten leeren
    // -------------------------------
    Object.values(columns).forEach((col) => {
      if (col) col.innerHTML = '';
    });

    // -------------------------------
    // Status Mapping (EN → DE)
    // -------------------------------
    const statusMap = {
      new: 'neu',
      analysis: 'analyse',
      offer: 'angebot',
      sent: 'gesendet',
      won: 'gewonnen',
      lost: 'verloren'
    };

    // -------------------------------
    // Leads rendern
    // -------------------------------
    leads.forEach((lead) => {
      console.log(`LEAD ${lead.id}: ${lead.status}`);

      const score = Number(lead.score || 0);
      console.log('SCORE:', score);

      // 👉 Status korrekt bestimmen
      const status = statusMap[lead.status] || lead.status || 'neu';

      if (!columns[status]) {
        console.error('❌ STATUS FEHLT:', status, lead);
        return;
      }

      // -------------------------------
      // Card erstellen
      // -------------------------------
      const card = document.createElement('div');
      card.className = 'lead-card';

      card.dataset.id = lead.id;
      card.dataset.status = status;

      // 👉 SCORE FARBEN
      if (score >= 80) {
        card.classList.add('score-hot');
      } else if (score >= 50) {
        card.classList.add('score-warm');
      } else {
        card.classList.add('score-cold');
      }

      // -------------------------------
      // Inhalt
      // -------------------------------
      card.innerHTML = `
        <div class="lead-title">${lead.name}</div>
        <div class="lead-message">${lead.message || ''}</div>
        <div class="lead-score">Score: ${score}</div>
      `;

      // -------------------------------
      // Modal
      // -------------------------------
      card.onclick = () => {
        setLeadId(lead.id);
        openLeadModal(lead);
      };

      // -------------------------------
      // 🔥 DRAG START
      // -------------------------------
      card.draggable = true;

      card.addEventListener('dragstart', (e) => {
        console.log('DRAG START:', lead.id);
        e.dataTransfer.setData('text/plain', String(lead.id));
      });

      // -------------------------------
      // Einfügen
      // -------------------------------
      columns[status].appendChild(card);
    });
  } catch (err) {
    console.error('❌ loadLeads CRASH:', err);
  }
}

async function generateOffer(leadId) {

  const response = await fetch(`/offers/generate/${leadId}`, {
    method: "POST"
  });

  const data = await response.json();

  if (data.success) {
    window.open(data.file, "_blank");
  } else {
    alert("Fehler beim Erstellen des Angebots");
  }
}
