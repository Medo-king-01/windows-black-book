import test from 'node:test';
import assert from 'node:assert/strict';
import { normalize, highlightText } from '../../src/utils/text.js';

const escapeHTML = (value) => String(value).replace(/[&<>"']/g, (char) => ({
  '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
}[char]));

test('normalizes common Arabic letter variants and diacritics', () => {
  assert.equal(normalize('إِدارةُ الشبكة'), normalize('اداره الشبكه'));
  assert.equal(normalize('أوامر'), normalize('اوامر'));
});

test('highlights matches while escaping markup', () => {
  const output = highlightText('<script>DNS</script>', ['dns'], escapeHTML);
  assert.equal(output, '&lt;script&gt;<mark>DNS</mark>&lt;/script&gt;');
});

test('does not emit empty highlight elements for no match', () => {
  assert.equal(highlightText('Windows', ['linux'], escapeHTML), 'Windows');
});
