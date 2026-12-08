import { $, $$, esc, icon, fmt } from '../../utils/dom.js';
import { bindCodeCopyButtons } from '../clipboard/clipboard.js';
import { groupShortcuts } from './shortcut-groups.js';

/* Type-based sections: a plain-language line ("ببساطة") plus the nine approved fields.
   "ببساطة" is written for this edition and is not the book's own words; the nine
   fields below it are moved verbatim from the source. */
const FIELD_NOTE = {
  'ببساطة': 'شرح مبسّط مكتوب لإعداد النسخة النوعية: سطر يقول بيعمل إيه، وسطر يقول إمتى تحتاجه. ليس من نص الكتاب.',
  'القسم': 'القسم النوعي الذي تنتمي إليه البطاقة.',
  'نسخة ويندوز': 'الإصدار أو الإصدارات التي تنطبق عليها.',
  'مستوى الخطر': 'تقدير المصدر للخطر، أو علامة أن المصدر لا يذكره.',
  'المتطلبات': 'ما يلزم قبل التنفيذ: صلاحيات، أدوات، تهيئة.',
  'الخطوات': 'الشرح والخطوات كما وردت في المصدر.',
  'الأمر أو المسار': 'الأمر أو المسار الحرفي.',
  'النتيجة المتوقعة': 'ما يظهر بعد التنفيذ.',
  'التراجع': 'كيف تعود إلى الحالة السابقة.',
  'المصدر': 'المرجع أو مصدر المعلومة.',
};
const NINE = ['القسم', 'نسخة ويندوز', 'مستوى الخطر', 'المتطلبات', 'الخطوات', 'الأمر أو المسار', 'النتيجة المتوقعة', 'التراجع', 'المصدر'];
/* The shortcuts section is read by key, not by card: every card there is a table of
   shortcuts, so the section is grouped by the first key of each shortcut and each
   row links back to the card it came from. */
const GROUPED = 'shortcuts';

export function createTyped({ typed, toast }) {
  const byId = Object.fromEntries((typed.sections || []).map((s) => [s.id, s]));
  const all = typed.sections || [];
  const pages = Object.fromEntries((typed.pages || []).map((p) => [p.id, p]));
  const stats = typed.stats || { cards: 0, emptyFields: 0 };

  function pills(active) {
    return `<div class="typed-pills" aria-label="الأقسام النوعية">
      ${all.map((s) => `<a class="tpill ${s.id === active ? 'on' : ''}" href="#/t/${esc(s.id)}">${esc(s.title)}<span class="mono">${s.cards.length}</span></a>`).join('')}
    </div>`;
  }

  function fieldRow(field) {
    const note = FIELD_NOTE[field.name] ? ` title="${esc(FIELD_NOTE[field.name])}"` : '';
    const cls = field.marker ? ' is-empty is-marker' : field.empty ? ' is-empty' : '';
    const body = field.marker
      ? `<span class="tf-mark">${esc(field.text)}</span>`
      : field.empty ? '<span class="tf-none" aria-label="لا نص مصدر يقابل هذا الحقل">—</span>' : field.html;
    return `<div class="tf${cls}">
      <dt${note}>${esc(field.name)}</dt>
      <dd>${body}</dd>
    </div>`;
  }

  function cardHtml(card, i) {
    const simple = card.fields.find((f) => f.name === 'ببساطة');
    const nine = card.fields.filter((f) => f.name !== 'ببساطة');
    const router = card.kind === 'router';
    return `<article class="tcard${router ? ' is-router' : ''}" id="card-${esc(card.id)}" style="--i:${Math.min(i, 6)}">
      <header class="tcard-head">
        <div>
          <span class="tcard-id mono">${esc(card.id)}</span>
          <h3>${esc(card.title)}</h3>
          <p class="tcard-origin">${esc(card.origin)}</p>
        </div>
        <span class="tcard-empty ${card.filled === 9 ? 'full' : ''}" title="حقول معبّاة من التسعة">
          ${icon('grid')}<span class="mono">${card.filled}/9</span>
        </span>
      </header>
      ${router ? '<p class="tcard-router">ابدأ من هنا — المسار مكتوب في خانة «الأمر أو المسار».</p>' : ''}
      ${simple && simple.text ? `<div class="tsimple">
        <span class="tsimple-tag" title="${esc(FIELD_NOTE['ببساطة'])}">${icon('tip')}ببساطة — شرح مبسّط</span>
        <div class="tsimple-body">${simple.html}</div>
      </div>` : ''}
      <dl class="tfields">${nine.map(fieldRow).join('')}</dl>
    </article>`;
  }

  function renderIndex() {
    document.title = 'الأقسام النوعية — الكتاب الأسود لنظام Windows';
    return `
      <nav class="crumbs" aria-label="مسار التنقل"><a href="#/">الرئيسية</a><span class="sep">/</span><span>الأقسام النوعية</span></nav>
      <header class="card typed-head">
        <span class="tag">TYPE SECTIONS</span>
        <h1>الأقسام النوعية الاثنا عشر</h1>
        <p class="lead">المحتوى مُعاد ترتيبه بحسب نوع المادة لا بحسب موضوع الفصل: كل بطاقة تبدأ بشرح مبسّط «ببساطة»، ثم الحقول التسعة نفسها، فتقارن الأوامر بالأوامر والإعدادات بالإعدادات.</p>
        <div class="typed-chips">
          <span class="chip">${icon('layers')}<span class="mono">${all.length}</span> أقسام</span>
          <span class="chip">${icon('grid')}<span class="mono">${fmt(stats.cards)}</span> بطاقة</span>
          <span class="chip">${icon('tip')}<span class="mono">${fmt(stats.simple || stats.cards)}</span> شرح «ببساطة»</span>
        </div>
      </header>
      <div class="typed-grid">
        ${all.map((s, i) => `<a class="card typed-card" href="#/t/${esc(s.id)}" style="--i:${i}">
          <span class="typed-num mono">${String(i + 1).padStart(2, '0')}</span>
          <h3>${esc(s.title.replace(/^\d+\.\s*/, ''))}</h3>
          <p class="typed-simple">${esc(s.simple)}</p>
          <div class="typed-meta">
            <span class="chip teal">${fmt(s.cards.length)} بطاقة</span>
            <span class="chip mono">${fmt(s.words)} كلمة</span>
          </div>
        </a>`).join('')}
      </div>`;
  }

  function toc(section) {
    if (section.cards.length < 6) return '';
    return `<details class="typed-toc" open>
      <summary>فهرس بطاقات هذا القسم <span class="mono">${fmt(section.cards.length)}</span></summary>
      <ol>${section.cards.map((c) => `<li><a href="#/t/${esc(section.id)}/${esc(c.id)}">${esc(c.title)}</a><span class="mono">${c.filled}/9</span></li>`).join('')}</ol>
    </details>`;
  }

  function groupedCards(section, focus) {
    const groups = groupShortcuts(section);
    const total = groups.reduce((n, group) => n + group.items.length, 0);
    const pills = `<nav class="typed-pills sc-jump" aria-label="مجموعات المفاتيح">
      ${groups.map((group) => `<button type="button" class="tpill sc-pill" data-sc-jump="${esc(group.key)}">${esc(group.label)}<span class="mono">${group.items.length}</span></button>`).join('')}
    </nav>`;
    const blocks = groups.map((group) => `
      <section class="sc-group" id="sc-${esc(group.key)}" aria-labelledby="sc-h-${esc(group.key)}">
        <h2 class="sc-group-h" id="sc-h-${esc(group.key)}">${esc(group.label)}<span class="mono">${group.items.length}</span></h2>
        <div class="tbl-scroll">
          <table class="sc-table">
            <thead><tr><th>الاختصار</th><th>الوظيفة</th><th>البطاقة</th></tr></thead>
            <tbody>${group.items.map((item) => `<tr>
              <td class="sc-key"><span class="mono">${esc(item.shortcut)}</span></td>
              <td>${esc(item.action)}</td>
              <td class="sc-src"><a href="#/t/${esc(section.id)}/${esc(item.cardId)}" title="${esc(item.cardId)}">${esc(item.cardTitle)}</a></td>
            </tr>`).join('')}</tbody>
          </table>
        </div>
      </section>`).join('');
    const focused = focus ? `<div class="sc-focus">
        ${cardHtml(focus, 0)}
        <p class="sc-focus-note">هذه البطاقة كما وردت في الكتاب — <a href="#/t/${esc(section.id)}">كل مجموعات المفاتيح</a></p>
      </div>` : '';
    return { html: `${focused}${pills}${blocks}`, groups, total };
  }

  function renderSection(id, cardId) {
    const section = byId[id];
    if (!section) return renderIndex();
    document.title = `${section.title} — الكتاب الأسود لنظام Windows`;
    const filled = section.cards.reduce((n, c) => n + c.filled, 0);
    const markers = section.cards.reduce((n, c) => n + c.markers, 0);
    const grouped = section.id === GROUPED;
    const focus = grouped && cardId ? section.cards.find((card) => card.id === cardId) : null;
    const groupedView = grouped ? groupedCards(section, focus) : null;
    return `
      <nav class="crumbs" aria-label="مسار التنقل"><a href="#/">الرئيسية</a><span class="sep">/</span><a href="#/t">الأقسام النوعية</a><span class="sep">/</span><span>${esc(section.title)}</span></nav>
      ${pills(id)}
      <header class="card typed-head">
        <span class="tag">TYPE SECTION</span>
        <h1>${esc(section.title)}</h1>
        <p class="lead typed-simple-lead">${esc(section.simple)}</p>
        <p class="typed-desc">${grouped ? `هذا القسم مقسّم على أول مفتاح في الاختصار: ${fmt(groupedView.total)} اختصاراً في ${fmt(groupedView.groups.length)} مجموعات، وكل صف رابط إلى بطاقته الأصلية.` : esc(section.desc)}</p>
        <div class="typed-chips">
          <span class="chip">${icon('grid')}<span class="mono">${fmt(section.cards.length)}</span> بطاقة</span>
          <span class="chip">${icon('code')}<span class="mono">${fmt(section.words)}</span> كلمة</span>
          <span class="chip teal">${icon('check')}<span class="mono">${fmt(filled)}</span> حقل معبّى</span>
          <span class="chip amber">${icon('alert')}<span class="mono">${fmt(markers)}</span> حقل بعلامة</span>
        </div>
        <p class="typed-legend">«ببساطة» شرح مكتوب لإعداد النسخة النوعية. الحقول التسعة بعده منقولة من نص الكتاب: ${NINE.map((f) => `<span class="mono">${esc(f)}</span>`).join(' · ')}. الحقل بعلامة رمادية معناه أن المصدر لا يذكره أو أن الحقل لا ينطبق على هذا النوع، ولم تُخترع له قيمة.</p>
      </header>
      ${grouped ? groupedView.html : `${toc(section)}
      <div class="typed-list">
        ${section.cards.map(cardHtml).join('')}
      </div>`}`;
  }

  function renderPage(id) {
    const page = pages[id];
    if (!page) return renderIndex();
    document.title = `${page.title} — الكتاب الأسود لنظام Windows`;
    return `
      <nav class="crumbs" aria-label="مسار التنقل"><a href="#/">الرئيسية</a><span class="sep">/</span><span>${esc(page.title)}</span></nav>
      <article class="card typed-head typed-end">
        <span class="tag">END PAGE</span>
        <h1>${esc(page.title)}</h1>
        <div class="typed-end-body">${page.html}</div>
        <div class="typed-chips"><a class="btn primary" href="#/t">${icon('layers')}الأقسام النوعية</a><a class="btn" href="#/">${icon('book')}الرئيسية</a></div>
      </article>`;
  }

  function bind(root) {
    bindCodeCopyButtons(root, { toast });
    $$('[data-sc-jump]', root).forEach((button) => button.addEventListener('click', () => {
      const target = document.getElementById(`sc-${button.dataset.scJump}`);
      if (!target) return;
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      $$('[data-sc-jump]', root).forEach((other) => other.classList.toggle('on', other === button));
    }));
  }

  return { renderIndex, renderSection, renderPage, bind, byId, has: (id) => Boolean(byId[id]), hasPage: (id) => Boolean(pages[id]) };
}
