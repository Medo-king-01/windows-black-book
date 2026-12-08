export function normalize(value) {
  return String(value).toLowerCase()
    .replace(/[\u064B-\u065F\u0670\u0640]/g, '')
    .replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه').replace(/ؤ/g, 'و').replace(/ئ/g, 'ي');
}

export function highlightText(text, terms, escapeHTML) {
  const source = String(text);
  const map = [], chars = [];
  for (let i = 0; i < source.length; i++) {
    const normalized = normalize(source[i]);
    if (normalized.length) { chars.push(normalized); map.push(i); }
  }
  const normalizedSource = chars.join('');
  const marks = new Array(source.length).fill(false);
  terms.forEach((term) => {
    if (!term) return;
    let pos = normalizedSource.indexOf(term);
    while (pos >= 0) {
      for (let j = pos; j < pos + term.length; j++) if (map[j] != null) marks[map[j]] = true;
      pos = normalizedSource.indexOf(term, pos + term.length);
    }
  });
  let output = '', open = false;
  for (let i = 0; i < source.length; i++) {
    if (marks[i] && !open) { output += '<mark>'; open = true; }
    if (!marks[i] && open) { output += '</mark>'; open = false; }
    output += escapeHTML(source[i]);
  }
  return output + (open ? '</mark>' : '');
}
