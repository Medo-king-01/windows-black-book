import { $, $$, esc, icon, fmt } from '../../utils/dom.js';
import { bindCodeCopyButtons } from '../clipboard/clipboard.js';

/* Type-based sections: every card carries the same nine approved fields. */
const FIELD_NOTE = {
  'القسم': 'القسم النوعي الذي تنتمي إليه البطاقة.',
  'نسخة ويندوز': 'الإصدار أو الإصدارات التي تنطبق عليها.',
  'مستوى الخطر': 'تقدير المصدر للخطر.',
  'المتطلبات': 'ما يلزم قبل التنفيذ: صلاحيات، أدوات، تهيئة.',
  'الخطوات': 'الشرح والخطوات كما وردت في المصدر.',
  'الأمر أو المسار': 'الأمر أو المسار الحرفي.',
  'النتيجة المتوقعة': 'ما يظهر بعد التنفيذ.',
  'التراجع': 'كيف تعود إلى الحالة السابقة.',
  'المصدر': 'المرجع أو مصدر المعلومة.',
};

export function createTyped({ typed, toast }) {
  const byId = Object.fromEntries((typed.sections || []).map((s) => [s.id, s]));
  const all = typed.sections || [];
  const stats = typed.stats || { cards: 0, emptyFields: 0 };

  function pills(active) {
    return `<div class="typed-pills" aria-label="الأقسام النوعية">
      ${all.map((s) => `<a class="tpill ${s.id === active ? 'on' : ''} ${s.converted ? '' : 'soon'}"
        href="#/t/${esc(s.id)}">${esc(s.title)}${s.converted ? `<span class="mono">${s.cards.length}</span>` : '<span class="soon-tag">قريباً</span>'}</a>`).join('')}
    </div>`;
  }

  function fieldRow(field) {
    const note = FIELD_NOTE[field.name] ? ` title="${esc(FIELD_NOTE[field.name])}"` : '';
    return `<div class="tf${field.empty ? ' is-empty' : ''}">
      <dt${note}>${esc(field.name)}</dt>
      <dd>${field.empty ? '<span class="tf-none" aria-label="لا نص مصدر يقابل هذا الحقل">—</span>' : field.html}</dd>
    </div>`;
  }

  function cardHtml(card, i) {
    return `<article class="tcard" id="card-${esc(card.id)}" style="--i:${Math.min(i, 6)}">
      <header class="tcard-head">
        <div>
          <span class="tcard-id mono">${esc(card.id)}</span>
          <h3>${esc(card.title)}</h3>
          <p class="tcard-origin">${esc(card.origin)}</p>
        </div>
        <span class="tcard-empty ${card.empty ? '' : 'full'}" title="حقول فارغة في هذه البطاقة">
          ${icon('grid')}<span class="mono">${card.empty}/9</span>
        </span>
      </header>
      <dl class="tfields">${card.fields.map(fieldRow).join('')}</dl>
    </article>`;
  }

  function renderIndex() {
    document.title = 'الأقسام النوعية — الكتاب الأسود لنظام Windows';
    return `
      <nav class="crumbs" aria-label="مسار التنقل"><a href="#/">الرئيسية</a><span class="sep">/</span><span>الأقسام النوعية</span></nav>
      <header class="card typed-head">
        <span class="tag">TYPE SECTIONS</span>
        <h1>الأقسام النوعية الأحد عشر</h1>
        <p class="lead">المحتوى مُعاد ترتيبه بحسب نوع المادة لا بحسب موضوع الفصل: كل بطاقة تحمل الحقول التسعة نفسها، فتقارن الأوامر بالأوامر والإعدادات بالإعدادات.</p>
        <div class="typed-chips">
          <span class="chip">${icon('layers')}<span class="mono">${all.length}</span> أقسام</span>
          <span class="chip">${icon('grid')}<span class="mono">${fmt(stats.cards)}</span> بطاقة محوَّلة</span>
          <span class="chip">${icon('check')}<span class="mono">${stats.converted || 0}</span> قسم مكتمل</span>
        </div>
      </header>
      <div class="typed-grid">
        ${all.map((s, i) => `<a class="card typed-card ${s.converted ? '' : 'soon'}" href="#/t/${esc(s.id)}" style="--i:${i}">
          <span class="typed-num mono">${String(i + 1).padStart(2, '0')}</span>
          <h3>${esc(s.title.replace(/^\d+\.\s*/, ''))}</h3>
          <p>${esc(s.desc)}</p>
          <div class="typed-meta">
            ${s.converted ? `<span class="chip teal">${fmt(s.cards.length)} بطاقة</span><span class="chip mono">${fmt(s.words)} كلمة</span>` : '<span class="chip">لم يُحوَّل بعد</span>'}
          </div>
        </a>`).join('')}
      </div>`;
  }

  function renderSection(id, cardId) {
    const section = byId[id];
    if (!section) return renderIndex();
    document.title = `${section.title} — الكتاب الأسود لنظام Windows`;
    if (!section.converted) {
      return `
        <nav class="crumbs" aria-label="مسار التنقل"><a href="#/">الرئيسية</a><span class="sep">/</span><a href="#/t">الأقسام النوعية</a><span class="sep">/</span><span>${esc(section.title)}</span></nav>
        ${pills(id)}
        <header class="card typed-head">
          <span class="tag">TYPE SECTION</span>
          <h1>${esc(section.title)}</h1>
          <p class="lead">${esc(section.desc)}</p>
          <p class="typed-soon">لم تُحوَّل بطاقات هذا القسم بعد. النموذج العامل المتاح الآن هو قسم «الأوامر».</p>
          <div class="typed-chips"><a class="btn primary" href="#/t/commands">${icon('terminal')}افتح قسم الأوامر</a></div>
        </header>`;
    }
    const empties = section.empty;
    return `
      <nav class="crumbs" aria-label="مسار التنقل"><a href="#/">الرئيسية</a><span class="sep">/</span><a href="#/t">الأقسام النوعية</a><span class="sep">/</span><span>${esc(section.title)}</span></nav>
      ${pills(id)}
      <header class="card typed-head">
        <span class="tag">TYPE SECTION</span>
        <h1>${esc(section.title)}</h1>
        <p class="lead">${esc(section.desc)}</p>
        <div class="typed-chips">
          <span class="chip">${icon('grid')}<span class="mono">${fmt(section.cards.length)}</span> بطاقة</span>
          <span class="chip">${icon('code')}<span class="mono">${fmt(section.words)}</span> كلمة</span>
          <span class="chip ${empties ? 'amber' : 'teal'}">${icon('alert')}<span class="mono">${fmt(empties)}</span> حقل فارغ</span>
          <span class="chip ink">المصدر: content/typed/03-commands.md</span>
        </div>
        <p class="typed-legend">الحقول التسعة بالترتيب: ${section.cards[0].fields.map((f) => `<span class="mono">${esc(f.name)}</span>`).join(' · ')}. الحقل الفارغ يعني أن المصدر لا يحتوي نصاً يقابله، ولم يُخترع له قيمة.</p>
      </header>
      <div class="typed-list">
        ${section.cards.map(cardHtml).join('')}
      </div>`;
  }

  function bind(root) {
    bindCodeCopyButtons(root, { toast });
  }

  return { renderIndex, renderSection, bind, byId, has: (id) => Boolean(byId[id]) };
}
