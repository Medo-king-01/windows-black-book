# البناء والتحقق

## المتطلبات
- Python 3 مع الحزم المحددة في `requirements.txt`.
- Node.js لاختبارات JavaScript.

## أوامر العمل
```bash
python3 -m pip install -r requirements.txt
python3 tools/build.py
npm test
python3 -m unittest discover -s tests -p 'test_*.py'
python3 -m http.server 8000 --bind 0.0.0.0
```

ثم افتح `http://localhost:8000`. الاختبارات لا تحتاج `node_modules` ولا اتصالاً بخدمة API.
