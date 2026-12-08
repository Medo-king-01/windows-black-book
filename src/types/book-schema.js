/**
 * JSDoc contracts shared by the generated reader data and browser modules.
 * No runtime dependency on a type system is introduced.
 *
 * @typedef {{ id: string, lvl: number, title: string }} BookSection
 * @typedef {{ key: string, title: string, short: string, num: string, level: string,
 *   html: string, sections: BookSection[], subs: number, words: number }} BookChapter
 * @typedef {{ id: string, title: string, desc: string, icon: string, chapters: string[] }} BookGroup
 * @typedef {{ meta: object, decisions: object[], groups: BookGroup[],
 *   chapters: Record<string, BookChapter>, stats: object }} BookData
 */
export const BOOK_SCHEMA_VERSION = 1;
