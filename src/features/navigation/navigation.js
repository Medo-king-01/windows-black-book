import { $, $$ } from '../../utils/dom.js';
import { store } from '../../services/storage.js';
import { updateReadingProgress } from '../progress/progress.js';

export function createNavigation({ book, state, save, groupOf, order, normalize, esc, icon, parseRoute }) {
  const indexButton = $('#index-btn');
  let indexHidden = store.get('indexHidden', false);
  document.body.classList.toggle('index-hidden', indexHidden);

  function navItem(key) {
    const chapter = book.chapters[key];
    const done = state.read.has(key);
    const searchText = normalize(chapter.title + ' ' + chapter.sections.map((section) => section.title).join(' '));
    const nested = chapter.sections.length ? `
      <button class="nav-sections-toggle" type="button" data-sections-toggle="${key}" aria-expanded="false" aria-label="إظهار أقسام ${esc(chapter.short)}">${icon('chev')}</button>` : '';
    const sections = chapter.sections.length ? `
      <ul class="nav-sections" aria-label="أقسام ${esc(chapter.short)}">
        ${chapter.sections.map((section) => `<li data-search="${esc(normalize(section.title))}"><a class="nav-section-link" data-k="${key}" data-s="${section.id}" href="#/c/${key}/${section.id}">${esc(section.title)}</a></li>`).join('')}
      </ul>` : '';
    return `<li class="nav-chapter" data-k="${key}" data-search="${esc(searchText)}">
      <div class="nav-chapter-row">
        <a class="nav-chapter-link" href="#/c/${key}" data-k="${key}"><span class="n">${esc(chapter.num)}</span><span>${esc(chapter.short)}</span>
        <span class="done ${done ? 'on' : ''}" aria-label="${done ? 'مقروء' : ''}">${done ? icon('check') : ''}</span></a>${nested}
      </div>${sections}</li>`;
  }

  function favoriteSectionItem(favoriteKey) {
    const splitAt = favoriteKey.indexOf(':');
    const chapterKey = favoriteKey.slice(0, splitAt);
    const sectionId = favoriteKey.slice(splitAt + 1);
    const chapter = book.chapters[chapterKey];
    const section = chapter?.sections.find((item) => item.id === sectionId);
    if (!chapter || !section) return '';
    return `<li data-search="${esc(normalize(section.title + ' ' + chapter.short))}"><a class="nav-section-link favorite-section-link" data-k="${chapterKey}" data-s="${sectionId}" href="#/c/${chapterKey}/${sectionId}"><span class="n">${esc(chapter.num)}</span><span>${esc(section.title)}</span></a></li>`;
  }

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
    $$('.nav-list a[data-k]').forEach((link) => {
      const sameChapter = link.dataset.k === route.c;
      const sameSection = link.dataset.s ? link.dataset.s === route.s : !route.s;
      link.classList.toggle('active', sameChapter && sameSection);
    });
    $('#nav-home').classList.toggle('active', !route.c && !route.t);
    $$('.nav-typed-link').forEach((link) => {
      const href = link.getAttribute('href');
      const onIndex = href === '#/t' && !route.c && !route.page && (route.t || '') === '';
      link.classList.toggle('active', onIndex || (Boolean(route.t) && href === '#/t/' + route.t));
    });
    if (route.c) {
      const group = groupOf[route.c];
      const element = group && $(`.nav-group[data-group="${group.id}"]`);
      if (element && !element.classList.contains('open')) {
        element.classList.add('open');
        state.openGroups.add(group.id);
        save();
      }
      const sectionLink = route.s ? $(`.nav-section-link[data-k="${route.c}"][data-s="${route.s}"]`) : null;
      const chapterItem = sectionLink?.closest('.nav-chapter');
      if (chapterItem) chapterItem.classList.add('sections-open');
      const sectionToggle = chapterItem?.querySelector('[data-sections-toggle]');
      if (sectionToggle) sectionToggle.setAttribute('aria-expanded', 'true');
    }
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
    const favoriteChapters = [...state.fav].filter((key) => book.chapters[key]);
    const favoriteSections = [...state.favSections].filter((key) => {
      const splitAt = key.indexOf(':');
      return book.chapters[key.slice(0, splitAt)]?.sections.some((section) => section.id === key.slice(splitAt + 1));
    });
    const favoriteItems = [...favoriteChapters.map(navItem), ...favoriteSections.map(favoriteSectionItem)].join('');
    $('#nav-favs').innerHTML = favoriteItems ? `
      <div class="nav-group open" data-group="fav">
        <button type="button" aria-expanded="true">${icon('star')}<span>المفضلة</span><span class="count">${favoriteChapters.length + favoriteSections.length}</span></button>
        <ul class="nav-list">${favoriteItems}</ul>
      </div>` : '';
    $('#nav-groups').innerHTML = typedNav() + `<div class="nav-sep" role="presentation"><span>الفهرس الموضوعي — الفصول الأصلية</span></div>` + book.groups.map((group) => {
      const open = state.openGroups.has(group.id);
      const readCount = group.chapters.filter((key) => state.read.has(key)).length;
      return `<div class="nav-group ${open ? 'open' : ''}" data-group="${group.id}">
        <button type="button" aria-expanded="${open}">${icon(group.icon)}<span>${esc(group.title)}</span>
          <span class="count">${readCount}/${group.chapters.length}</span>${icon('chev', 'icon chev')}</button>
        <ul class="nav-list">${group.chapters.map(navItem).join('')}</ul>
      </div>`;
    }).join('');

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
    updateReadingProgress({ state, order });
    markActiveNav();
    applyFilter();
  }

  $('#side-filter').addEventListener('input', applyFilter);
  $('#menu-btn').addEventListener('click', () => setNav(!document.body.classList.contains('nav-open')));
  $('#scrim').addEventListener('click', () => setNav(false));
  $('#sidebar').addEventListener('click', (event) => { if (event.target.closest('a')) setNav(false); });
  indexButton?.addEventListener('click', toggleIndex);
  syncIndexButton();

  return { renderNav, markActiveNav, applyFilter, setNav, toggleIndex };
}
