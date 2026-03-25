import { getLeadId, setAnalysis } from './state.js';
import { renderQuestions } from './wizard.js';
import { loadTrace } from './trace.js';
import { monitorLog } from './monitor.js';

// =========================================================
// STATE
// =========================================================

let analysisRunning = false;

// =========================================================
// UI HELPERS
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
  } else if (state === 'done') {
    btn.disabled = false;
    btn.innerText = 'Analyse neu starten';
  } else if (state === 'error') {
    btn.disabled = false;
    btn.innerText = 'Analyse erneut starten';
  } else {
    btn.disabled = false;
    btn.innerText = 'Analyse starten';
  }
}

// =========================================================
// RESET UI
// =========================================================

function resetUI() {
  const projectEl = document.getElementById('analysisProject');
  const priceEl = document.getElementById('analysisPrice');
  const explanationEl = document.getElementById('analysisExplanation');
  const itemsEl = document.getElementById('analysisItems');
  const packagesEl = document.getElementById('analysisPackages');
  const wizardEl = document.getElementById('wizardContainer');

  if (projectEl) projectEl.innerHTML = '';
  if (priceEl) priceEl.innerHTML = '';
  if (explanationEl) explanationEl.innerHTML = '';
  if (itemsEl) itemsEl.innerHTML = '';
  if (packagesEl) packagesEl.innerHTML = '';
  if (wizardEl) wizardEl.innerHTML = '';
}

// =========================================================
// RENDER ANALYSIS
// =========================================================

function renderAnalysis(data) {
  if (!data) return;

  const projectEl = document.getElementById('analysisProject');
  const priceEl = document.getElementById('analysisPrice');

  setStatus('Analyse abgeschlossen');

  if (projectEl) {
    projectEl.innerHTML = `<b>Projekt:</b> ${data.project || 'Unbekannt'}`;
  }

  // 👉 Preis kommt später → hier nur Hinweis
  if (priceEl) {
    priceEl.innerHTML = `
      <div style="opacity:0.6;">
        Analyse abgeschlossen – Angebot kann berechnet werden
      </div>
    `;
  }
}

// =========================================================
// NORMALIZE QUESTIONS
// =========================================================

function normalizeQuestions(questions) {
  let q = Array.isArray(questions) ? questions : [];

  if (q.length === 0) {
    console.warn('⚠️ Fallback Fragen aktiv');

    q = [
      {
        id: 1,
        question: 'Haben Sie bereits eine Website?',
        type: 'boolean',
        key: 'website'
      },
      {
        id: 2,
        question: 'Wie viele Seiten benötigen Sie?',
        type: 'number',
        key: 'pages'
      },
      {
        id: 3,
        question: 'Soll SEO integriert werden?',
        type: 'boolean',
        key: 'seo'
      }
    ];
  }

  // 👉 sichere keys
  return q.map((item, index) => ({
    ...item,
    key: item.key || `q_${item.id || index}`
  }));
}

// =========================================================
// MAIN
// =========================================================

export async function startAnalysis() {
  const leadId = getLeadId();

  if (!leadId) {
    console.warn('❌ Keine Lead-ID');
    return;
  }

  if (analysisRunning) {
    console.warn('⚠️ Analyse läuft bereits');
    return;
  }

  analysisRunning = true;

  console.log('🚀 ANALYSE START', leadId);

  resetUI();
  setButton('loading');
  setStatus('Analyse läuft...');
  monitorLog('Analyse gestartet');

  try {
    const res = await fetch(`/analyze-lead/${leadId}`, {
      method: 'POST'
    });

    if (!res.ok) {
      throw new Error(`HTTP ${res.status}`);
    }

    const data = await res.json();

    console.log('✅ ANALYSE RESULT:', data);

    if (!data || typeof data !== 'object') {
      throw new Error('Ungültige Analyse-Daten');
    }

    // =====================================================
    // QUESTIONS
    // =====================================================

    const questions = normalizeQuestions(data.questions);

    console.log('🧩 Fragen:', questions);

    data.questions = questions;

    // =====================================================
    // STATE + UI
    // =====================================================

    setAnalysis(data);
    renderAnalysis(data);

    renderQuestions(questions);

    await loadTrace();

    setButton('done');
  } catch (err) {
    console.error('🔥 ANALYSE ERROR:', err);

    setButton('error');
    setStatus('Fehler bei Analyse');

    monitorLog('Analyse Fehler');
  } finally {
    analysisRunning = false;
  }
}
