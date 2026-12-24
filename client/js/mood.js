// What a line sounds like, so that the face that says it can agree.
const WORDS = {
  sad: /\b(sorry|alone|lonely|lost (him|her|them|it)|gone|miss(ed)? (him|her|them|you|it)|died|dead|grave|goodbye|farewell|cry|cried|crying|tears?|afraid|never came|forgot(ten)?|nobody (came|comes|asked)|too late|i cannot|i can't|please)\b/i,
  cross: /\b(how dare|get out|thief|thieves|enough|stop (that|it)|don't you|do not touch|put (it|that) down|ridiculous|nonsense|outrage|idiots?|fools?|liar|hands off|traitor|villain|i hate|unacceptable|disgraceful|who let)\b/i,
  glad: /\b(thank(s| you)|wonderful|welcome|lovely|delighted|marvel+ous|perfect|splendid|well done|good morning|happy|ha!|hah|hooray|brilliant|beautiful|excellent|my friend|congratulations|i knew it|you did it|bless)\b/i,
};
export function moodOf(m) { // reads the line the way an actor would
  const s = String(m || ''); if (WORDS.cross.test(s)) return 'cross'; if (/^(what|oh no|wait|help|run|look out|no)[!?]/i.test(s) || /[!?]{2}/.test(s) || /\b[A-Z]{4,}\b.*!/.test(s)) return 'shock';
  if (WORDS.glad.test(s)) return 'glad'; if (WORDS.sad.test(s) || /^(\.\.\.|…)/.test(s)) return 'sad'; return /!$/.test(s) && !/^[A-Z][^.!?]{0,12}!$/.test(s) ? 'glad' : 'calm';
}
