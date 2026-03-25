import { initDashboard } from './dashboard/init.js';
import { loadLeads } from './dashboard/leads.js';

console.log('🔥 DASHBOARD BOOT');

window.addEventListener('DOMContentLoaded', () => {
  initDashboard();
});

// =========================================================
// MAIN RENDER
// =========================================================

export function renderAnalysis(data) {
  console.log('📊 RENDER ANALYSIS:', data);

  // Preis
  const priceEl = document.getElementById('analysisPrice');
  if (priceEl) {
    priceEl.innerHTML = `<b>${formatPrice(data.total)}</b>`;
  }

  // Items
  const itemsEl = document.getElementById('analysisItems');
  if (itemsEl) {
    itemsEl.innerHTML = (data.items || [])
      .map(
        (i) => `
      <div class="analysis-item">
        ${translateFeature(i.name)}
        <span>${formatPrice(i.price)}</span>
      </div>
    `
      )
      .join('');
  }

  // 🔥 Pakete
  renderPackages(data.packages, data.lead_id);

  // 🔥 Einwandbehandlung
  renderObjections();

  renderROI(data.context);
}

// =========================================================
// PACKAGES (VERKAUF)
// =========================================================

function renderPackages(packages = [], leadId) {
  const container = document.getElementById('analysisPackages');
  if (!container) return;

  container.innerHTML = '';

  packages.forEach((pkg) => {
    const original = Math.round(pkg.price * 1.3);
    const isPro = pkg.name === recommendPackage(packages);

    const card = document.createElement('div');
    card.className = 'package-card';
    if (isPro) card.classList.add('pro');

    const slots = Math.floor(Math.random() * 3) + 1;

    card.innerHTML = `
      <div class="package-header">
        <b>${pkg.name}</b>
        ${isPro ? '<span class="badge">EMPFOHLEN</span>' : ''}
      </div>

      <div class="package-desc">${pkg.description}</div>

      <ul>
        ${(pkg.features || []).map((f) => `<li>${translateFeature(f)}</li>`).join('')}
      </ul>

      <div class="package-price">
        <span class="old-price">${formatPrice(original)}</span><br>
        <span class="new-price">${formatPrice(pkg.price)}</span>
      </div>

      <div class="urgency">
        🔥 Nur noch ${slots} Plätze verfügbar
      </div>

      <button class="btn-primary">
        Projekt starten
      </button>
    `;

    // 🔥 Deal Close
    card.querySelector('button').onclick = async () => {
      await acceptOffer(leadId, pkg.name);
    };

    container.appendChild(card);
  });
}

// =========================================================
// EINWANDBEHANDLUNG
// =========================================================

function renderObjections() {
  const el = document.getElementById('analysisExplanation');
  if (!el) return;

  el.innerHTML = `
    <div class="objections">
      <b>Häufige Fragen:</b><br><br>

      <b>Warum kostet das so viel?</b><br>
      Weil wir keine Websites bauen – wir bauen Systeme, die Kunden bringen.<br><br>

      <b>Was bringt mir das konkret?</b><br>
      Mehr Sichtbarkeit, mehr Anfragen, planbares Wachstum.<br><br>

      <b>Was passiert, wenn ich nichts mache?</b><br>
      Ihre Konkurrenz wird Sie bei Google überholen.
    </div>
  `;
}

// =========================================================
// DEAL ABSCHLUSS
// =========================================================

async function acceptOffer(leadId, packageName) {
  try {
    console.log('🚀 DEAL CLOSE:', leadId, packageName);

    await fetch(`/accept-offer/${leadId}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ package: packageName })
    });

    alert(`✅ Auftrag bestätigt (${packageName})`);
    loadLeads();
  } catch (e) {
    console.error('❌ DEAL ERROR', e);
  }
}

// =========================================================
// HELPER
// =========================================================

function formatPrice(value) {
  if (!value) return '0 €';

  return (
    value.toLocaleString('de-DE', {
      minimumFractionDigits: 2,
      maximumFractionDigits: 2
    }) + ' €'
  );
}

function translateFeature(name) {
  const map = {
    project_base: 'Projektstrategie & Setup',
    analysis: 'Analyse Ihrer aktuellen Situation',
    concept: 'Struktur & Verkaufsstrategie',
    design_per_page: 'Individuelles Webdesign',
    dev_per_page: 'Technische Umsetzung',
    content_per_page: 'Verkaufsstarke Inhalte',
    seo_setup: 'Google-Optimierung',
    seo_per_page: 'Ranking pro Seite'
  };

  return map[name] || name;
}

function renderROI(context = {}) {
  const el = document.getElementById('analysisROI');
  if (!el) return;

  const leadsPerMonth = 20; // Annahme (später dynamisch)
  const conversionRate = 0.1;
  const avgValue = 500;

  const monthlyValue = leadsPerMonth * conversionRate * avgValue;
  const yearlyValue = monthlyValue * 12;

  el.innerHTML = `
    <div class="roi-box">
      <b>📈 Potenzial Ihrer Website:</b><br><br>

      Monatlicher Mehrwert: <b>${formatPrice(monthlyValue)}</b><br>
      Jährlicher Mehrwert: <b>${formatPrice(yearlyValue)}</b><br><br>

      <i>Schon wenige neue Kunden pro Monat amortisieren das Projekt vollständig.</i>
    </div>
  `;
}

function recommendPackage(packages) {
  // 🔥 simple Logik (später KI)
  const total = packages.find((p) => p.name === 'Pro')?.price || 0;

  if (total > 3000) return 'Pro';
  return 'Basic';
}
