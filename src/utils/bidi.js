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

/* Elements whose text is a single left-to-right unit: never walked into. */
const ATOMIC = new Set(['PRE', 'CODE', 'KBD', 'SAMP', 'TEXTAREA', 'SCRIPT', 'STYLE', 'BDI', 'SVG']);
/* Of those, the ones that sit inline in a sentence and get isolated in place. */
const INLINE_ATOMIC = new Set(['CODE', 'KBD', 'SAMP']);
/* Inline wrappers that do not interrupt a run (a <mark> inside a highlighted
   search snippet must not split the Latin word it sits in). */
const TRANSPARENT = new Set(['A', 'ABBR', 'B', 'BR', 'CITE', 'DEL', 'EM', 'I', 'INS', 'MARK',
  'Q', 'S', 'SMALL', 'SPAN', 'STRONG', 'SUB', 'SUP', 'U', 'WBR']);
/* Fields whose whole value can be laid out left-to-right. */
const VALUE_BLOCKS = '.tf dd, .tsimple-body';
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
        if (INLINE_ATOMIC.has(tag) && isPureLtr(node.textContent || '')) node.classList.add('lat-atomic');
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
      el.classList.add('is-ltr');
    } else {
      el.removeAttribute('dir');
      el.classList.remove('is-ltr');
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

/** Isolate every Latin run under `root` and mark whole-value LTR fields. */
export function applyBidi(root) {
  if (!root) return root;
  wrapWideTables(root);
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
  const runs = ltrRuns(stream);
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
