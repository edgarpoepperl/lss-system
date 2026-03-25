// ===================================================
// GLOBAL STATE
// ===================================================

const state = {
  currentLeadId: null,

  analysis: null,
  currentProject: null,

  answers: {},

  wizardQuestions: [],
  wizardIndex: 0,

  currentItems: [],
  currentAnalysisPrice: 0
};

// OPTIONAL DEBUG ACCESS
window.__STATE__ = state;

// ===================================================
// LEAD
// ===================================================

export function getLeadId() {
  return state.currentLeadId;
}

export function setLeadId(id) {
  if (!id) {
    console.warn('❌ SET LEAD ohne ID');
    return;
  }

  console.log('🆕 SET LEAD:', id);

  state.currentLeadId = id;

  resetAll();
}

// ===================================================
// RESET
// ===================================================

function resetAll() {
  state.analysis = null;
  state.currentProject = null;

  state.answers = {};

  state.wizardQuestions = [];
  state.wizardIndex = 0;

  state.currentItems = [];
  state.currentAnalysisPrice = 0;
}

export function resetWizard() {
  console.log('🔄 RESET WIZARD');

  state.answers = {};
  state.wizardQuestions = [];
  state.wizardIndex = 0;
}

// ===================================================
// ANALYSIS
// ===================================================

export function getAnalysis() {
  return state.analysis;
}

export function setAnalysis(data) {
  console.log('📊 SET ANALYSIS:', data);

  if (!data || typeof data !== 'object') {
    state.analysis = null;
    return;
  }

  state.analysis = data;

  state.currentProject = data.project || null;
  state.currentItems = data.items || [];
  state.currentAnalysisPrice = Number(data.total || 0);
}

export function getProject() {
  return state.currentProject;
}

export function setProject(project) {
  state.currentProject = project || null;
}

// ===================================================
// ANSWERS
// ===================================================

export function getAnswers() {
  return state.answers || {};
}

export function setAnswer(key, value) {
  if (!key) {
    console.warn('❌ setAnswer ohne key');
    return;
  }

  state.answers[key] = value;

  console.log('✍️ SET ANSWER:', key, value);
}

// ===================================================
// WIZARD
// ===================================================

export function getWizardQuestions() {
  return state.wizardQuestions || [];
}

export function setWizardQuestions(q) {
  state.wizardQuestions = Array.isArray(q) ? q : [];
}

export function getWizardIndex() {
  return state.wizardIndex || 0;
}

export function setWizardIndex(i) {
  state.wizardIndex = Number(i || 0);
}

// ===================================================
// ITEMS / PRICE
// ===================================================

export function getItems() {
  return state.currentItems || [];
}

export function setItems(items) {
  state.currentItems = Array.isArray(items) ? items : [];
}

export function getPrice() {
  return Number(state.currentAnalysisPrice || 0);
}

export function setPrice(price) {
  state.currentAnalysisPrice = Number(price || 0);
}

// ===================================================
// ANSWERS (FIXED)
// ===================================================

export function setAnswers(newAnswers) {
  if (!newAnswers || typeof newAnswers !== 'object') return;

  state.answers = {
    ...state.answers,
    ...newAnswers
  };

  console.log('🧠 SET ANSWERS:', state.answers);
}

export function resetAnswers() {
  state.answers = {};
  console.log('🔄 RESET ANSWERS');
}