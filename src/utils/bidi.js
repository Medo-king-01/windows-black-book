/* Mixed Arabic/Latin typography.
 *
 * Arabic is the paragraph direction of the whole book, so a Latin run inside an
 * Arabic sentence counts as a weak element for the bidi algorithm: the characters
 * around it (brackets, commas, the colon in "جذر C:") resolve against the Arabic
 * and jump to the other side, two Latin runs side by side swap places, and a run
 * that lands on a line break is pushed to the far end of the line.
 *
 * Commands, paths, registry keys, versions, ranges and URLs are the load-bearing
 * content of this book, so every Latin run is isolated instead:
 *
 *     <bdi class="lat" dir="ltr">driverquery /v</bdi>
 *
 * An isolate keeps its own left-to-right order and its own brackets, and the
 * Arabic around it stays right-to-left. A field whose whole value is Latin
 * (a command, a path, a URL) is also given dir="ltr" and left alignment so it
 * reads like the code blocks above it, while its Arabic label stays on the right.
 *
 * Runs never split a token: wrapping is offered at separators (space, / \ | ← →)
 * through <wbr>, and the CSS keeps long tokens whole.
 */

/* Strong left-to-right: Latin letters and digits. Digits are included so that a
   range such as 842–851 stays one run instead of two swapped ones. */
const STRONG_LTR = /[A-Za-z0-9\u00C0-\u024F]/;
/* Strong right-to-left: Hebrew and Arabic blocks. Arabic-Indic digits sit inside
   this range, which only means a run stops before them; they never start one. */
const STRONG_RTL = /[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFF]/;
/* Punctuation that belongs to the end of a Latin value (paths, switches, urls).
   A sentence period or a closing bracket is deliberately not here. */
const TRAILING = /[/\\_\-+=#>%:~^]/;
/* A separator inside a run is a legal place to wrap. */
const BREAK_AFTER = /([/\\|←→])/;

/* Blocks whose mixed Arabic text can have a long Latin piece lifted out of it. */
const LIFT_BLOCKS = '.tf dd, .tsimple-body, .tf dd li, .tcard li, td';
const LATIN_WORD = /[A-Za-z0-9]/;

/** A path, a command, a url or an English clause: too long to sit inside an Arabic
    sentence without dragging its direction around it. */
export function isLongLatin(segment) {
  const s = String(segment || '').trim();
  if (!s) return false;
  if (/^https?:\/\//i.test(s)) return true;
  if (/[\\/]/.test(s) && /[A-Za-z0-9]/.test(s)) return true;
  if (/[A-Za-z0-9]:[A-Za-z0-9]/.test(s)) return true;
  return s.split(/\s+/).filter((word) => LATIN_WORD.test(word)).length >= 3;
}

/* Elements whose text is a single left-to-right unit: never walked into. */
const ATOMIC = new Set(['PRE', 'CODE', 'KBD', 'SAMP', 'TEXTAREA', 'SCRIPT', 'STYLE', 'BDI', 'SVG']);
/* Of those, the ones that sit inline in a sentence and get isolated in place. */
const INLINE_ATOMIC = new Set(['CODE', 'KBD', 'SAMP']);
/* Inline wrappers that do not interrupt a run (a <mark> inside a highlighted
   search snippet must not split the Latin word it sits in). */
const TRANSPARENT = new Set(['A', 'ABBR', 'B', 'BR', 'CITE', 'DEL', 'EM', 'I', 'INS', 'MARK',
  'Q', 'S', 'SMALL', 'SPAN', 'STRONG', 'SUB', 'SUP', 'U', 'WBR']);
/* Values whose whole content can be laid out left-to-right: field values, table
   cells, the shortcut key cells and pills, a pill's own key, a breadcrumb segment.
   A cell that holds Arabic is left alone. */
const VALUE_BLOCKS = '.tf dd, .tsimple-body, .tf dd td, .tf dd th, .sc-table td, .sc-table th,'
  + ' .tpill, .tcard-head, .crumb, .crumbs, .breadcrumbs, .crumbs a, .crumbs span,'
  + ' .toc-item, .nav-item, .typed-card';
const SENTINEL = '\u05D0';

/** Ranges [start, end) of Latin runs inside a single string. */
export function ltrRuns(text) {
  const runs = [];
  const n = text.length;
  let i = 0;
  while (i < n) {
    if (!STRONG_LTR.test(text[i])) { i += 1; continue; }
    let j = i + 1;
    let end = i + 1; /* index just past the last strong character */
    while (j < n) {
      const ch = text[j];
      if (STRONG_LTR.test(ch)) { j += 1; end = j; continue; }
      if (STRONG_RTL.test(ch)) break;
      j += 1; /* neutral: part of the run only if a strong character follows */
    }
    while (end < j && TRAILING.test(text[end])) end += 1;
    runs.push([i, end]);
    i = end;
  }
  return runs;
}

/* Punctuation that stays with a Latin segment when it trails the segment. A
   closing bracket does not: in "(مؤشر على Rootkits)" it belongs to the Arabic
   around the word, and pulling it inside the isolate would mirror it wrong. */
const TAIL = /[^\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFF]/;
const OPENERS = { '(': ')', '[': ']', '{': '}' };

/** Maximal Latin segments of a mixed string: Latin letters and digits plus the
    punctuation that sits between or after them, up to the next Arabic letter.
    Each segment is one isolate; it is never split at a separator. */
export function latinSegments(text) {
  const segments = [];
  const n = text.length;
  let i = 0;
  while (i < n) {
    if (!STRONG_LTR.test(text[i])) { i += 1; continue; }
    let j = i;
    let last = i;
    while (j < n && !STRONG_RTL.test(text[j])) {
      if (STRONG_LTR.test(text[j])) last = j;
      j += 1;
    }
    /* the tail: punctuation after the last Latin character, up to the Arabic */
    let end = last + 1;
    let k = last + 1;
    while (k < n && !STRONG_RTL.test(text[k])) {
      const ch = text[k];
      if (/[)\]}]/.test(ch)) break;
      if (OPENERS[ch]) {
        const close = text.indexOf(OPENERS[ch], k);
        const inside = close === -1 ? '' : text.slice(k + 1, close);
        if (close === -1 || STRONG_RTL.test(inside)) break;
        k = close + 1;
        end = k;
        continue;
      }
      k += 1;
      end = k;
    }
    const segment = text.slice(i, end).replace(/\s+$/, '');
    if (segment) segments.push([i, i + segment.length]);
    i = Math.max(end, last + 1);
  }
  return segments;
}

/** True when the text is left-to-right only: no Arabic letter anywhere in it. */
export function isPureLtr(text) {
  return STRONG_LTR.test(text) && !STRONG_RTL.test(text);
}

function collectText(root) {
  const items = [];
  let brk = false;
  const visit = (parent) => {
    for (const node of parent.childNodes) {
      if (node.nodeType === 3) {
        if (node.nodeValue) { items.push({ node, text: node.nodeValue, brk }); brk = false; }
        continue;
      }
      if (node.nodeType !== 1) { brk = true; continue; }
      const tag = node.tagName.toUpperCase();
      const atomic = ATOMIC.has(tag) || node.classList.contains('lat')
        || node.getAttribute('data-bidi') === 'off' || node.hasAttribute('data-count');
      if (atomic) {
        /* inline <code>/<kbd> is one Latin unit: isolate it so it cannot swap
           with the Arabic word beside it or with another code span */
        if (INLINE_ATOMIC.has(tag) && isPureLtr(node.textContent || '')) {
          node.classList.add('lat-atomic');
          node.setAttribute('lang', 'en');
        }
        brk = true;
        continue;
      }
      const transparent = TRANSPARENT.has(tag) && !node.hasAttribute('dir');
      if (!transparent) brk = true;
      visit(node);
      if (!transparent) brk = true;
    }
  };
  visit(root);
  return items;
}

/* A text node that is left-to-right from end to end (a shortcut, a command, a
   path, a registry key, a version) is one value: isolating it token by token
   leaves its "+", "." and "-" outside the isolate, where the Arabic around it
   flips them. So the whole node becomes a single isolate and is never split. */
function wrapWholeLtrNodes(root) {
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  let wrapped = 0;
  for (const node of nodes) {
    const parent = node.parentNode;
    if (!parent || !node.nodeValue || !isPureLtr(node.nodeValue)) continue;
    const tag = parent.tagName ? parent.tagName.toUpperCase() : '';
    if (ATOMIC.has(tag) || (parent.closest && parent.closest('.lat, [data-bidi="off"]'))) continue;
    const bdi = document.createElement('bdi');
    bdi.className = 'lat lat-whole';
    bdi.setAttribute('dir', 'ltr');
    bdi.setAttribute('lang', 'en');
    parent.insertBefore(bdi, node);
    bdi.appendChild(node);
    addBreakPoints(bdi);
    wrapped += 1;
  }
  return wrapped;
}

/* "ملف C:\drivers_report.txt يحتوي قائمة التعريفات" reads better with the path on
   its own line: the Arabic sentence stays as it was and the Latin piece is moved
   below it as one left-to-right block. Short tokens (C:, Win + R, CMD, Windows 11)
   stay inline where they already read fine. */
function liftLongLatin(root) {
  const blocks = [];
  if (root.matches && root.matches(LIFT_BLOCKS)) blocks.push(root);
  if (root.querySelectorAll) blocks.push(...root.querySelectorAll(LIFT_BLOCKS));
  for (const block of blocks) {
    if (!STRONG_RTL.test(block.textContent || '')) continue;
    if (block.querySelector('.lat-block')) continue;
    const walker = document.createTreeWalker(block, NodeFilter.SHOW_TEXT);
    const nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    const lifted = [];
    for (const node of nodes) {
      const text = node.nodeValue || '';
      if (!STRONG_LTR.test(text) || !STRONG_RTL.test(text)) continue;
      const parent = node.parentNode;
      if (!parent || (parent.closest && parent.closest('pre, code, kbd, bdi, .lat'))) continue;
      const runs = ltrRuns(text);
      let out = text;
      for (let i = runs.length - 1; i >= 0; i -= 1) {
        const [start, end] = runs[i];
        const segment = text.slice(start, end).trim();
        if (!isLongLatin(segment)) continue;
        out = out.slice(0, start) + out.slice(end);
        lifted.unshift(segment);
      }
      if (lifted.length) node.nodeValue = out.replace(/[ \t]{2,}/g, ' ').replace(/ +$/gm, '');
    }
    for (const segment of lifted) {
      const line = document.createElement('span');
      line.className = 'lat-block' + (/[\\/:]/.test(segment) || /^https?:/i.test(segment) ? ' is-mono' : '');
      line.setAttribute('dir', 'ltr');
      line.setAttribute('lang', 'en');
      line.textContent = segment;
      block.appendChild(line);
    }
  }
}

function addBreakPoints(bdi) {
  const walker = document.createTreeWalker(bdi, NodeFilter.SHOW_TEXT);
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  for (const node of nodes) {
    const parts = node.nodeValue.split(BREAK_AFTER);
    if (parts.length < 3) continue;
    const fragment = document.createDocumentFragment();
    parts.forEach((part, i) => {
      if (part) fragment.appendChild(document.createTextNode(part));
      if (i % 2 === 1) fragment.appendChild(document.createElement('wbr'));
    });
    node.replaceWith(fragment);
  }
}

function wrapRun(startNode, startOffset, endNode, endOffset, text) {
  const range = document.createRange();
  range.setStart(startNode, startOffset);
  range.setEnd(endNode, endOffset);
  const bdi = document.createElement('bdi');
  bdi.className = 'lat';
  bdi.setAttribute('dir', 'ltr');
  bdi.setAttribute('lang', 'en');
  /* A short value with no spaces (a range, a version, a file name) is one piece:
     it must not be broken at a dash or a colon in the middle. */
  if (text.length <= 20 && !/\s/.test(text)) bdi.classList.add('lat-nb');
  bdi.appendChild(range.extractContents());
  range.insertNode(bdi);
  addBreakPoints(bdi);
}

function markValueBlocks(root) {
  const blocks = [];
  if (root.matches && root.matches(VALUE_BLOCKS)) blocks.push(root);
  if (root.querySelectorAll) blocks.push(...root.querySelectorAll(VALUE_BLOCKS));
  for (const el of blocks) {
    if (isPureLtr(el.textContent || '')) {
      el.setAttribute('dir', 'ltr');
      el.setAttribute('lang', 'en');
      el.classList.add('is-ltr');
    } else {
      el.removeAttribute('dir');
      el.removeAttribute('lang');
      el.classList.remove('is-ltr');
      if (STRONG_RTL.test(el.textContent || '')) el.setAttribute('lang', 'ar');
    }
  }
}

/* A four-column reference table of urls cannot shrink below the width of its own
   words on a phone. It scrolls inside its field (the pattern the book already
   uses for reference tables) instead of pushing the whole page sideways. */
function wrapWideTables(root) {
  const tables = [];
  if (root.matches && root.matches('table') && root.closest('.tf dd')) tables.push(root);
  if (root.querySelectorAll) tables.push(...root.querySelectorAll('.tf dd table'));
  for (const table of tables) {
    const parent = table.parentElement;
    if (!parent || parent.classList.contains('tbl-scroll')) continue;
    const box = document.createElement('div');
    box.className = 'tbl-scroll';
    parent.insertBefore(box, table);
    box.appendChild(table);
  }
}

/* A reference table on a phone becomes a stack of blocks: the first cell is the
   row's heading and every other cell reads "label: value" from the header row.
   The real table comes back at 481px and up (see the media query in typed.css). */
function stackTables(root) {
  const tables = [];
  if (root.matches && root.matches('table')) tables.push(root);
  if (root.querySelectorAll) tables.push(...root.querySelectorAll('table'));
  for (const table of tables) {
    if (table.classList.contains('stack')) continue;
    const headRow = table.querySelector('tr');
    const head = headRow ? [...headRow.cells].filter((cell) => cell.tagName === 'TH') : [];
    if (head.length < 2) continue;
    const labels = head.map((cell) => (cell.textContent || '').trim());
    for (const row of table.rows) {
      if (row.parentElement && row.parentElement.tagName === 'THEAD') continue;
      [...row.cells].forEach((cell, i) => { if (labels[i]) cell.setAttribute('data-label', labels[i]); });
    }
    table.classList.add('stack');
  }
}

/** Isolate every Latin run under `root` and mark whole-value LTR fields. */
export function applyBidi(root) {
  if (!root) return root;
  wrapWideTables(root);
  stackTables(root);
  /* pure-Latin values first: each one becomes a single unsplittable isolate */
  wrapWholeLtrNodes(root);
  liftLongLatin(root);
  const items = collectText(root);
  if (!items.length) { markValueBlocks(root); return root; }

  const chunks = [];
  const map = [];
  items.forEach((item, k) => {
    if (k > 0 && item.brk) { chunks.push(SENTINEL); map.push(null); }
    chunks.push(item.text);
    for (let o = 0; o < item.text.length; o += 1) map.push({ item, offset: o });
  });
  const stream = chunks.join('');
  if (!STRONG_LTR.test(stream)) { markValueBlocks(root); return root; }

  /* Backwards: wrapping a later run splits its text node, which leaves the
     offsets of every earlier run untouched. */
  const runs = latinSegments(stream);
  for (let r = runs.length - 1; r >= 0; r -= 1) {
    const [start, end] = runs[r];
    const from = map[start];
    const to = map[end - 1];
    if (!from || !to) continue;
    const startNode = from.item.node;
    const endNode = to.item.node;
    if (!startNode.parentNode || !endNode.parentNode) continue;
    wrapRun(startNode, from.offset, endNode, to.offset + 1, stream.slice(start, end));
  }
  markValueBlocks(root);
  return root;
}
