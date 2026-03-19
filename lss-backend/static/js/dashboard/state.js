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

// ===================================================
// LEAD
// ===================================================

export function getLeadId() {
  return state.currentLeadId;
}

export function setLeadId(id) {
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

  state.analysis = data || null;

  if (data) {
    state.currentProject = data.project || null;
    state.currentItems = data.items || [];
    state.currentAnalysisPrice = Number(data.total || 0);
  }
}

export function getProject() {
  return state.currentProject;
}

export function setProject(project) {
  state.currentProject = project;
}

// ===================================================
// ANSWERS (WICHTIG!)
// ===================================================

export function getAnswers() {
  console.log('📦 GET ANSWERS:', state.answers);
  return state.answers;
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
  return state.wizardQuestions;
}

export function setWizardQuestions(q) {
  state.wizardQuestions = q || [];
}

export function getWizardIndex() {
  return state.wizardIndex;
}

export function setWizardIndex(i) {
  state.wizardIndex = i;
}

// ===================================================
// ITEMS / PRICE
// ===================================================

export function getItems() {
  return state.currentItems;
}

export function setItems(items) {
  state.currentItems = items || [];
}

export function getPrice() {
  return state.currentAnalysisPrice;
}

export function setPrice(price) {
  state.currentAnalysisPrice = Number(price || 0);
}
