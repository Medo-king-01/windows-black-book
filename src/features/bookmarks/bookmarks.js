import { icon } from '../../utils/dom.js';

export function bindBookmarkButton({ button, chapterKey, state, save, toast, renderNav }) {
  button.addEventListener('click', () => {
    state.fav.has(chapterKey) ? state.fav.delete(chapterKey) : state.fav.add(chapterKey);
    save();
    const isFavorite = state.fav.has(chapterKey);
    toast(isFavorite ? 'أُضيف الفصل إلى المفضلة' : 'أُزيل الفصل من المفضلة');
    button.setAttribute('aria-pressed', String(isFavorite));
    button.querySelector('span').textContent = isFavorite ? 'في المفضلة' : 'أضف للمفضلة';
    renderNav();
  });
}

export function bindSectionBookmarkButton({ button, chapterKey, sectionId, state, save, toast, renderNav }) {
  const key = `${chapterKey}:${sectionId}`;
  button.innerHTML = icon('star');
  button.setAttribute('aria-pressed', String(state.favSections.has(key)));
  button.setAttribute('aria-label', state.favSections.has(key) ? 'إزالة القسم من المفضلة' : 'إضافة القسم للمفضلة');
  button.addEventListener('click', () => {
    state.favSections.has(key) ? state.favSections.delete(key) : state.favSections.add(key);
    save();
    const favorite = state.favSections.has(key);
    button.setAttribute('aria-pressed', String(favorite));
    button.setAttribute('aria-label', favorite ? 'إزالة القسم من المفضلة' : 'إضافة القسم للمفضلة');
    toast(favorite ? 'أُضيف القسم إلى المفضلة' : 'أُزيل القسم من المفضلة');
    renderNav();
  });
}
