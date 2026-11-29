/* grade.js - answer normalisation and checking.
 * Works as a plain browser script (globals) and in Node (module.exports). */

function normalize(s) {
  if (s === null || s === undefined) return '';
  var t = String(s).trim().replace(/\s+/g, ' ').toLowerCase();
  // remove trailing . ! ? characters and any spaces around them
  t = t.replace(/\s*,\s*/g, ' ').replace(/\s+/g, ' ').trim(); // D11: commas ignored
  t = t.replace(/[\s.!?]+$/, '');
  t = t.replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss');
  t = t.replace(/[‘’]/g, "'").replace(/[“”„]/g, '"');
  return t;
}

function isCorrect(input, answers) {
  var given = normalize(input);
  if (given === '') return false;
  if (!answers) return false;
  if (!Array.isArray(answers)) answers = [answers];
  for (var i = 0; i < answers.length; i++) {
    if (normalize(answers[i]) === given) return true;
  }
  return false;
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = { normalize: normalize, isCorrect: isCorrect };
}
