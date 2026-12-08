import { $ } from '../utils/dom.js';

export function createToast() {
  let timer;
  function toast(message) {
    $('#toast-msg').textContent = message;
    $('#toast').classList.add('show');
    clearTimeout(timer);
    timer = setTimeout(() => $('#toast').classList.remove('show'), 2000);
  }
  return { toast };
}
