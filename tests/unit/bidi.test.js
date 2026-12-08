import test from 'node:test';
import assert from 'node:assert/strict';
import { ltrRuns, isPureLtr } from '../../src/utils/bidi.js';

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
