const book = window.BOOK;
if (!book?.chapters || !book?.groups) throw new Error('لم تُحمّل بيانات الكتاب.');

export const BOOK = book;
export const typed = book.typed || { sections: [], stats: { cards: 0, emptyFields: 0 } };
export const order = BOOK.groups.flatMap((group) => group.chapters);
export const groupOf = Object.fromEntries(
  BOOK.groups.flatMap((group) => group.chapters.map((key) => [key, group])),
);
export const total = order.length;
