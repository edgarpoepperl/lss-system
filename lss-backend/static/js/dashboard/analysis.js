import { getLeadId, setAnalysis } from './state.js';
import { renderQuestions } from './wizard.js';
import { loadTrace } from './trace.js';
import { monitorLog } from './monitor.js';

let analysisRunning = false;

export function renderAnalysis(data) {
  const projectEl = document.getElementById('analysisProject');
  const modulesEl = document.getElementById('analysisModules');
  const itemsEl = document.getElementById('analysisItems');
  const phasesEl = document.getElementById('analysisPhases');
  const priceEl = document.getElementById('analysisPrice');
  const explanationEl = document.getElementById('analysisExplanation');

  if (explanationEl) {
    explanationEl.innerHTML = '';

    (data.explanations || []).forEach((e) => {
      const div = document.createElement('div');
      div.textContent = '• ' + e;
      explanationEl.appendChild(div);
    });
  }

  if (projectEl) {
    projectEl.innerHTML = `<b>Projekt:</b> ${data.project || 'Unbekannt'}`;
  }

  if (modulesEl) {
    modulesEl.innerHTML = '';
    (data.modules || []).forEach((m) => {
      const div = document.createElement('div');
      div.textContent = m;
      modulesEl.appendChild(div);
    });
  }

  if (itemsEl) {
    itemsEl.innerHTML = '';
    (data.items || []).forEach((i) => {
      const div = document.createElement('div');
      div.textContent = `${i.name} – ${Number(i.price || 0).toFixed(2)} €`;
      itemsEl.appendChild(div);
    });
  }

  if (phasesEl) {
    phasesEl.innerHTML = '';
    const phases = data.project_phases || data.phases || [];
    phases.forEach((p) => {
      const div = document.createElement('div');
      div.textContent = p;
      phasesEl.appendChild(div);
    });
  }

  if (priceEl) {
    priceEl.innerHTML = `<b>Projektpreis:</b> ${Number(data.total || 0).toFixed(2)} €`;
  }
}
export async function startAnalysis() {
  const leadId = getLeadId();

  if (!leadId) {
    console.warn('Keine Lead-ID');
    return;
  }

  if (analysisRunning) {
    console.warn('Analyse läuft bereits');
    return;
  }

  analysisRunning = true;

  const btn = document.getElementById('btnAnalyse');

  if (btn) {
    btn.disabled = true;
    btn.innerText = 'Analysiere...';
  }

  console.log('ANALYSE START');
  monitorLog('Analyse gestartet');

  try {
    const res = await fetch(`/analyze-lead/${leadId}`, {
      method: 'POST'
    });

    if (!res.ok) {
      console.error('Analyse fehlgeschlagen', res.status);
      monitorLog(`Analyse fehlgeschlagen (${res.status})`);

      if (btn) {
        btn.disabled = false;
        btn.innerText = 'Analyse starten';
      }

      return;
    }

    const text = await res.text();
    let data;
    try {
      data = JSON.parse(text);
      console.log('ANALYSE RESULT', data);
    } catch (e) {
      console.error('KEIN JSON! Server Response:', text);
      return; // 👈 sonst arbeitest du mit undefined weiter
    }

    console.log('ANALYSE RESULT', data);
    monitorLog(`Projekt erkannt: ${data.project || 'Unbekannt'}`);

    setAnalysis(data);
    renderAnalysis(data);

    if (data.questions && data.questions.length) {
      renderQuestions(data.questions);
    }

    await loadTrace();
  } finally {
    analysisRunning = false;

    if (btn) {
      btn.disabled = false;
      btn.innerText = 'Analyse starten';
    }
  }
}
window.startAnalysis = startAnalysis;
