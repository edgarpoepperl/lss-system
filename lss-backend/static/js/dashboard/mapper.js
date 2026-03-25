export function mapAnswersToContext(answers) {

  return {
    pages: Number(answers.q_2 || 1),
    seo: answers.q_3 === 'yes' || answers.q_3 === true,
    website: answers.q_1 === 'yes' || answers.q_1 === true
  };

}