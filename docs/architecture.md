# معمارية التطبيق

- `index.html` يحمّل بيانات الكتاب المولّدة ثم وحدات ES Modules.
- `src/app/` يهيئ حالة القارئ والعرض، و`src/features/` يضم البحث والتنقل والمفضلة والتقدم والنسخ.
- `src/services/` للبيانات والتخزين المحلي، و`src/utils/` لدوال DOM والنصوص.
- `styles/` يحتوي طبقات CSS، وتُحمّل `polish.css` أخيراً كطبقة التصميم.
- `content/source/Windows_Black_Book.md` هو مصدر المحتوى؛ `data/generated/book.js` ناتج البناء ولا يعدل يدوياً.
