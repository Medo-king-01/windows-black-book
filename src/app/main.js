import { BOOK as B, order, groupOf, total } from '../services/book-data.js';
import { state, saveState as save } from './state.js';
import { store } from '../services/storage.js';
import { $, $$, fmt, esc, icon, reduceMotion } from '../utils/dom.js';
import { normalize } from '../utils/text.js';
import { createToast } from '../components/toast.js';
import { createNavigation } from '../features/navigation/navigation.js';
import { createSearch } from '../features/search/search.js';
import { createTyped } from '../features/typed/typed.js';
import { bindBookmarkButton, bindSectionBookmarkButton } from '../features/bookmarks/bookmarks.js';
import { initScrollProgress, restoreReadingPosition } from '../features/progress/progress.js';
import { copyText, bindCodeCopyButtons } from '../features/clipboard/clipboard.js';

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

  /* ---------------- routing ---------------- */
  function parseRoute() {
    const h = decodeURIComponent(location.hash.replace(/^#\/?/, ''));
    const parts = h.split('/').filter(Boolean);
    if (parts[0] === 'c' && B.chapters[parts[1]]) return { c: parts[1], s: parts[2] || '' };
    if (parts[0] === 't') return { c: '', s: '', t: parts[1] || '', card: parts[2] || '' };
    if (parts[0] === 'end') return { c: '', s: '', page: 'end' };
    return { c: '', s: parts[0] === 'home' ? parts[1] || '' : '' };
  }
  function route() {
    const r = parseRoute();
    document.body.classList.toggle('reader-active', Boolean(r.c) || Boolean(r.t) || Boolean(r.page));
    if (r.page) {
      currentChapter = null;
      $('#view').innerHTML = typedView.renderPage(r.page);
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
    if (r.c) {
      const changed = currentChapter !== r.c;
      if (changed) {
        renderChapter(r.c);
        currentChapter = r.c;
      }
      if (r.s) scrollToId(r.s, true);
      else if (changed && !restoreReadingPosition({ chapterKey: r.c, state })) {
        window.scrollTo({ top: 0, behavior: 'auto' });
      }
      progressUI?.updatePosition();
    } else {
      currentChapter = null;
      renderHome();
      window.scrollTo({ top: 0, behavior: 'auto' });
      if (r.s) setTimeout(() => scrollToId(r.s, false), 50);
    }
    markActiveNav();
  }
  function renderTypedRoute(id, cardId) {
    $('#view').innerHTML = id ? typedView.renderSection(id, cardId) : typedView.renderIndex();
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
    const firstUnread = order.find((k) => !state.read.has(k)) || order[0];
    const started = state.read.size > 0;
    const checksDone = m.checklist.filter((_, i) => state.checks[i]).length;
    document.title = 'الكتاب الأسود لنظام Windows — قارئ رقمي تفاعلي';
    $('#view').innerHTML = `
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
              <a class="btn primary" href="#/c/${firstUnread}">${icon('book')}${started ? 'تابع من حيث توقفت' : 'ابدأ القراءة'}</a>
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
            <div class="inner"><span class="big" data-count="${st.chapters}">${st.chapters}</span><span class="cap">جزءاً وملحقاً</span></div>
          </div>
        </div>
      </section>

      <div class="stats">
        ${[['list', st.sections, 'قسماً رئيسياً'], ['code', st.code, 'كتلة أوامر وكود'], ['table', st.tables, 'جدولاً مرجعياً'], ['check', state.read.size, 'جزءاً قرأته']]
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
          <div class="links">${d.to.map((t) => `<a href="#/c/${t.c}${t.s ? '/' + t.s : ''}">${esc(t.label)}</a>`).join('')}</div>
        </div>`).join('')}
      </div>

      <div class="sec-h"><div><span class="tag">04 · TOPIC INDEX</span><h2>الفهرس الموضوعي — الفصول الأصلية</h2><p>${B.groups.length} أبواب موضوعية تنظّم ${total} فصلاً وملحقاً. المسار القديم باقٍ ويعمل كما هو، والفهرس النوعي فوقه هو الأساس.</p></div></div>
      <div class="groups">
        ${B.groups.map((g, i) => {
          const done = g.chapters.filter((k) => state.read.has(k)).length;
          return `<article class="card group-card rise" style="--i:${i}">
            <header><span class="g-icon">${icon(g.icon)}</span><div><span class="g-index">الباب ${String(i + 1).padStart(2, '0')}</span><h3>${esc(g.title)}</h3><p>${esc(g.desc)}</p></div></header>
            <ol>${g.chapters.map((k) => { const c = B.chapters[k]; return `<li><a href="#/c/${k}" class="${state.read.has(k) ? 'read' : ''}"><span class="n">${esc(c.num)}</span><span>${esc(c.short)}</span></a></li>`; }).join('')}</ol>
            <div class="gbar"><div class="bar"><i style="width:${(done / g.chapters.length) * 100}%"></i></div><span class="mono">${done}/${g.chapters.length}</span></div>
          </article>`;
        }).join('')}
      </div>
      `;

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
      .replace(/الجزء (\d{1,2})(?!\d)/g, (m0, n) => (B.chapters['p' + n] ? `<a href="#/c/p${n}" style="text-decoration:underline;text-decoration-color:#E52729;text-underline-offset:4px">${m0}</a>` : m0))
      .replace(/الملحق ج/g, '<a href="#/c/appC" style="text-decoration:underline;text-decoration-color:#E52729;text-underline-offset:4px">الملحق ج</a>');
  }

  /* ---------------- chapter ---------------- */
  let spy;
  function renderChapter(k) {
    const c = B.chapters[k];
    const g = groupOf[k];
    const idx = order.indexOf(k);
    const prev = B.chapters[order[idx - 1]], next = B.chapters[order[idx + 1]];
    const mins = Math.max(1, Math.round(c.words / 180));
    const isRead = state.read.has(k), isFav = state.fav.has(k);
    const lvl = c.level || '';
    const lvlClass = /مبتدئ/.test(lvl) ? 'teal' : /متقدم/.test(lvl) && !/متوسط/.test(lvl) ? 'deep' : /متوسط/.test(lvl) ? 'amber' : '';
    document.title = `${c.short} — الكتاب الأسود لنظام Windows`;
    const tocItems = c.sections.map((s) => `<li><a href="#/c/${k}/${s.id}" data-id="${s.id}">${esc(s.title)}</a></li>`).join('');

    $('#view').innerHTML = `
      <nav class="crumbs" aria-label="مسار التنقل"><a href="#/">الرئيسية</a><span class="sep">/</span><span>${esc(g.title)}</span><span class="sep">/</span><span class="mono">${esc(c.num)}</span></nav>
      <header class="card ch-head rise">
        <div class="vignette-grid light"></div>
        <div class="ch-head-inner">
          <div class="ch-num">${esc(c.num)}</div>
          <div style="min-width:0;flex:1">
            <h1>${esc(c.short)}</h1>
            <p class="full">${esc(c.title)}</p>
            <div class="ch-meta">
              ${lvl ? `<span class="chip ${lvlClass}">المستوى: ${esc(lvl)}</span>` : ''}
              <span class="chip">${icon('clock')}<span class="mono">≈ ${mins}</span> دقيقة قراءة</span>
              ${c.sections.length ? `<span class="chip">${icon('list')}<span class="mono">${c.sections.length}</span> أقسام</span>` : ''}
              <span class="chip ink">${esc(g.title)}</span>
            </div>
            <div class="reader-position" role="status" aria-live="polite">
              <span class="reader-position-label" id="position-label">موضع القراءة: بداية الفصل</span>
              <div class="reader-position-track" aria-hidden="true"><i id="chapter-progress-meter"></i></div>
            </div>
            <div class="ch-actions">
              <button class="btn line" type="button" id="btn-read" aria-pressed="${isRead}">${icon('check')}<span>${isRead ? 'مقروء' : 'تحديد كمقروء'}</span></button>
              <button class="btn line" type="button" id="btn-fav" aria-pressed="${isFav}">${icon('star')}<span>${isFav ? 'في المفضلة' : 'أضف للمفضلة'}</span></button>
              <button class="btn line" type="button" id="btn-link">${icon('link')}<span>نسخ الرابط</span></button>
            </div>
          </div>
        </div>
      </header>
      ${c.sections.length ? `<details class="card toc-mobile"><summary>في هذا الجزء <span class="chip mono">${c.sections.length}</span></summary><ol>${tocItems}</ol></details>` : ''}
      <div class="ch-layout">
        <article class="prose" id="prose">${c.html}</article>
        ${c.sections.length ? `<aside class="toc" aria-label="أقسام هذا الجزء"><h4>${icon('list')}في هذا الجزء</h4><ol>${tocItems}</ol></aside>` : '<span></span>'}
      </div>
      <div class="card ch-done">
        <div><p>${isRead ? 'أنهيت هذا الجزء ✓' : 'وصلت لنهاية الجزء؟'}</p><span>${isRead ? 'يمكنك متابعة الجزء التالي.' : 'حدّده كمقروء ليظهر في تقدّمك.'}</span></div>
        <button class="btn ${isRead ? 'line' : 'primary'}" type="button" id="btn-read-2" aria-pressed="${isRead}">${icon('check')}${isRead ? 'إلغاء التحديد' : 'تحديد كمقروء'}</button>
      </div>
      <nav class="pager" aria-label="التنقل بين الأجزاء">
        ${prev ? `<a class="card prev" href="#/c/${prev.key}"><small>${icon('right')} السابق · <span class="mono">${esc(prev.num)}</span></small><strong>${esc(prev.short)}</strong></a>` : '<span class="empty"></span>'}
        ${next ? `<a class="card next" href="#/c/${next.key}"><small>التالي · <span class="mono">${esc(next.num)}</span> ${icon('left')}</small><strong>${esc(next.short)}</strong></a>` : '<span class="empty"></span>'}
      </nav>`;

    enhanceProse(k);
    const toggleRead = () => {
      state.read.has(k) ? state.read.delete(k) : state.read.add(k);
      save(); toast(state.read.has(k) ? 'تم تحديد الجزء كمقروء' : 'أُلغي تحديد القراءة');
      const y = window.scrollY; renderChapter(k); renderNav(); window.scrollTo(0, y);
    };
    $('#btn-read').addEventListener('click', toggleRead);
    $('#btn-read-2').addEventListener('click', toggleRead);
    bindBookmarkButton({ button: $('#btn-fav'), chapterKey: k, state, save, toast, renderNav });
    $('#btn-link').addEventListener('click', async () => toast((await copyText(location.href)) ? 'تم نسخ رابط الجزء' : 'تعذّر النسخ'));
    setupSpy();
  }

  function enhanceProse(k) {
    const prose = $('#prose');
    // numbered headings: wrap the leading number + add anchor
    $$('h3, h4', prose).forEach((h) => {
      const first = h.firstChild;
      if (first && first.nodeType === 3) {
        const m = first.textContent.match(/^\s*((?:م\.|ت\.)?\d+(?:\.\d+)*\.?)\s+/);
        if (m) {
          first.textContent = first.textContent.slice(m[0].length);
          const s = document.createElement('span'); s.className = 'hnum'; s.textContent = m[1].replace(/\.$/, '');
          if (/[\u0600-\u06FF]/.test(s.textContent)) s.style.direction = 'rtl';
          h.insertBefore(s, h.firstChild);
        }
      }
      const a = document.createElement('a');
      a.className = 'anchor'; a.href = `#/c/${k}/${h.id}`; a.textContent = '#'; a.setAttribute('aria-label', 'رابط القسم');
      h.appendChild(a);
      if (h.tagName === 'H3') {
        const favoriteButton = document.createElement('button');
        favoriteButton.type = 'button';
        favoriteButton.className = 'section-bookmark';
        bindSectionBookmarkButton({
          button: favoriteButton, chapterKey: k, sectionId: h.id, state, save, toast, renderNav,
        });
        h.appendChild(favoriteButton);
      }
    });
    // task lists inside chapters (persisted)
    $$('li.task input', prose).forEach((cb, i) => {
      const key = `${k}:${i}`;
      if (state.checks[key]) cb.checked = true;
      cb.addEventListener('change', () => { state.checks[key] = cb.checked; save(); });
      cb.closest('ul') && cb.closest('ul').classList.add('has-task');
    });
    bindCodeCopyButtons(prose, { toast });
  }

  function setupSpy() {
    if (spy) spy.disconnect();
    const links = $$('.toc a, .toc-mobile a');
    const heads = $$('#prose h3');
    if (!heads.length || !('IntersectionObserver' in window)) return;
    const visible = new Map();
    spy = new IntersectionObserver((entries) => {
      entries.forEach((e) => visible.set(e.target.id, e.isIntersecting));
      let active = null;
      for (const h of heads) {
        if (h.getBoundingClientRect().top < window.innerHeight * 0.35) active = h.id; else break;
      }
      links.forEach((a) => a.classList.toggle('active', a.dataset.id === active));
      const tl = $(`.toc a[data-id="${active}"]`);
      if (tl) { const toc = $('.toc'); const r = tl.offsetTop - toc.clientHeight / 2; if (Math.abs(toc.scrollTop - r) > 120) toc.scrollTop = r; }
    }, { rootMargin: '0px 0px -60% 0px', threshold: [0, 1] });
    heads.forEach((h) => spy.observe(h));
  }

  /* ---------------- boot ---------------- */
  progressUI = initScrollProgress({
    getCurrentChapter: () => currentChapter,
    getSections: (key) => B.chapters[key]?.sections || [],
    state, save, reduceMotion,
  });
  renderNav();
  route();
})();
