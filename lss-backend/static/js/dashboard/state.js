const state = {

  currentLeadId: null,

  analysis: null,

  answers: {},

  wizardQuestions: [],
  wizardIndex: 0,

  currentItems: [],
  currentAnalysisPrice: 0,

  currentProject: null
};

export function getLeadId() {
  return state.currentLeadId;
}

export function setLeadId(id) {

  state.currentLeadId = id;

  // neuer Lead → State reset
  state.analysis = null;
  state.answers = {};
  state.wizardQuestions = [];
  state.wizardIndex = 0;
  state.currentItems = [];
  state.currentAnalysisPrice = 0;
  state.currentProject = null;

}

export function getAnalysis(){
  return state.analysis;
}

export function setAnalysis(data){

  state.analysis = data || null;

  if(data){

    state.currentProject = data.project || null

    if(data.items){
      state.currentItems = data.items
    }

    if(data.total){
      state.currentAnalysisPrice = Number(data.total)
    }

  }

}

export function getAnswers() {
  return state.answers;
}

export function setAnswer(key, value) {
  state.answers[key] = value;
}

export function resetWizard() {

  state.answers = {};
  state.wizardQuestions = [];
  state.wizardIndex = 0;

}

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

export function getItems() {
  return state.currentItems;
}

export function setItems(items) {
  state.currentItems = items || [];
}

export function setPrice(price) {
  state.currentAnalysisPrice = Number(price || 0);
}

export function getPrice() {
  return state.currentAnalysisPrice;
}

export function setProject(project) {
  state.currentProject = project;
}

export function getProject() {
  return state.currentProject;
}