/* Section 6 (الاختصارات) grouped by the first key of the shortcut itself.
 *
 * Every card in that section is a table of shortcuts (one row per key combination),
 * so a card cannot be filed under a single key: the grouping unit is the shortcut
 * row, taken from the card's own table, and each row keeps a link back to the card
 * it came from. Content is not rewritten: the shortcut text and its function are
 * used exactly as the card holds them.
 */

const KNOWN = [
  [/^win(dows)?$/i, 'Win'],
  [/^ctrl|^control$/i, 'Ctrl'],
  [/^alt$/i, 'Alt'],
  [/^shift$/i, 'Shift'],
  [/^esc(ape)?$/i, 'Esc'],
  [/^(prtscn|print ?screen|prt ?sc)$/i, 'PrtScn'],
  [/^(pause|break)$/i, 'Pause/Break'],
  [/^(delete|del)$/i, 'Delete'],
  [/^(insert|ins)$/i, 'Insert'],
  [/^(tab)$/i, 'Tab'],
  [/^(home)$/i, 'Home'],
  [/^(end)$/i, 'End'],
  [/^(space)$/i, 'Space'],
  [/^f([1-9]|1[0-2])$/i, 'F1–F12'],
];
const OTHER = 'أخرى';
const ARABIC = /[\u0600-\u06FF]/;

/** The key a shortcut starts with, normalised to a group label. */
export function firstKey(shortcut) {
  const text = String(shortcut || '').replace(/`/g, '').trim();
  if (!text) return OTHER;
  const token = text.split(/\s*\+\s*/)[0].trim();
  if (!token) return OTHER;
  if (ARABIC.test(token)) return OTHER;
  for (const [pattern, label] of KNOWN) if (pattern.test(token)) return label;
  const latin = token.match(/^[A-Za-z][A-Za-z0-9]*/);
  if (latin) return latin[0][0].toUpperCase() + latin[0].slice(1);
  return OTHER;
}

/* Rows of the card's own shortcut table: | `Win + D` | إظهار/إخفاء سطح المكتب |
   Only a table whose header names الاختصار is read, so prose tables are ignored. */
export function cardShortcuts(card) {
  const rows = [];
  for (const field of card.fields || []) {
    const text = field.text || '';
    if (!text.includes('|')) continue;
    const lines = text.split('\n');
    let header = null;
    for (const line of lines) {
      const cells = line.trim().replace(/^\|/, '').replace(/\|$/, '').split('|').map((cell) => cell.trim());
      if (cells.length < 2) { header = null; continue; }
      if (!header) { header = cells; continue; }
      if (/^[-: ]+$/.test(cells.join(''))) continue;
      if (!/الاختصار/.test(header[0] || '')) { header = null; continue; }
      const shortcut = cells[0].replace(/`/g, '').trim();
      const action = cells[1].replace(/`/g, '').trim();
      if (shortcut && action) rows.push({ shortcut, action });
    }
  }
  if (rows.length) return rows;
  /* a card without a shortcut table still names one shortcut in its path field */
  const path = (card.fields || []).find((field) => field.name === 'الأمر أو المسار');
  const shortcut = (path?.text || '').replace(/`/g, '').split('(')[0].trim();
  return shortcut ? [{ shortcut, action: card.title }] : [];
}

/** Groups of shortcut rows, A-Z by key with «أخرى» last. */
export function groupShortcuts(section) {
  const items = [];
  for (const card of section.cards || []) {
    for (const row of cardShortcuts(card)) {
      items.push({ ...row, cardId: card.id, cardTitle: card.title, key: firstKey(row.shortcut) });
    }
  }
  const byKey = new Map();
  for (const item of items) {
    if (!byKey.has(item.key)) byKey.set(item.key, []);
    byKey.get(item.key).push(item);
  }
  const groups = [...byKey.entries()].map(([key, list]) => ({
    key: key === OTHER ? 'other' : key.toLowerCase().replace(/[^a-z0-9]+/g, '-'),
    label: key,
    items: list.sort((a, b) => a.shortcut.localeCompare(b.shortcut, 'en', { numeric: true })),
  }));
  return groups.sort((a, b) => {
    if (a.label === OTHER) return 1;
    if (b.label === OTHER) return -1;
    return a.label.localeCompare(b.label, 'en');
  });
}
