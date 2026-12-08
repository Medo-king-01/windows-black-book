import { $ } from '../../utils/dom.js';

export function updateReadingProgress({ state, order, read = state.read }) {
  const count = order.filter((key) => read.has(key)).length;
  const counter = $('#read-count');
  counter.textContent = `${count}/${order.length}`;
  /* a counter is a number: left to right, in Latin digits, every time it changes */
  counter.setAttribute('dir', 'ltr');
  counter.setAttribute('lang', 'en');
  $('#read-bar').style.width = `${order.length ? (count / order.length) * 100 : 0}%`;
}

function getChapterRatio(key) {
  const prose = $('#prose');
  if (!key || !prose) return 0;
  const contentTop = prose.getBoundingClientRect().top + window.scrollY;
  const scrollable = Math.max(1, prose.scrollHeight - window.innerHeight * 0.78);
  return Math.max(0, Math.min(1, (window.scrollY - contentTop) / scrollable));
}

export function restoreReadingPosition({ chapterKey, state }) {
  const ratio = state.positions[chapterKey];
  const prose = $('#prose');
  if (typeof ratio !== 'number' || !prose) return false;
  requestAnimationFrame(() => {
    const contentTop = prose.getBoundingClientRect().top + window.scrollY;
    const scrollable = Math.max(0, prose.scrollHeight - window.innerHeight * 0.78);
    window.scrollTo({ top: contentTop + ratio * scrollable, behavior: 'auto' });
  });
  return true;
}

export function initScrollProgress({ getCurrentChapter, getSections, state, save, reduceMotion }) {
  let ticking = false;
  let saveTimer;
  let pendingPosition = null;
  const commitPosition = () => {
    if (!pendingPosition) return;
    state.positions[pendingPosition.chapterKey] = pendingPosition.ratio;
    save();
    pendingPosition = null;
  };

  function updatePosition() {
    const key = getCurrentChapter();
    const ratio = getChapterRatio(key);
    const sections = key ? getSections(key) : [];
    let active = -1;
    sections.forEach((section, index) => {
      const heading = document.getElementById(section.id);
      if (heading && heading.getBoundingClientRect().top <= window.innerHeight * 0.24) active = index;
    });
    const label = $('#position-label');
    const meter = $('#chapter-progress-meter');
    if (label) {
      const sectionText = sections.length ? `القسم ${Math.max(1, active + 1)} من ${sections.length}` : 'الفصل';
      label.textContent = `موضع القراءة · ${sectionText} · ${Math.round(ratio * 100)}٪`;
    }
    if (meter) meter.style.width = `${ratio * 100}%`;
    return ratio;
  }

  window.addEventListener('scroll', () => {
    if (!ticking) {
      ticking = true;
      requestAnimationFrame(() => {
        const root = document.documentElement;
        const max = root.scrollHeight - root.clientHeight;
        const ratio = getCurrentChapter() && max > 0 ? (root.scrollTop / max) * 100 : 0;
        $('#progress-line').style.width = `${ratio}%`;
        $('#to-top').classList.toggle('show', root.scrollTop > 900);
        updatePosition();
        ticking = false;
      });
    }

    const chapterKey = getCurrentChapter();
    if (!chapterKey) return;
    if (pendingPosition && pendingPosition.chapterKey !== chapterKey) {
      clearTimeout(saveTimer);
      commitPosition();
    }
    pendingPosition = { chapterKey, ratio: getChapterRatio(chapterKey) };
    clearTimeout(saveTimer);
    saveTimer = setTimeout(commitPosition, 650);
  }, { passive: true });

  window.addEventListener('pagehide', commitPosition);
  $('#to-top').addEventListener('click', () => window.scrollTo({
    top: 0, behavior: reduceMotion ? 'auto' : 'smooth',
  }));
  return { updatePosition };
}
