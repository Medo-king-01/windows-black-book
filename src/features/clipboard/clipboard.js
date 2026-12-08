import { $$ } from '../../utils/dom.js';

export async function copyText(text) {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch {
    const textarea = document.createElement('textarea');
    textarea.value = text;
    textarea.setAttribute('readonly', '');
    textarea.style.position = 'fixed';
    textarea.style.opacity = '0';
    document.body.appendChild(textarea);
    textarea.select();
    let copied = false;
    try { copied = document.execCommand('copy'); } catch { copied = false; }
    textarea.remove();
    return copied;
  }
}

export function bindCodeCopyButtons(root, { toast }) {
  $$('.code .copy', root).forEach((button) => button.addEventListener('click', async () => {
    const code = button.closest('.code').querySelector('pre').innerText.replace(/\n$/, '');
    const copied = await copyText(code);
    button.textContent = copied ? 'تم ✓' : 'تعذّر';
    button.classList.toggle('ok', copied);
    toast(copied ? 'تم نسخ الكود' : 'تعذّر النسخ — حدّد النص يدوياً');
    setTimeout(() => { button.textContent = 'نسخ'; button.classList.remove('ok'); }, 1600);
  }));
}
