export function createModal(element) {
  const open = () => {
    element.classList.add('open');
    document.body.style.overflow = 'hidden';
  };
  const close = () => {
    element.classList.remove('open');
    document.body.style.overflow = '';
  };
  element.addEventListener('click', (event) => {
    if (event.target === element) close();
  });
  return { open, close, isOpen: () => element.classList.contains('open') };
}
