import { $, $$, fmt, esc } from '../../utils/dom.js';
import { createModal } from '../../components/modal.js';
import { normalize, highlightText } from '../../utils/text.js';

const SUGGESTIONS = ['DNS', 'SysMain', 'winget', 'CHKDSK', 'Get-Process', 'الشاشة الزرقاء', 'Nagle', 'BitLocker', 'Telemetry', 'WSL'];

export function createSearch({ book, order, parseRoute, scrollToId, setNav }) {
  let index = null;
  let scope = 'all';
  let selected = 0;
  let hits = [];
  const modal = createModal($('#search-modal'));

  function buildIndex() {
    index = [];
    const container = document.createElement('div');
    order.forEach((key) => {
      const chapter = book.chapters[key];
      container.innerHTML = chapter.html;
      let current = { c: key, id: '', t: chapter.short, x: '' };
      const flush = () => {
        if (current.x.trim() || current.id) {
          index.push({ ...current, n: normalize(current.t + ' ' + current.x), nt: normalize(current.t) });
        }
      };
      Array.from(container.children).forEach((element) => {
        if (/^H[3-6]$/.test(element.tagName)) {
          flush();
          current = { c: key, id: element.id, t: element.textContent.trim(), x: '' };
        } else {
          current.x += ' ' + element.textContent.replace(/\s+/g, ' ');
        }
      });
      flush();
    });
  }

  function renderScopes() {
    const scopes = [['all', 'الكل'], ...book.groups.map((group) => [group.id, group.title])];
    $('#search-scopes').innerHTML = scopes.map(([id, title]) =>
      `<button type="button" data-scope="${id}" aria-pressed="${scope === id}">${esc(title)}</button>`).join('');
    $$('#search-scopes button').forEach((button) => button.addEventListener('click', () => {
      scope = button.dataset.scope;
      renderScopes();
      doSearch();
      $('#search-input').focus();
    }));
  }

  function closeSearch() {
    modal.close();
  }

  function openSearch() {
    if (!index) buildIndex();
    renderScopes();
    modal.open();
    const input = $('#search-input');
    input.focus();
    input.select();
    doSearch();
  }

  function snippet(text, terms) {
    const normalized = normalize(text);
    let pos = -1;
    for (const term of terms) { pos = normalized.indexOf(term); if (pos >= 0) break; }
    const start = Math.max(0, pos - 60);
    const result = (start > 0 ? '…' : '') + text.slice(start, start + 220).trim() + (text.length > start + 220 ? '…' : '');
    return highlightText(result, terms, esc);
  }

  function doSearch() {
    const raw = $('#search-input').value.trim();
    const query = normalize(raw);
    const terms = query.split(/\s+/).filter(Boolean);
    const results = $('#results');
    if (!terms.length) {
      hits = [];
      results.innerHTML = `<div class="empty-state"><b>ابحث في ${fmt(index.length)} مقطعاً من الكتاب</b>جرّب إحدى الكلمات:<div class="suggest">${SUGGESTIONS.map((word) => `<button type="button" data-sg="${esc(word)}">${esc(word)}</button>`).join('')}</div></div>`;
      $$('[data-sg]', results).forEach((button) => button.addEventListener('click', () => {
        $('#search-input').value = button.dataset.sg;
        doSearch();
        $('#search-input').focus();
      }));
      $('#search-count').textContent = '';
      return;
    }

    const activeGroup = book.groups.find((group) => group.id === scope);
    const allowed = scope === 'all' || !activeGroup ? null : new Set(activeGroup.chapters);
    hits = [];
    for (const entry of index) {
      if (allowed && !allowed.has(entry.c)) continue;
      if (!terms.every((term) => entry.n.includes(term))) continue;
      let score = 0;
      terms.forEach((term) => {
        if (entry.nt.includes(term)) score += 10;
        score += Math.min(entry.n.split(term).length - 1, 6);
      });
      if (entry.nt.includes(query)) score += 15;
      if (!entry.id) score -= 2;
      hits.push({ entry, score });
    }
    hits.sort((a, b) => b.score - a.score);
    const shown = hits.slice(0, 60);
    selected = 0;
    $('#search-count').innerHTML = `<span class="mono">${fmt(hits.length)}</span>&nbsp;نتيجة`;
    if (!shown.length) {
      results.innerHTML = `<div class="empty-state"><b>لا توجد نتائج لـ «${esc(raw)}»</b>جرّب كلمة أقصر، أو اسم الأمر بالإنجليزية، أو وسّع النطاق إلى «الكل».</div>`;
      return;
    }
    results.innerHTML = shown.map(({ entry }, i) => {
      const chapter = book.chapters[entry.c];
      return `<a class="r" role="option" aria-selected="${i === 0}" href="#/c/${entry.c}${entry.id ? '/' + entry.id : ''}">
        <div class="rc"><span class="n">${esc(chapter.num)}</span><span>${esc(chapter.short)}</span></div>
        <div class="rt">${highlightText(entry.t, terms, esc)}</div>
        <div class="rx">${snippet(entry.x.trim(), terms)}</div></a>`;
    }).join('');
    $$('.r', results).forEach((link) => link.addEventListener('click', () => {
      closeSearch();
      const route = parseRoute();
      if (link.getAttribute('href') === location.hash) setTimeout(() => route.s && scrollToId(route.s, true), 30);
    }));
  }

  function moveSelection(delta) {
    const items = $$('#results .r');
    if (!items.length) return;
    selected = (selected + delta + items.length) % items.length;
    items.forEach((item, i) => item.setAttribute('aria-selected', String(i === selected)));
    items[selected].scrollIntoView({ block: 'nearest' });
  }

  let searchTimer;
  $('#search-input').addEventListener('input', () => {
    clearTimeout(searchTimer);
    searchTimer = setTimeout(doSearch, 90);
  });
  $('#search-input').addEventListener('keydown', (event) => {
    if (event.key === 'ArrowDown') { event.preventDefault(); moveSelection(1); }
    else if (event.key === 'ArrowUp') { event.preventDefault(); moveSelection(-1); }
    else if (event.key === 'Enter') {
      const item = $$('#results .r')[selected];
      if (item) { event.preventDefault(); item.click(); location.hash = item.getAttribute('href'); }
    }
  });
  $('#search-btn').addEventListener('click', openSearch);
  document.addEventListener('keydown', (event) => {
    const typing = /INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName);
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'k') { event.preventDefault(); openSearch(); }
    else if (event.key === '/' && !typing) { event.preventDefault(); openSearch(); }
    else if (event.key === 'Escape') {
      if ($('#search-modal').classList.contains('open')) closeSearch();
      else if (document.body.classList.contains('nav-open')) setNav(false);
    }
  });

  return { openSearch, closeSearch };
}
