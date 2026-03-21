import { getLeadId, setAnalysis } from './state.js';
import { renderQuestions } from './wizard.js';
import { loadTrace } from './trace.js';
import { monitorLog } from './monitor.js';
import { loadLeads } from './leads.js';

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

  switch (state) {
    case 'loading':
      btn.disabled = true;
      btn.innerText = 'Analyse läuft...';
      break;

    case 'done':
      btn.disabled = false;
      btn.innerText = 'Analyse neu starten';
      break;

    case 'error':
      btn.disabled = false;
      btn.innerText = 'Analyse erneut starten';
      break;

    default:
      btn.disabled = false;
      btn.innerText = 'Analyse starten';
  }
}

// =========================================================
// UI RESET
// =========================================================

function resetAnalysisUI() {
  const projectEl = document.getElementById('analysisProject');
  const priceEl = document.getElementById('analysisPrice');
  const explanationEl = document.getElementById('analysisExplanation');
  const questionsEl = document.getElementById('analysisQuestions');

  if (projectEl) projectEl.innerHTML = '';
  if (priceEl) priceEl.innerHTML = '';
  if (explanationEl) explanationEl.innerHTML = '';
  if (questionsEl) questionsEl.innerHTML = ''; // 🔥 wichtig
}

// =========================================================
// RENDER ANALYSIS
// =========================================================

export function renderAnalysis(data) {
  if (!data) return;

  const projectEl = document.getElementById('analysisProject');
  const priceEl = document.getElementById('analysisPrice');
  const explanationEl = document.getElementById('analysisExplanation');

  setStatus('Analyse abgeschlossen');

  if (projectEl) {
    projectEl.innerHTML = `<b>Projekt:</b> ${data.project || 'Unbekannt'}`;
  }

  if (priceEl) {
    priceEl.innerHTML = `<b>Projektpreis:</b> ${Number(data.total || 0).toFixed(2)} €`;
  }

  if (explanationEl) {
    explanationEl.innerHTML = '';

    (data.explanations || []).forEach((e) => {
      const div = document.createElement('div');
      div.textContent = '• ' + e;
      explanationEl.appendChild(div);
    });
  }
}

// =========================================================
// START ANALYSIS
// =========================================================

export async function startAnalysis() {
  const leadId = getLeadId();

  if (!leadId) {
    console.warn('❌ Keine Lead-ID');
    return;
  }

  // ❗️ WICHTIG: nur blockieren, nicht resetten
  if (analysisRunning) {
    console.warn('⚠️ Analyse läuft bereits');
    return;
  }

  analysisRunning = true;

  resetAnalysisUI();
  setButton('loading');
  setStatus('Analyse läuft...');
  monitorLog('Analyse gestartet');

  console.log('🚀 ANALYSE START', leadId);

  try {
    const res = await fetch(`/analyze-lead/${leadId}`, {
      method: 'POST'
    });

    if (!res.ok) {
      console.error('❌ ANALYSE HTTP ERROR:', res.status);

      setButton('error');
      setStatus(`Fehler (${res.status})`);
      monitorLog(`Analyse fehlgeschlagen (${res.status})`);
      return;
    }

    const data = await res.json();

    console.log('✅ ANALYSE RESULT:', data);

    if (!data || typeof data !== 'object') {
      console.error('❌ ANALYSIS UNGÜLTIG', data);
      return;
    }

    // =====================================================
    // QUESTIONS FIX + FALLBACK
    // =====================================================

    let questions = data.questions;

    if (!Array.isArray(questions) || questions.length === 0) {
      console.warn('⚠️ Backend liefert keine Fragen – nutze Fallback');

      questions = [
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

    // 👉 Keys absichern
    questions = questions.map((q) => {
      if (!q.key) {
        if (q.question?.includes('Website')) q.key = 'website';
        else if (q.question?.includes('SEO')) q.key = 'seo';
        else if (q.question?.includes('Seiten')) q.key = 'pages';
        else q.key = 'q_' + q.id;
      }
      return q;
    });

    console.log('🧩 Wizard startet mit Fragen:', questions);

    // =====================================================
    // STATE + UI
    // =====================================================

    data.questions = questions;

    setAnalysis(data);
    renderAnalysis(data);

    if (questions.length > 0) {
      renderQuestions(questions);
    } else {
      console.error('❌ KEINE FRAGEN');
    }

    await loadTrace();

    // ❗️ WICHTIG: KEIN loadLeads hier → zerstört Wizard

    setButton('done');
  } catch (err) {
    console.error('🔥 ANALYSE EXCEPTION', err);

    setButton('error');
    setStatus('Technischer Fehler');

    monitorLog('Technischer Fehler');
  } finally {
    analysisRunning = false;
  }
}
