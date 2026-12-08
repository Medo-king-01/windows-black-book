const book = window.BOOK;
if (!book?.typed?.sections) throw new Error('لم تُحمّل بيانات الكتاب.');

export const BOOK = book;
export const typed = book.typed;
// The site serves typed sections only; the topic chapters live on as redirects.
export const order = typed.sections.map((section) => section.id);
export const groupOf = {};
export const total = order.length;
