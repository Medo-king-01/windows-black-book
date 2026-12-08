import { $, $$ } from '../../utils/dom.js';
import { applyBidi } from '../../utils/bidi.js';
import { store } from '../../services/storage.js';
import { updateReadingProgress } from '../progress/progress.js';

export function createNavigation({ book, state, save, groupOf, order, normalize, esc, icon, parseRoute }) {
  const indexButton = $('#index-btn');
  let indexHidden = store.get('indexHidden', false);
  document.body.classList.toggle('index-hidden', indexHidden);

  function typedNav() {
    const typed = book.typed;
    if (!typed?.sections?.length) return '';
    const open = store.get('typedOpen', true) || state.openGroups.has('typed');
    const index = `<li class="nav-typed nav-typed-index" data-search="فهرس الأقسام النوعية"><a class="nav-typed-link" href="#/t">
      <span class="n">${icon('layers')}</span><span>فهرس الأقسام</span><span class="mono">${typed.stats.cards}</span></a></li>`;
    return `<div class="nav-group ${open ? 'open' : ''}" data-group="typed">
      <button type="button" aria-expanded="${open}">${icon('layers')}<span>الأقسام النوعية</span>
        <span class="count">${typed.stats.cards}</span>${icon('chev', 'icon chev')}</button>
      <ul class="nav-list">${index}${typed.sections.map((section, i) => `<li class="nav-typed" data-search="${esc(normalize(section.title + ' ' + (section.simple || '')))}">
        <a class="nav-typed-link" href="#/t/${section.id}" title="${esc(section.simple || '')}"><span class="n">${String(i + 1).padStart(2, '0')}</span><span>${esc(section.title.replace(/^\d+\.\s*/, ''))}</span><span class="mono">${section.cards.length}</span></a></li>`).join('')}</ul>
    </div>`;
  }

  function markActiveNav() {
    const route = parseRoute();
    $('#nav-home').classList.toggle('active', !route.c && !route.t);
    $$('.nav-typed-link').forEach((link) => {
      const href = link.getAttribute('href');
      const onIndex = href === '#/t' && !route.c && !route.page && (route.t || '') === '';
      link.classList.toggle('active', onIndex || (Boolean(route.t) && href === '#/t/' + route.t));
    });
  }

  function applyFilter() {
    const query = normalize($('#side-filter').value.trim());
    const sidebar = $('#sidebar');
    sidebar.classList.toggle('filtering', !!query);
    $$('.nav-group').forEach((group) => {
      let anyMatch = false;
      $$('.nav-chapter', group).forEach((chapter) => {
        const ownMatch = !query || chapter.dataset.search.includes(query);
        const sectionItems = $$(':scope > .nav-sections > li', chapter);
        let sectionMatch = false;
        sectionItems.forEach((item) => {
          const match = !query || (item.dataset.search || '').includes(query);
          item.classList.toggle('hide', !match);
          if (match) sectionMatch = true;
        });
        const show = ownMatch || sectionMatch;
        chapter.classList.toggle('hide', !show);
        if (query && sectionMatch && !ownMatch) chapter.classList.add('sections-open');
        if (show) anyMatch = true;
      });
      $$(':scope > .nav-list > li:not(.nav-chapter)', group).forEach((item) => {
        const match = !query || (item.dataset.search || '').includes(query);
        item.classList.toggle('hide', !match);
        if (match) anyMatch = true;
      });
      group.classList.toggle('hide', !anyMatch);
    });
  }

  function setNav(open) {
    document.body.classList.toggle('nav-open', open);
    $('#menu-btn').setAttribute('aria-expanded', String(open));
  }

  function syncIndexButton() {
    if (!indexButton) return;
    indexButton.setAttribute('aria-pressed', String(!indexHidden));
    indexButton.setAttribute('aria-label', indexHidden ? 'إظهار فهرس الكتاب' : 'إخفاء فهرس الكتاب');
    indexButton.title = indexHidden ? 'إظهار الفهرس' : 'إخفاء الفهرس';
  }

  function toggleIndex() {
    if (window.matchMedia('(max-width: 980px)').matches) {
      setNav(!document.body.classList.contains('nav-open'));
      return;
    }
    indexHidden = !indexHidden;
    document.body.classList.toggle('index-hidden', indexHidden);
    store.set('indexHidden', indexHidden);
    syncIndexButton();
  }

  function renderNav() {
    // Favourites were chapter-based; the site serves typed sections only now.
    $('#nav-favs').innerHTML = '';
    // Navigation surfaces the typed sections only. The topic chapters stay reachable
    // by direct route (#/c/<chapter>), they just get no nav entry.
    $('#nav-groups').innerHTML = typedNav();

    $$('.nav-group > button').forEach((button) => button.addEventListener('click', () => {
      const groupElement = button.parentElement;
      const id = groupElement.dataset.group;
      groupElement.classList.toggle('open');
      button.setAttribute('aria-expanded', String(groupElement.classList.contains('open')));
      if (id !== 'fav') {
        groupElement.classList.contains('open') ? state.openGroups.add(id) : state.openGroups.delete(id);
        if (id === 'typed') store.set('typedOpen', groupElement.classList.contains('open'));
        save();
      }
    }));
    $$('[data-sections-toggle]').forEach((button) => button.addEventListener('click', () => {
      const item = button.closest('.nav-chapter');
      const open = item.classList.toggle('sections-open');
      button.setAttribute('aria-expanded', String(open));
    }));
    updateReadingProgress({ state, order: book.typed.sections.map((section) => section.id), read: state.typedRead });
    markActiveNav();
    applyFilter();
    applyBidi($('#sidebar'));
  }

  $('#side-filter').addEventListener('input', applyFilter);
  $('#menu-btn').addEventListener('click', () => setNav(!document.body.classList.contains('nav-open')));
  $('#scrim').addEventListener('click', () => setNav(false));
  $('#sidebar').addEventListener('click', (event) => { if (event.target.closest('a')) setNav(false); });
  indexButton?.addEventListener('click', toggleIndex);
  syncIndexButton();

  return { renderNav, markActiveNav, applyFilter, setNav, toggleIndex };
}
