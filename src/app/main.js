import { BOOK as B, order, groupOf } from '../services/book-data.js';
import { state, saveState as save } from './state.js';
import { store } from '../services/storage.js';
import { $, $$, fmt, esc, icon, reduceMotion } from '../utils/dom.js';
import { normalize } from '../utils/text.js';
import { createToast } from '../components/toast.js';
import { createNavigation } from '../features/navigation/navigation.js';
import { createSearch } from '../features/search/search.js';
import { createTyped } from '../features/typed/typed.js';
import { bindBookmarkButton, bindSectionBookmarkButton } from '../features/bookmarks/bookmarks.js';
import { initScrollProgress, updateReadingProgress } from '../features/progress/progress.js';
import { copyText, bindCodeCopyButtons } from '../features/clipboard/clipboard.js';
import { applyBidi } from '../utils/bidi.js';

/* الكتاب الأسود لنظام Windows — منطق الواجهة التفاعلية */
(() => {
  'use strict';
  const { renderNav, markActiveNav, setNav } = createNavigation({
    book: B, state, save, groupOf, order, normalize, esc, icon,
    parseRoute: () => parseRoute(),
  });
  const { toast } = createToast();
  const typedView = createTyped({ typed: B.typed || { sections: [], stats: {} }, toast });
  let search;
  let progressUI;
  let currentChapter = null;
  /* ---------------- theme + font ---------------- */
  function applyTheme(dark) {
    document.body.classList.toggle('dark-theme', dark);
    document.documentElement.classList.remove('pre-dark');
    $('#theme-btn').setAttribute('aria-pressed', String(dark));
    $('#theme-icon use').setAttribute('href', dark ? '#i-sun' : '#i-moon');
    $('#theme-label').textContent = dark ? 'فاتح' : 'داكن';
    try { localStorage.setItem('wbb-theme', dark ? 'dark' : 'light'); } catch (e) { /* ignore */ }
  }
  applyTheme((() => { try { return localStorage.getItem('wbb-theme') === 'dark'; } catch (e) { return false; } })());
  $('#theme-btn').addEventListener('click', () => applyTheme(!document.body.classList.contains('dark-theme')));

  const fontSteps = [15, 16, 17, 18, 20];
  function applyFont(px) {
    state.font = px;
    document.documentElement.style.setProperty('--reading-size', px + 'px');
    $('#font-label').textContent = px;
    store.set('font', px);
  }
  applyFont(fontSteps.includes(state.font) ? state.font : 16);
  $('#font-btn').addEventListener('click', () => {
    const i = fontSteps.indexOf(state.font);
    applyFont(fontSteps[(i + 1) % fontSteps.length]);
    toast('حجم خط القراءة: ' + state.font + 'px');
  });

  /* Every view goes through setView so mixed Arabic/Latin text is laid out the same
     way everywhere: Latin runs isolated, whole-Latin values left-to-right. */
  function setView(html) {
    const view = $('#view');
    view.innerHTML = html;
    applyBidi(view);
    return view;
  }

  /* The static chrome (brand name, version, toolbar labels, counters) is text too:
     it goes through the same layout once, so no Latin word in it is left bare. */
  applyBidi($('.topbar'));
  applyBidi($('#sidebar'));

  /* ---------------- routing ---------------- */
  function typedHref(chapterKey) {
    const sectionId = B.typed?.chapterMap?.[chapterKey];
    return sectionId ? `#/t/${sectionId}` : '#/t';
  }
  function parseRoute() {
    const rawHash = location.hash.replace(/^#\/?/, '');
    // A malformed percent-escape in a manually edited URL must not prevent the reader
    // from booting; treat it as an unknown route and fall back to the home view.
    let h;
    try { h = decodeURIComponent(rawHash); } catch { h = ''; }
    const parts = h.split('/').filter(Boolean);
    // Old topic chapters are no longer served: every #/c/<chapter> link redirects to the
    // typed section that now holds that chapter's content.
    if (parts[0] === 'c' && B.typed.chapterMap?.[parts[1]]) return { redirect: typedHref(parts[1]) };
    if (parts[0] === 't') return { c: '', s: '', t: parts[1] || '', card: parts[2] || '' };
    if (parts[0] === 'end') return { c: '', s: '', page: 'end' };
    return { c: '', s: parts[0] === 'home' ? parts[1] || '' : '' };
  }
  function route() {
    const r = parseRoute();
    if (r.redirect) { location.replace(r.redirect); return; }
    document.body.classList.toggle('reader-active', Boolean(r.c) || Boolean(r.t) || Boolean(r.page));
    if (r.page) {
      currentChapter = null;
      setView(typedView.renderPage(r.page));
      typedView.bind($('#view'));
      window.scrollTo({ top: 0, behavior: 'auto' });
      $('#progress-line').style.width = '0';
      markActiveNav();
      return;
    }
    if (r.t !== undefined) {
      currentChapter = null;
      renderTypedRoute(r.t, r.card);
      if (r.card) scrollToId('card-' + r.card, true);
      else window.scrollTo({ top: 0, behavior: 'auto' });
      markActiveNav();
      return;
    }
    currentChapter = null;
    renderHome();
    window.scrollTo({ top: 0, behavior: 'auto' });
    if (r.s) setTimeout(() => scrollToId(r.s, false), 50);
    markActiveNav();
  }
  function renderTypedRoute(id, cardId) {
    if (id && B.typed?.sections.some((section) => section.id === id)) {
      state.typedRead.add(id); save();
      updateReadingProgress({ state, order: B.typed.sections.map((section) => section.id), read: state.typedRead });
    }
    setView(id ? typedView.renderSection(id, cardId) : typedView.renderIndex());
    typedView.bind($('#view'));
    $('#progress-line').style.width = '0';
  }
  function scrollToId(id, flash) {
    const el = document.getElementById(id);
    if (!el) return;
    requestAnimationFrame(() => {
      el.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
      if (flash) { el.classList.remove('flash'); void el.offsetWidth; el.classList.add('flash'); }
    });
  }

  search = createSearch({ book: B, order, parseRoute, scrollToId, setNav });
  window.addEventListener('hashchange', route);

  /* ---------------- count-up (brand device) ---------------- */
  function countUp(root) {
    const els = $$('[data-count]', root);
    const run = (el) => {
      const target = +el.dataset.count;
      if (reduceMotion) { el.textContent = fmt(target); return; }
      const t0 = performance.now(), dur = 900;
      const tick = (t) => {
        const p = Math.min(1, (t - t0) / dur);
        const eased = 1 - Math.pow(1 - p, 3);
        el.textContent = fmt(Math.round(target * eased));
        if (p < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    };
    if (!('IntersectionObserver' in window)) return els.forEach(run);
    const io = new IntersectionObserver((entries) => entries.forEach((en) => {
      if (en.isIntersecting) { run(en.target); io.unobserve(en.target); }
    }), { threshold: 0.4 });
    els.forEach((el) => io.observe(el));
  }

  /* ---------------- home ---------------- */
  const BRUSH = 'M16 18C88 11 268 9 368 15C384 16 394 20 382 24C371 28 364 30 390 34C400 36 396 41 378 44C394 48 399 53 382 56C366 59 390 64 384 68C378 72 352 74 367 79C375 82 354 86 326 86C255 87 104 89 30 85C12 84 4 79 19 75C31 71 8 67 4 62C0 56 23 52 13 47C3 42 19 38 29 34C12 31 6 25 21 22C33 19 8 19 16 18Z';

  function renderHome() {
    const m = B.meta, st = B.stats;
    const started = state.typedRead.size > 0;
    const checksDone = m.checklist.filter((_, i) => state.checks[i]).length;
    document.title = 'الكتاب الأسود لنظام Windows — قارئ رقمي تفاعلي';
    setView(`
      <section class="hero rise">
        <div class="vignette-grid"></div>
        <div class="hero-grid">
          <div>
            <span class="pill"><span class="dot"></span>دليل شامل · Windows 10 &amp; 11 · من المبتدئ إلى المتقدم</span>
            <h1>الكتاب الأسود لنظام
              <span class="brush-word"><svg viewBox="0 0 400 90" preserveAspectRatio="none" class="brush-animate" aria-hidden="true"><path d="${BRUSH}" fill="#E52729"/></svg><span>Windows</span></span>
            </h1>
            <p class="lead">${esc(m.subtitle)} — من <em>الإعدادات الآمنة المدمجة</em> إلى الريجستري وPowerShell والشبكات والأمن، مع ${fmt(m.cliCards || 0)} بطاقة CLI وأدلة للبرامج والمواقع واختصارات لوحة المفاتيح. كل أجزاء الكتاب في مكان واحد، قابلة للبحث والتتبع.</p>
            <div class="hero-actions">
              <a class="btn primary" href="#/t">${icon('book')}${started ? 'تابع من حيث توقفت' : 'ابدأ القراءة'}</a>
              <button class="btn ghost" type="button" data-open-search>${icon('search')}ابحث في الدليل</button>
            </div>
            <div class="hero-meta">
              <span>الإصدار <b>${esc(m.version)}</b></span>
              <span>التوافق <b>${esc(m.compat)}</b></span>
              <span>آخر تحديث: ${esc(m.updated.split('|')[0].trim())}</span>
            </div>
          </div>
          <div class="ring" aria-hidden="true">
            <svg viewBox="0 0 240 240" class="circle-animate"><circle cx="120" cy="120" r="112" stroke="#E52729" stroke-width="5" fill="none"/><circle cx="120" cy="120" r="98" fill="#E52729"/></svg>
            <div class="inner"><span class="big" dir="ltr" lang="en" data-count="${B.typed.stats.sections}">${B.typed.stats.sections}</span><span class="cap">قسماً نوعياً</span></div>
          </div>
        </div>
      </section>

      <div class="stats">
        ${[['list', B.typed.stats.sections, 'قسماً نوعياً'], ['code', B.typed.stats.code, 'كتلة أوامر وكود'], ['table', B.typed.stats.tables, 'جدولاً مرجعياً'], ['check', state.typedRead.size, 'قسماً قرأته']]
          .map(([ic, n, l], i) => `<div class="card stat rise" style="--i:${i + 1}">${icon(ic)}<b data-count="${n}">0</b><span>${l}</span></div>`).join('')}
      </div>

      ${typedHomeBlock()}

      <div class="sec-h"><div><span class="tag">02 · BEFORE YOU START</span><h2>قبل أي تعديل</h2><p>إرشادات مرنة قبل التغييرات المؤثرة؛ ما يلزم منها يعتمد على الإجراء.</p></div></div>
      <div class="safety">
        <div class="card">
          <div class="warn-banner">${icon('alert')}<span>${esc(m.warning)}</span></div>
          <div class="check-head"><h3>فحوص السلامة الأساسية</h3><span class="chip ${checksDone === m.checklist.length ? 'teal' : ''}" id="check-chip"><span class="mono">${checksDone}/${m.checklist.length}</span></span></div>
          <ul class="checklist">${m.checklist.map((c, i) => `<li><label><input type="checkbox" data-check="${i}" ${state.checks[i] ? 'checked' : ''}><span>${linkify(c)}</span></label></li>`).join('')}</ul>
        </div>
        <div class="card">
          <div class="check-head"><h3>رموز التحذير المستخدمة</h3></div>
          <div class="legend">${m.legend.map((l) => `<div><span class="sym">${l.sym}</span><span>${esc(l.text)}</span></div>`).join('')}</div>
          <div class="check-head" style="margin-top:1.25rem"><h3>كيف تستخدم الدليل؟</h3></div>
          <div class="howto">${m.howto.map((h) => `<div>${linkify(h)}</div>`).join('')}</div>
        </div>
      </div>

      <div class="sec-h"><div><span class="tag">03 · DECISION MAP</span><h2>إلى أين تريد الذهاب؟</h2><p>اختر هدفك وانتقل مباشرة إلى القسم المناسب.</p></div></div>
      <div class="decisions">
        ${B.decisions.map((d, i) => `<div class="card decision rise" style="--i:${i}">
          <h3><span class="e">${d.emoji}</span>${esc(d.goal)}</h3>
          <div class="links">${[...new Set(d.to.map((t) => B.typed.chapterMap[t.c] || ''))].filter(Boolean).map((sectionId) => `<a href="#/t/${sectionId}">${esc(B.typed.sections.find((section) => section.id === sectionId)?.title || sectionId)}</a>`).join('')}</div>
        </div>`).join('')}
      </div>

      `);

    $$('[data-check]').forEach((cb) => cb.addEventListener('change', () => {
      state.checks[cb.dataset.check] = cb.checked;
      save();
      const n = m.checklist.filter((_, i) => state.checks[i]).length;
      const chip = $('#check-chip');
      chip.innerHTML = `<span class="mono">${n}/${m.checklist.length}</span>`;
      chip.classList.toggle('teal', n === m.checklist.length);
      if (n === m.checklist.length) toast('ممتاز! أكملت قائمة التحقق');
    }));
    $$('[data-open-search]').forEach((b) => b.addEventListener('click', search.openSearch));
    countUp($('#view'));
    $('#progress-line').style.width = '0';
  }

  function typedHomeBlock() {
    const t = B.typed;
    if (!t?.sections?.length) return '';
    return `<div class="sec-h"><div><span class="tag">01 · TYPE SECTIONS</span><h2>الفهرس النوعي</h2><p>المحتوى كله مرتباً بحسب نوع المادة: ${t.sections.length} أقسام و${fmt(t.stats.cards)} بطاقة، كل بطاقة تبدأ بشرح مبسّط «ببساطة» ثم الحقول التسعة.</p></div>
        <a class="btn ghost" href="#/end">${icon('book')}خاتمة الكتاب</a></div>
      <div class="typed-grid">
        ${t.sections.map((s, i) => `<a class="card typed-card" href="#/t/${s.id}" style="--i:${i}">
          <span class="typed-num mono">${String(i + 1).padStart(2, '0')}</span>
          <h3>${esc(s.title.replace(/^\d+\.\s*/, ''))}</h3>
          <p class="typed-simple">${esc(s.simple || s.desc)}</p>
          <div class="typed-meta"><span class="chip teal">${fmt(s.cards.length)} بطاقة</span><span class="chip mono">${fmt(s.words)} كلمة</span></div>
        </a>`).join('')}
      </div>`;
  }

  // turn "الجزء 25" / "الملحق ج" inside home strings into links
  function linkify(html) {
    return html
      .replace(/الجزء (\d{1,2})(?!\d)/g, (m0, n) => (B.typed.chapterMap?.['p' + n] ? `<a href="${typedHref('p' + n)}" style="text-decoration:underline;text-decoration-color:#E52729;text-underline-offset:4px">${m0}</a>` : m0))
      .replace(/الملحق ج/g, '<a href="#/c/appC" style="text-decoration:underline;text-decoration-color:#E52729;text-underline-offset:4px">الملحق ج</a>');
  }

  /* ---------------- boot ---------------- */
  progressUI = initScrollProgress({
    getCurrentChapter: () => currentChapter,
    getSections: () => [],
    state, save, reduceMotion,
  });
  renderNav();
  route();
})();
