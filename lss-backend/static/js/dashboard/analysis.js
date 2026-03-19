import { getLeadId, setAnalysis } from './state.js';
import { renderQuestions } from './wizard.js';
import { loadTrace } from './trace.js';
import { monitorLog } from './monitor.js';

let analysisRunning = false;

// =========================================================
// UI STATE HANDLING
// =========================================================

function setStatus(text) {
  const el = document.getElementById('analysisStatus');
  if (el) el.innerText = text;
}

function setButton(state) {
  const btn = document.getElementById('startAnalysisBtn');
  if (!btn) return;

  if (state === 'loading') {
    btn.disabled = true;
    btn.innerText = 'Analyse läuft...';
  }

  if (state === 'idle') {
    btn.disabled = false;
    btn.innerText = 'Analyse starten';
  }

  if (state === 'done') {
    btn.disabled = false;
    btn.innerText = 'Analyse neu starten';
  }

  if (state === 'error') {
    btn.disabled = false;
    btn.innerText = 'Analyse erneut starten';
  }
}

// =========================================================
// RENDER ANALYSIS
// =========================================================

export function renderAnalysis(data) {
  const projectEl = document.getElementById('analysisProject');
  const modulesEl = document.getElementById('analysisModules');
  const itemsEl = document.getElementById('analysisItems');
  const phasesEl = document.getElementById('analysisPhases');
  const priceEl = document.getElementById('analysisPrice');
  const explanationEl = document.getElementById('analysisExplanation');

  // -------------------------------
  // STATUS
  // -------------------------------

  if (data && data.project) {
    setStatus('Analyse abgeschlossen – bitte die Fragen beantworten.');
  }

  // -------------------------------
  // ERKLÄRUNG
  // -------------------------------

  if (explanationEl) {
    explanationEl.innerHTML = '';

    (data.explanations || []).forEach((e) => {
      const div = document.createElement('div');
      div.textContent = '• ' + e;
      explanationEl.appendChild(div);
    });
  }

  // -------------------------------
  // PROJEKT
  // -------------------------------

  if (projectEl) {
    projectEl.innerHTML = `<b>Projekt:</b> ${data.project || 'Unbekannt'}`;
  }

  // -------------------------------
  // MODULE
  // -------------------------------

  if (modulesEl) {
    modulesEl.innerHTML = '';

    (data.modules || []).forEach((m) => {
      const div = document.createElement('div');
      div.textContent = m;
      modulesEl.appendChild(div);
    });
  }

  // -------------------------------
  // ITEMS
  // -------------------------------

  if (itemsEl) {
    itemsEl.innerHTML = '';

    (data.items || []).forEach((i) => {
      const div = document.createElement('div');
      div.textContent = `${i.name} – ${Number(i.price || 0).toFixed(2)} €`;
      itemsEl.appendChild(div);
    });
  }

  // -------------------------------
  // PHASEN
  // -------------------------------

  if (phasesEl) {
    phasesEl.innerHTML = '';

    const phases = data.project_phases || data.phases || [];

    phases.forEach((p) => {
      const div = document.createElement('div');
      div.textContent = p;
      phasesEl.appendChild(div);
    });
  }

  // -------------------------------
  // PREIS
  // -------------------------------

  if (priceEl) {
    priceEl.innerHTML = `<b>Projektpreis:</b> ${Number(data.total || 0).toFixed(2)} €`;
  }
}

// =========================================================
// START ANALYSIS
// =========================================================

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

  setButton('loading');
  setStatus('Analyse läuft...');
  monitorLog('Analyse gestartet');

  console.log('ANALYSE START');

  try {
    const res = await fetch(`/analyze-lead/${leadId}`, {
      method: 'POST'
    });

    if (!res.ok) {
      console.error('Analyse fehlgeschlagen', res.status);

      setButton('error');
      setStatus(`Fehler (${res.status})`);

      monitorLog(`Analyse fehlgeschlagen (${res.status})`);

      return;
    }

    // -------------------------------
    // RESPONSE PARSEN
    // -------------------------------

    const text = await res.text();

    let data;

    try {
      data = JSON.parse(text);
    } catch (e) {
      console.error('KEIN JSON! Server Response:', text);

      setButton('error');
      setStatus('Serverfehler (kein JSON)');

      return;
    }

    console.log('ANALYSE RESULT', data);

    monitorLog(`Projekt erkannt: ${data.project || 'Unbekannt'}`);

    // -------------------------------
    // STATE + UI
    // -------------------------------

    setAnalysis(data);
    renderAnalysis(data);

    if (data.questions && data.questions.length && data.project) {
      renderQuestions(data.questions);
    }
    // 🔥 KEYS FIXEN
    data.questions = (data.questions || []).map((q) => {
      if (!q.key) {
        if (q.question.includes('Website')) q.key = 'website';
        else if (q.question.includes('SEO')) q.key = 'seo';
        else if (q.question.includes('Seiten')) q.key = 'pages';
        else q.key = q.id; // fallback
      }

      return q;
    });
    renderQuestions(data.questions);

    await loadTrace();

    setButton('done');
  } catch (err) {
    console.error('ANALYSE EXCEPTION', err);

    setButton('error');
    setStatus('Technischer Fehler');

    monitorLog('Technischer Fehler');
  } finally {
    analysisRunning = false;
  }
}

// GLOBAL (für onclick im HTML)
window.startAnalysis = startAnalysis;
