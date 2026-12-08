import test from 'node:test';
import assert from 'node:assert/strict';
import { ltrRuns, isPureLtr, isLongLatin, latinSegments } from '../../src/utils/bidi.js';

const runs = (text) => ltrRuns(text).map(([start, end]) => text.slice(start, end));

test('isolates a bare command inside an Arabic sentence', () => {
  assert.deepEqual(runs('CMD عادي؛ الكتابة إلى جذر C: قد تحتاج مسؤول'), ['CMD', 'C:']);
});

test('keeps a Latin phrase with spaces and digits as one run', () => {
  assert.deepEqual(runs('نسخة ويندوز: Windows 10 و11 (تقدير)'), ['Windows 10', '11']);
});

test('keeps a number range together so it cannot be read backwards', () => {
  assert.deepEqual(runs('الأسطر 842–851 من الجزء'), ['842–851']);
});

test('keeps a key sequence in source order', () => {
  assert.deepEqual(runs('Win + D · Win + E · Win + L'), ['Win + D · Win + E · Win + L']);
});

test('keeps a path whole and drops the sentence period', () => {
  assert.deepEqual(runs('ملف C:\\drivers_report.txt يحتوي قائمة'), ['C:\\drivers_report.txt']);
  assert.deepEqual(runs('شغّل driverquery.'), ['driverquery']);
});

test('leaves brackets outside the run and finds no run in pure Arabic', () => {
  assert.deepEqual(runs('(مؤشر على Rootkits)'), ['Rootkits']);
  assert.deepEqual(runs('لا ينطبق — قراءة فقط: احذف الملف'), []);
});

test('recognises a whole-value Latin field', () => {
  assert.equal(isPureLtr('HKEY_LOCAL_MACHINE\\SYSTEM\\Control\\PriorityControl'), true);
  assert.equal(isPureLtr('https://learn.microsoft.com/en-us/windows-commands/driverquery'), true);
  assert.equal(isPureLtr('Windows 10 و11 (تقدير)'), false);
  assert.equal(isPureLtr('—'), false);
});

/* A value that is left-to-right from end to end must be isolated whole: splitting
   it leaves "+", "." and "-" outside the isolate and the RTL cell flips them. */
test('a whole-Latin value is a single value, punctuation included', () => {
  for (const value of ['Win + .', 'Ctrl + + / -', 'Ctrl + 1-8', 'Ctrl + Shift + Home/End',
    'Alt + PrtScn', 'Shift + Delete', 'HKEY_LOCAL_MACHINE\\SOFTWARE\\Microsoft\\Windows',
    'Win + Shift + S', 'driverquery /v /fo list']) {
    assert.equal(isPureLtr(value), true, value);
  }
});

test('a value with Arabic in it is not treated as a Latin value', () => {
  assert.equal(isPureLtr('Windows 10 و11 (تقدير)'), false);
  assert.equal(isPureLtr('نافذة + Win'), false);
  assert.equal(isPureLtr('— / +'), false);
  assert.equal(isPureLtr(''), false);
});

/* A long Latin piece inside an Arabic sentence is lifted onto its own line;
   short tokens stay inline. */
test('a path, url, command or English clause counts as long', () => {
  for (const s of ['C:\\drivers_report.txt', 'https://example.com/a/b', 'winget install --id Foo.Bar',
    'type perfmon /report', 'the report is saved on the desktop']) assert.equal(isLongLatin(s), true, s);
});

test('a short token stays inline', () => {
  for (const s of ['C:', 'Win + R', 'CMD', 'Windows 11', 'driverquery', 'report.txt']) assert.equal(isLongLatin(s), false, s);
});

/* Mixed text is segmented by script: a Latin segment keeps all of its own
   punctuation, and a closing bracket that closes an Arabic phrase stays out. */
test('a Latin segment keeps its trailing punctuation', () => {
  const seg = (t) => latinSegments(t).map(([s, e]) => t.slice(s, e));
  assert.deepEqual(seg('Win + . أو Win + ;'), ['Win + .', 'Win + ;']);
  assert.deepEqual(seg('CMD عادي؛ الكتابة إلى جذر C: قد تحتاج مسؤول'), ['CMD', 'C:']);
  assert.deepEqual(seg('HKEY_LOCAL_MACHINE\\SYSTEM في المفتاح'), ['HKEY_LOCAL_MACHINE\\SYSTEM']);
  assert.deepEqual(seg('البحث عن تعريفات غير موقعة (مؤشر على Rootkits):'), ['Rootkits']);
  assert.deepEqual(seg('Windows 10 و11 (تقدير)'), ['Windows 10', '11']);
  assert.deepEqual(seg('راجع Get-Help'), ['Get-Help']);
});
