<!-- typed-section: settings | 2. الإعدادات -->
<!-- typed-simple: إعدادات تغيّرها من الواجهة، ومعاها مكانها وقيمتها وإزاي ترجّعها. -->

::: card
id: intro-121
title: أ. تعطيل برامج بدء التشغيل غير الضرورية
origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.1. إدارة الموارد وبدء التشغيل (Resource & Startup Management) › الأسطر 121–144
::: field ببساطة
بيمنع البرامج من إنها تفتح لوحدها مع الجهاز، فبيوفّر معالج وذاكرة.
تحتاجه لما الجهاز يبقى بطيء أول ما يفتح، وتلاقي برامج كتير فتحت من غير ما تطلبها.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 11
::: field مستوى الخطر
🟢 آمن جداً.
::: field المتطلبات
Task Manager — مفيش صلاحيات مسؤول مطلوبة لتعطيل برنامج بدء تشغيل (تقدير)
::: field الخطوات
**الآلية:** يمنع تشغيل البرامج تلقائياً مع إقلاع Windows، مما يُحرر دورات المعالج (CPU Cycles) ومساحة RAM فور تشغيل الجهاز.

1. اضغط `Ctrl + Shift + Esc` لفتح **Task Manager**
2. انتقل إلى تبويب **Startup apps** (في Windows 11: أيقونة العداد على اليسار)
3. رتب القائمة حسب **Startup impact**
4. انقر بزر الماوس الأيمن على البرامج غير الأساسية واختر **Disable**

| البرنامج | الحالة | ملاحظة |
|----------|--------|--------|
| Spotify | ❌ Disable | يُشغّل عند الحاجة |
| Steam | ❌ Disable | يُشغّل عند الحاجة |
| Discord / Teams / Zoom | ❌ Disable | يُشغّل عند الحاجة |
| Adobe Creative Cloud | ❌ Disable | يُشغّل عند الحاجة |
| OneDrive | ⚠️ Optional | إذا لا تستخدمه يومياً |
| Cortana | ❌ Disable | غير ضروري |
| Edge | ❌ Disable | يُشغّل عند الحاجة |
| **تعريفات الصوت وكرت الشاشة** | ✅ Keep Enabled | ضرورية للاستقرار |

⚠️ **القاعدة:** إذا لم تكن تعرف وظيفة البرنامج، ابحث عنه أولاً قبل التعطيل.

📚 **مرجع:** [Microsoft - Tips to improve PC performance](https://support.microsoft.com/en-us/windows/experience/performance-optimization/tips-to-improve-pc-performance-in-windows)
::: field الأمر أو المسار
Ctrl + Shift + Esc ← تبويب Startup apps ← اختر البرنامج ← Disable
::: field النتيجة المتوقعة
البرامج المعطّلة ما بتشتغلش تلقائياً مع الإقلاع، فيقل عدد العمليات وقت الإقلاع (تقدير)
::: field التراجع
Task Manager ← Startup apps ← اختر البرنامج ← Enable
::: field المصدر
https://support.microsoft.com/en-us/windows/experience/performance-optimization/tips-to-improve-pc-performance-in-windows
::: end

::: card
id: intro-146
title: ب. تقييد تطبيقات الخلفية (Background Apps)
origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.1. إدارة الموارد وبدء التشغيل (Resource & Startup Management) › الأسطر 146–172
::: field ببساطة
بيقلل البرامج اللي بتشتغل في الخلفية وهي مش مستخدمة.
تحتاجه لو البطارية بتنزل بسرعة أو الجهاز بيسخن وانت مش شغال عليه.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10، Windows 11
::: field مستوى الخطر
🟢 آمن.
::: field المتطلبات
Settings — مفيش صلاحيات مسؤول (تقدير)
::: field الخطوات
**الآلية:** تستمر تطبيقات UWP في إرسال الإشعارات وتحديث البيانات في الخلفية، مما يستنزف البطارية والموارد. تقييدها يوجه الموارد للتطبيقات النشطة.

**في Windows 10:**

**في Windows 11:**

| التطبيق | الإجراء |
|---------|---------|
| Maps | Never |
| Weather | Never |
| Xbox | Never |
| Your Phone | Never |
| Tips / Get Help | Never |

📚 **للتفصيل المتقدم:** إدارة بدء التشغيل وتطبيقات الخلفية عبر أدوات النظام في [الفصل 5](#/c/p5). هذا القسم يقتصر على إعداد سريع من واجهة Windows.
::: field الأمر أو المسار
```
Settings → Privacy → Background apps
→ "Let apps run in the background": Off
```

```
Settings → Apps → Installed apps
→ اضغط النقاط الثلاث بجوار التطبيق → Advanced options
→ Background apps permissions: Never
```
::: field النتيجة المتوقعة
التطبيقات المقيدة ما بتحدّثش بياناتها ولا بتبعتش إشعارات وهي في الخلفية (تقدير)
::: field التراجع
Settings ← Privacy ← Background apps ← رجّع Let apps run in the background إلى On، أو Background apps permissions إلى Always لكل تطبيق
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: intro-176
title: أ. تفعيل خطة الأداء العالي (High Performance Power Plan)
origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.2. إعدادات الطاقة والأداء (Power & Performance Settings) › الأسطر 176–189
::: field ببساطة
خطة الطاقة العالية بتخلي المعالج يشتغل بأقصى سرعة بدل ما يوفّر طاقة.
تحتاجه على جهاز مكتبي أو لابتوب موصول بالكهرباء وانت محتاج أداء أعلى.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 — powercfg.cpl موجود في الاتنين (تقدير)
::: field مستوى الخطر
🟡 آمن (لكنه يزيد استهلاك البطارية في الأجهزة المحمولة).
::: field المتطلبات
خطة High performance ممكن تكون مخفية؛ تظهر بعد Show additional plans
::: field الخطوات
**الآلية:** يفضّل خطة الطاقة سلوكاً أعلى للأداء على حساب استهلاك الطاقة؛ لكنه لا يضمن تثبيت تردد المعالج أو منع خفضه بسبب الحرارة أو حدود الطاقة أو سياسة الجهاز.

1. اضغط `Win + R` واكتب `powercfg.cpl` ثم Enter
2. انقر على **Show additional plans**
3. اختر **High performance**

💡 **للمحترفين:** إذا لم تجدها، يمكنك إنشاؤها عبر "Create a power plan" من القائمة الجانبية.

💡 **للأجهزة المحمولة:** استخدم **Balanced** عند العمل على البطارية للحفاظ على عمرها.

📚 **مرجع:** [Microsoft - Power plans](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options)

📚 **للتفصيل:** خطط الطاقة المتقدمة وخيارات الأداء والحرارة في [الفصل 5](#/c/p5) و[الفصل 28](#/c/p28). اختيار High Performance قد يزيد استهلاك الطاقة، ولا يضمن تردداً ثابتاً للمعالج في كل جهاز.
::: field الأمر أو المسار
Win + R ← powercfg.cpl ← Show additional plans ← High performance
::: field النتيجة المتوقعة
خطة الطاقة النشطة تبقى High performance، فالاستجابة تتحسن على حساب استهلاك الكهرباء والحرارة (تقدير)
::: field التراجع
powercfg.cpl ← اختر Balanced
::: field المصدر
https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options
::: end

::: card
id: intro-193
title: أ. ضبط المؤثرات المرئية لأفضل أداء
origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.3. الرسوميات والمؤثرات البصرية (Graphics & Visual Effects) › الأسطر 193–213
::: field ببساطة
بيقلل تأثيرات الشكل (ظلال وحركات) عشان الواجهة تبقى أخف.
تحتاجه على جهاز قديم أو ضعيف الإمكانيات عشان يتعامل أسرع.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 — نفس المسار sysdm.cpl (تقدير)
::: field مستوى الخطر
🟢 آمن.
::: field المتطلبات
System Properties ← Advanced ← Performance Settings؛ التغيير على مستوى المستخدم (تقدير)
::: field الخطوات
**الآلية:** يستهلك العرض المرئي (UI Rendering) جزءاً كبيراً من موارد GPU والمعالج. تعطيل الحركات التجميلية (الظلال، الانزلاق، الشفافية) فعال جداً على الأجهزة ذات المواصفات المتوسطة أو GPU مدمج.

1. اضغط `Win + R` واكتب `sysdm.cpl` ثم Enter
2. انتقل إلى تبويب **Advanced**
3. تحت **Performance** اضغط **Settings**
4. اختر **Custom** وقم بإلغاء كل شيء باستثناء:

| الإعداد | الحالة | السبب |
|---------|--------|-------|
| **Smooth edges of screen fonts** | ✅ مُفعل | للحفاظ على وضوح الخطوط |
| **Show thumbnails instead of icons** | ✅ مُفعل | لمعاينة الصور والفيديو |
| Show window contents while dragging | ❌ مُعطل | يقلل الضغط على GPU |
| Animate windows when minimizing and maximizing | ❌ مُعطل | تسريع الاستجابة |
| Fade or slide menus into view | ❌ مُعطل | تسريع القوائم |
| Drop shadows... | ❌ مُعطل | تقليل الحمل البصري |

💡 **البديل السريع:** اختر **Adjust for best performance** ثم أعد تفعيل الخيارين المذكورين فقط.
::: field الأمر أو المسار
Win + R ← sysdm.cpl ← Advanced ← Performance ← Settings ← Custom
::: field النتيجة المتوقعة
الحركات والظلال والشفافية تتوقف، وده بيقلل حمل GPU/CPU على الأجهزة المتوسطة (تقدير)
::: field التراجع
System Properties ← Advanced ← Performance ← Settings ← اختر Let Windows choose what's best for my computer
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: intro-215
title: ب. تفعيل Hardware-Accelerated GPU Scheduling
origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.3. الرسوميات والمؤثرات البصرية (Graphics & Visual Effects) › الأسطر 215–237
::: field ببساطة
بيخلي كرت الشاشة يجهّز الصور بنفسه بدل ما المعالج يعملها.
تحتاجه لو عندك كرت حديث وبتلعب ألعاب، وممكن يقلل التقطيع.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 (2004 فأحدث) و11 — الخيار يظهر فقط لو الكرت والتعريف بيدعموه
::: field مستوى الخطر
🟡 آمن (يتطلب إعادة تشغيل).
::: field المتطلبات
تتغير متطلبات دعم HAGS بحسب إصدار Windows وGPU وتعريف الشركة المصنّعة. لا تعتمد قائمة أجيال/إصدارات ثابتة هنا؛ تحقق من وثائق الشركة وإصدار Windows لديك. إذا لم يظهر الخيار، فلا تفرضه يدوياً عبر Registry.
::: field الخطوات
**الآلية:** يتيح هذا الخيار للـGPU إدارة جزء أكبر من جدولة الذاكرة والعمل المرتبط بها. قد يفيد بعض العتاد والأحمال، لكن الأثر يعتمد على التعريف والتطبيق ولا يضمن خفض زمن الانتقال أو زيادة الأداء.

⚠️ **تحذير:**

- يتطلب إعادة تشغيل

- إذا ظهرت مشاكل رسومية، أعد تعطيله

- قد لا يظهر إذا كرت الشاشة لا يدعمه

- في بعض الحالات (encoding متعدد) قد يسبب latency spikes

إذا لم يظهر الخيار في Settings، فغالباً أن الجهاز أو التعريف أو إصدار Windows لا يقدمه. لا تنشئ قيمة Registry لإجبار الميزة؛ حدّث Windows والتعريف من مصدر الشركة ثم تحقق من الوثائق الرسمية.

📚 **مرجع:** [Microsoft - GPU Scheduling](https://devblogs.microsoft.com/directx/hardware-accelerated-gpu-scheduling/)

📚 **للمقارنة:** إعدادات تعريف NVIDIA/AMD وتسريع المتصفح بتفصيل أكبر في [الفصل 5](#/c/p5). Hardware-Accelerated GPU Scheduling خيار مختلف عن Hardware Acceleration داخل المتصفح.
::: field الأمر أو المسار
```
Settings → System → Display → Graphics
→ Change default graphics settings
→ Hardware-Accelerated GPU Scheduling: On
```
::: field النتيجة المتوقعة
إذا لم يظهر الخيار، فلا تفرضه يدوياً عبر Registry.
::: field التراجع
Settings ← System ← Display ← Graphics ← Change default graphics settings ← Hardware-Accelerated GPU Scheduling: Off ثم أعد التشغيل
::: field المصدر
https://devblogs.microsoft.com/directx/hardware-accelerated-gpu-scheduling/
::: end

::: card
id: intro-241
title: أ. تفعيل Storage Sense
origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.4. التخزين والصيانة (Storage & Maintenance) › الأسطر 241–261
::: field ببساطة
بيمسح الملفات المؤقتة والقديمة لوحده كل فترة.
تحتاجه لما مساحة القرص بتخلص بسرعة من غير ما تعرف السبب.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 — الخيارات المتاحة تختلف حسب البناء (تقدير)
::: field مستوى الخطر
🟢 آمن.
::: field المتطلبات
مساحة على قرص النظام، ومراجعة خيارات الحذف قبل التفعيل
::: field الخطوات
**الآلية:** أداة صيانة مؤتمتة تحذف أنواعاً تختارها من الملفات المؤقتة ومحتويات سلة المحذوفات أو Downloads وفق الجدول المحدد؛ هدفها توفير مساحة، لا تسريع القرص مباشرةً. راجع خيارات الحذف قبل تفعيلها.

**الإعدادات المُوصى بها:**

| الخيار | القيمة | السبب |
|--------|--------|-------|
| Run Storage Sense | وفق حاجتك وسعة القرص | لا توجد فترة مثلى للجميع |
| Delete files in Recycle Bin | راجع المدة قبل التفعيل | الملفات المحذوفة قد تظل مطلوبة |
| Delete files in Downloads | اتركه مغلقاً ما لم تكن تدير المجلد بانتظام | قد يحذف ملفات محفوظة عمداً |
| Delete temporary files | اختر الأنواع بعد مراجعتها | بعض التطبيقات قد تحتاج ملفاتها المؤقتة |

⚠️ **تحذير:** لا تُفعّل حذف Downloads إذا كنت تُنزّل ملفات كبيرة وتتركها مؤقتاً.

📚 **حدود هذا الإجراء:** Storage Sense يدير الملفات المؤقتة والمساحة الحرة؛ لا يضبط الأقسام أو صحة القرص أو إعدادات SSD منخفضة المستوى. راجع [الفصل 16](#/c/p16) لهذه العمليات، و[الفصل 22](#/c/p22) لقياس الأداء.
::: field الأمر أو المسار
```
Settings → System → Storage → Storage Sense: On
```
::: field النتيجة المتوقعة
Storage Sense بيحذف الملفات المؤقتة ومحتويات السلة وDownloads حسب الجدول اللي تختاره
::: field التراجع
Settings ← System ← Storage ← Storage Sense: Off
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: intro-284
title: أ. تحجيم الذاكرة الظاهرية (Virtual Memory / Pagefile)
origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.6. تحسينات متقدمة (Advanced Tweaks) › الأسطر 284–307
::: field ببساطة
ملف الترحيل مساحة على القرص بيستخدمها النظام لما الرام تقرب تخلص.
تحتاجه لو بتشوف رسالة إن الذاكرة قلت أو برنامج كبير بيتقفل فجأة.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
🟡 متقدم.
::: field المتطلبات
صلاحيات مسؤول لتغيير حجم ملف الترحيل + إعادة تشغيل (تقدير)
::: field الخطوات
**الآلية:** يستخدم Windows ملف الترحيل لدعم الذاكرة الملتزم بها واحتياجات تفريغ الأعطال. يُدار حجمه تلقائياً وفق استخدام النظام ومساحة القرص وإعدادات crash dump؛ لذلك لا توجد قيمة ثابتة مناسبة لكل الأجهزة.

🔴 **تحذير:** لا توقف Pagefile ولا تقلّصه عشوائياً؛ فقد يحد ذلك من الذاكرة الملتزم بها أو يمنع إنشاء تفريغ الأعطال.

**الإعداد الموصى به لمعظم المستخدمين:** اترك **Automatically manage paging file size for all drives** مفعّلاً. لا تغيّر الحجم إلا عند تشخيص حاجة محددة أو اتباع متطلبات تطبيق/تفريغ أعطال.

**المسار للتحقق أو التعديل عند وجود سبب محدد:**

1. اضغط `Win + R`، اكتب `sysdm.cpl` واضغط Enter
2. تبويب **Advanced** → تحت **Performance** اختر **Settings**
3. تبويب **Advanced** → تحت **Virtual memory** اختر **Change**
4. للتحقق من الإعداد الافتراضي، أبقِ "**Automatically manage paging file size for all drives**" محدداً. لا تُلغِه إلا إذا كنت تعرف الحجم المطلوب وتداعياته.

**أمثلة ثابتة كانت تُستخدم كقيم تقريبية، وليست توصية عامة أو بديلاً عن الإدارة التلقائية:**

| RAM المثبت | الحجم الأولي (Initial) | الحجم الأقصى (Maximum) |
|-----------|----------------------|----------------------|
| 8 GB | 4096 MB | 4096 MB |
| 16 GB | 8192 MB | 8192 MB |
| 32 GB | 4096 MB | 4096 MB |

📚 **مرجع:** [Microsoft - تحديد حجم ملف الترحيل وفق احتياج كل نظام](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/how-to-determine-the-appropriate-page-file-size-for-64-bit-versions-of-windows)
::: field الأمر أو المسار
Win + R ← sysdm.cpl ← Advanced ← Performance ← Settings ← Advanced ← Virtual memory ← Change
::: field النتيجة المتوقعة
ملف الترحيل بيدعم الذاكرة الملتزم بها وتفريغ الأعطال؛ الإدارة التلقائية هي الافتراضي الموصى به
::: field التراجع
System Properties ← Advanced ← Performance ← Advanced ← Virtual memory ← ✔ Automatically manage paging file size for all drives
::: field المصدر
https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/how-to-determine-the-appropriate-page-file-size-for-64-bit-versions-of-windows
::: end

::: card
id: p2-455
title: 2.1. God Mode (لوحة التحكم المطورة)
origin: الجزء الثاني: أدوات Windows المدمجة › 2.1. God Mode (لوحة التحكم المطورة) › الأسطر 455–467
::: field ببساطة
مجلد سحري بيفتح كل أدوات التحكم في مكان واحد.
تحتاجه لما تدوّر على إعداد معين وانت مش فاكر هو فين في لوحة التحكم.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
🟢 آمن — إنشاء مجلد فقط
::: field المتطلبات
مجلد جديد على سطح المكتب أو أي مسار، والاسم بالـCLSID بالحرف
::: field الخطوات
🟢 **الوظيفة:** مجلد خاص يجمع 200+ إعداد متقدم في مكان واحد.

**طريقة الإنشاء:**

1. أنشئ مجلدًا جديدًا
2. اسمِه بالضبط:

3. سيتغير شكله ليصبح أيقونة Control Panel

📚 **مرجع:** [Microsoft - CLSID Key](https://learn.microsoft.com/en-us/windows/win32/com/clsid-key-hklm)
::: field الأمر أو المسار
```
GodMode.{ED7BA470-8E54-465E-825C-99712043E01C}
```
::: field النتيجة المتوقعة
مجلد بيفتح لوحة تحكم مطورة فيها أدوات إدارة كثيرة
::: field التراجع
احذف المجلد — مفيش تغيير على النظام
::: field المصدر
https://learn.microsoft.com/en-us/windows/win32/com/clsid-key-hklm
::: end

::: card
id: p7-1305
title: 7.1. Group Policy Editor ونسخة Windows Home
origin: الجزء السابع: Group Policy Editor › 7.1. Group Policy Editor ونسخة Windows Home › الأسطر 1305–1309
::: field ببساطة
محرر سياسات المجموعة مش موجود رسمياً في نسخة Home، ومحاولة تركيبه بحيل مش مضمونة.
تحتاجه لو نسختك Home وبتدور على حل، تعرف إن الطرق غير الرسمية مش آمنة.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 — gpedit.msc مش مدرج رسمياً في طبعة Home
::: field مستوى الخطر
🟢 منخفض — قراءة وتوضيح (تقدير)
::: field المتطلبات
طبعة Windows بتدعم Group Policy (Pro/Enterprise/Education) أو إدارة مركزية
::: field الخطوات
المحرر المحلي `gpedit.msc` غير مدرج رسمياً في Windows Home. لا تستخدم ملفات BAT/PowerShell غير رسمية لإضافة حزم Group Policy إلى Home؛ قد تكون الحزم غير مناسبة للبناء أو تغيّر مكونات النظام. استخدم Settings أو الخيارات المدعومة في طبعتك، أو اختر طبعة Windows تدعم السياسة المطلوبة وفق الترخيص.

في الأجهزة المُدارة، لا تغيّر سياسات Domain/Intune/Group Policy محلياً دون موافقة المسؤول.
::: field الأمر أو المسار
gpedit.msc
::: field النتيجة المتوقعة
توضيح إن تعديل السياسات محتاج طبعة مدعومة؛ مفيش تنفيذ في البطاقة
::: field التراجع
لا ينطبق — البطاقة توضيح، مفيش تغيير على النظام
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p8-1342
title: 8.2. إعداد بيانات التشخيص والخصوصية
origin: الجزء الثامن: إدارة الخدمات › 8.2. إعداد بيانات التشخيص والخصوصية › الأسطر 1342–1347
::: field ببساطة
إعدادات بيانات التشخيص بتحدد قد إيه Windows يبعت معلومات عن استخدامك.
تحتاجه لو قلقان من الخصوصية، وتعرف إن الحجب الكامل بالحيل مش طريقة سليمة.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 — الخيارات تختلف حسب الطبعة وسياسة المؤسسة
::: field مستوى الخطر
🟢 منخفض — إعداد خصوصية قابل للعكس (تقدير)
::: field المتطلبات
Settings ← Privacy & security ← Diagnostics & feedback
::: field الخطوات
تعطيل خدمات التشخيص أو حجب نطاقات Microsoft بملف hosts ليس طريقة موثوقة لإيقاف كل جمع بيانات، وقد يعطل وظائف أو تحديثات. استخدم **Settings → Privacy & security → Diagnostics & feedback** والإعدادات/السياسات الرسمية المناسبة لإصدار Windows والمؤسسة. اختر أقل مستوى مسموح به، مع إبقاء متطلبات التحديث والدعم، ولا تضف نطاقات إلى hosts كقائمة حظر عامة.

📚 **مرجع:** [Microsoft — Configure Windows diagnostic data](https://learn.microsoft.com/en-us/windows/privacy/configure-windows-diagnostic-data-in-your-organization)
::: field الأمر أو المسار
Settings → Privacy & security → Diagnostics & feedback
::: field النتيجة المتوقعة
تقليل مستوى بيانات التشخيص الاختيارية مع إبقاء ما يحتاجه التحديث والدعم
::: field التراجع
رجّع مستوى Diagnostics & feedback من نفس الصفحة للقيمة السابقة
::: field المصدر
https://learn.microsoft.com/en-us/windows/privacy/configure-windows-diagnostic-data-in-your-organization
::: end

::: card
id: p5-1765
title: 5.2. ضبط بيانات التشخيص والخصوصية
origin: الجزء الخامس: تحسين الأداء الشامل › 5.2. ضبط بيانات التشخيص والخصوصية › الأسطر 1765–1771
::: field ببساطة
بيخليك توقف إرسال بيانات التشخيص الاختيارية.
تحتاجه لو مش مرتاح إن الجهاز يبعت تقارير، ومش محتاج توقف الخدمات كلها.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 — الخيارات تختلف حسب الطبعة والسياسة
::: field مستوى الخطر
🟢 منخفض — إعداد خصوصية قابل للعكس (تقدير)
::: field المتطلبات
Settings ← Privacy & security ← Diagnostics & feedback
::: field الخطوات
راجع **Settings → Privacy & security → Diagnostics & feedback**، وأوقف **Send optional diagnostic data** إذا لم تكن تحتاجه. قد تختلف الخيارات المتاحة حسب إصدار Windows والطبعة وسياسة المؤسسة؛ البيانات المطلوبة للتشغيل/التحديث ليست كلها قابلة للإيقاف.

لا تستخدم Registry لفرض مستوى لا تدعمه طبعتك، ولا توقف `DiagTrack` أو تغيّر نوع بدءها كطريقة عامة للخصوصية أو الأداء. استخدم سياسات Microsoft الموثقة في بيئة مُدارة، وتحقق من أثرها على تحديثات Windows والدعم والتشخيص.

📚 **مرجع:** [Microsoft — Configure Windows diagnostic data](https://learn.microsoft.com/en-us/windows/privacy/configure-windows-diagnostic-data-in-your-organization)
::: field الأمر أو المسار
Settings → Privacy & security → Diagnostics & feedback
::: field النتيجة المتوقعة
إيقاف إرسال البيانات التشخيصية الاختيارية مع بقاء المطلوب للتشغيل
::: field التراجع
رجّع Send optional diagnostic data إلى On من نفس الصفحة
::: field المصدر
https://learn.microsoft.com/en-us/windows/privacy/configure-windows-diagnostic-data-in-your-organization
::: end

::: card
id: p5-1773
title: 5.3. إدارة التطبيقات في الخلفية (المستوى المتقدم)
origin: الجزء الخامس: تحسين الأداء الشامل › 5.3. إدارة التطبيقات في الخلفية (المستوى المتقدم) › الأسطر 1773–1791
::: field ببساطة
بيوريك التطبيقات المثبتة من المتجر وبتشيل اللي مش محتاجه.
تحتاجه لما تلاقي برامج مدمجة بتحجز مساحة أو بتشتغل في الخلفية.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
🟡 متوسط — تعديل صلاحيات تطبيقات UWP (تقدير)
::: field المتطلبات
PowerShell (يفضّل تشغيله كمسؤول لتعديل صلاحيات الحزم) (تقدير)
::: field الخطوات
💡 الإعداد الأساسي مُغطى في الجزء التمهيدي (ت.1). هنا نتناول الفحص الشامل عبر PowerShell.

**عرض جميع التطبيقات وإذن الخلفية الخاص بها:**

**حظر تطبيق محدد من الخلفية برمجياً:**
::: field الأمر أو المسار
```powershell
Get-AppxPackage | Select-Object Name, PackageFullName | Sort-Object Name
```

```powershell
# الحصول على اسم الحزمة الكامل
$pkg = Get-AppxPackage -Name "*Weather*"

# سيحتاج المستخدم لتعديل الإعداد يدوياً من Settings → Apps
# لأن PowerShell لا يدعم تعديل BackgroundAppPermissions مباشرة في Win11
Write-Host "اسم الحزمة: $($pkg.PackageFullName)"
Write-Host "عدّل إذن الخلفية من: Settings → Apps → Installed apps → $($pkg.Name) → Advanced options"
```
::: field النتيجة المتوقعة
عرض التطبيقات المثبتة وأسمائها الكاملة، وحظر إذن الخلفية لتطبيق محدد
::: field التراجع
Settings ← Apps ← Installed apps ← Advanced options ← Background apps permissions: Always
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p5-1867
title: لـ NVIDIA
origin: الجزء الخامس: تحسين الأداء الشامل › 5.9. ضبط إعدادات بطاقة الرسوميات (NVIDIA/AMD) › الأسطر 1867–1895
::: field ببساطة
إعدادات كرت الشاشة من NVIDIA: جودة الصورة والأداء والتهيئة العامة.
تحتاجه لو بتلعب ألعاب وبتحب تضبط الأداء أو تحسّن شكل الصورة.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
لا ينطبق — إعدادات تعريف NVIDIA على أي إصدار Windows مدعوم
::: field مستوى الخطر
🟡 منخفض إلى متوسط — إعدادات عرض وتعريف (تقدير)
::: field المتطلبات
كرت NVIDIA وتعريف مثبّت + NVIDIA Control Panel
::: field الخطوات
| الإعداد | القيمة الموصى بها | السبب |
|---------|-------------------|-------|
| Power Management Mode | الافتراضي؛ جرّب Prefer Maximum Performance لملف لعبة محددة فقط | قد يزيد استهلاك الطاقة والحرارة، ولا يلزم تعميمه على كل التطبيقات |
| Texture Filtering - Quality | ابدأ بالافتراضي أو حسب جودة الصورة المطلوبة | High Performance قد يقلل الجودة؛ قارن داخل اللعبة |
| Vertical Sync | حسب الشاشة واللعبة؛ اختبر On/Off | إيقافه قد يسبب تمزق الصورة؛ لا توجد قيمة مثلى للجميع |
| Low Latency Mode | جرّبه عند غياب خيار أحدث داخل اللعبة | قد تتداخل فائدته مع NVIDIA Reflex أو إعدادات اللعبة؛ اختبر واحداً في كل مرة |
| Threaded Optimization | اتركه على إعداد التعريف الافتراضي | سلوك التطبيق والتعريف يحدد الفائدة؛ لا تفرض On لكل لعبة |
| **Shader Cache Size** | **Driver Default أو القيمة الافتراضية** | تجنب Unlimited كقاعدة عامة؛ يستهلك مساحة وقد لا يحسن كل لعبة |
| **Maximum Pre-rendered Frames** | **إن كان الخيار موجوداً، اتبع دليل اللعبة/التعريف** | قد لا يظهر في التعريفات الحديثة؛ لا تفرض قيمة Registry بديلة |
| **CUDA - GPUs** | All | يستخدم كل طاقة CUDA المتاحة |
| **OpenGL Rendering GPU** | اختر كرت NVIDIA صراحةً | يمنع التبديل التلقائي للـ iGPU |

💡 **ملاحظة:** إذا لاحظت تمزق الشاشة (Screen Tearing) بعد تعطيل V-Sync، فعّل Fast Sync بدلاً منه (إن دُعم).

**إعدادات الشاشة لـ NVIDIA [2026]:**

- تأكد من تعيين أعلى Refresh Rate مدعوم (144Hz / 165Hz / 240Hz)

- فعّل G-Sync إذا كانت شاشتك تدعمه: `Set up G-SYNC ← Enable G-SYNC`

- لـ HDR: شغّله من `Windows Settings → System → Display → HDR` (وليس من NVIDIA)
::: field الأمر أو المسار
```
انقر بزر الماوس الأيمن على سطح المكتب ← NVIDIA Control Panel
← Manage 3D Settings ← Global Settings
```

```
NVIDIA Control Panel ← Display ← Change resolution
```
::: field النتيجة المتوقعة
تطبيق الإعدادات على كل التطبيقات (Global) أو على لعبة محددة (Program Settings)
::: field التراجع
NVIDIA Control Panel ← Manage 3D Settings ← Restore Defaults (تقدير)
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p5-1897
title: لـ AMD
origin: الجزء الخامس: تحسين الأداء الشامل › 5.9. ضبط إعدادات بطاقة الرسوميات (NVIDIA/AMD) › الأسطر 1897–1917
::: field ببساطة
إعدادات كرت الشاشة من AMD: نفس الفكرة لكن بواجهة AMD.
تحتاجه لو عندك كرت AMD وعايز تضبط إعدادات الألعاب.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
لا ينطبق — إعدادات تعريف AMD على أي إصدار Windows مدعوم
::: field مستوى الخطر
🟡 منخفض إلى متوسط — إعدادات عرض وتعريف (تقدير)
::: field المتطلبات
كرت AMD وبرنامج AMD Software: Adrenalin Edition
::: field الخطوات
| الإعداد | القيمة الموصى بها |
|---------|-----------------|
| Graphics Profile | eSports أو Performance |
| Radeon Anti-Lag | اختبره في الألعاب المدعومة عند الحاجة لتقليل تأخر الإدخال |
| Radeon Boost | اختياري؛ قد يغيّر الدقة/جودة الصورة أثناء الحركة |
| Radeon Chill | اختياري لتقليل الطاقة والحرارة؛ لا تعطّله لمجرد وجوده |
| Wait for Vertical Refresh | حسب اللعبة والشاشة؛ قارن التمزق والاستجابة |
| **Surface Format Optimization** | اترك الافتراضي، وغيّره فقط إذا كان التطبيق/التعريف يوصي به | قد يؤثر على التوازن بين الأداء وجودة الصورة |
| **Power Efficiency** | اترك الإعداد الافتراضي؛ جرّب التغيير عند وجود سبب محدد | قد يغيّر استهلاك الطاقة/الأداء بحسب البطاقة والحمل |

💡 **FreeSync/HDMI 2.1 [2026]:** إذا كانت شاشتك تدعم FreeSync Premium، فعّله من `Radeon Software ← Display ← AMD FreeSync: Enabled`

📚 **مرجع:** [NVIDIA Control Panel Guide](https://www.nvidia.com/en-us/support/) | [AMD Radeon Software](https://www.amd.com/en/technologies/software)
::: field الأمر أو المسار
```
انقر بزر الماوس الأيمن على سطح المكتب ← AMD Radeon Software
← Gaming ← Global Graphics
```
::: field النتيجة المتوقعة
تطبيق ملف تعريف الأداء والإعدادات المختارة على الألعاب
::: field التراجع
AMD Software ← Gaming ← Global Graphics ← Reset إلى الافتراضي (تقدير)
::: field المصدر
https://www.nvidia.com/en-us/support/
::: end

::: card
id: p5-1919
title: 5.10. تعطيل Hardware Acceleration في المتصفحات
origin: الجزء الخامس: تحسين الأداء الشامل › 5.10. تعطيل Hardware Acceleration في المتصفحات › الأسطر 1919–1939
::: field ببساطة
تسريع الرسم في المتصفح بيستخدم كرت الشاشة في عرض الصفحات.
تحتاجه لو المتصفح بقى بطيء أو الصفحات بتظهر مشوهة، تجرب تقفله.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
لا ينطبق — إعداد متصفح (Chrome/Edge/Firefox) على أي إصدار Windows
::: field مستوى الخطر
🟡 متوسط.
::: field المتطلبات
متصفح حديث، والإعداد من صفحة إعدادات المتصفح نفسه
::: field الخطوات
**الآلية:** المتصفحات تستخدم GPU لتسريع عرض الصفحات والفيديو (Hardware Acceleration). في بعض الحالات (تعريفات قديمة، تعارضات رسومية) قد يسبب هذا تعليقاً أو استهلاكاً عالياً للموارد.

**Google Chrome / Microsoft Edge:**

**Mozilla Firefox:**

⚠️ **تحذير:** في معظم الحالات، أبقِ Hardware Acceleration مفعّلاً لأنه يُحسّن الأداء. عطّله فقط إذا:

- واجهت تعليقات متكررة في المتصفح

- لاحظت استهلاكاً عالياً غير مبرر لـ GPU

- يوجد تعارض مع تعريف كرت الشاشة
::: field الأمر أو المسار
```
Settings → System → Use hardware acceleration when available
→ Off (إذا واجهت مشاكل)
```

```
Settings → General → Performance
→ ألغِ تحديد "Use recommended performance settings"
→ ألغِ تحديد "Use hardware acceleration when available"
```
::: field النتيجة المتوقعة
المتصفح يعرض الصفحات بدون تسريع GPU؛ مفيد فقط عند مشاكل رسومية
::: field التراجع
رجّع Use hardware acceleration إلى On، أو فعّل Use recommended performance settings
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p16-2382
title: 16.3. Storage Spaces (تجميع أقراص وإتاحة)
origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › 16.3. Storage Spaces (تجميع أقراص وإتاحة) › الأسطر 2382–2396
::: field ببساطة
بتجمع أكتر من قرص في مساحة واحدة، وممكن تحمي البيانات لو قرص بايظ.
تحتاجه لو عندك أكتر من قرص وعايز مساحة أكبر أو حماية إضافية.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 — بعض ميزات Storage Spaces في الإصدارات المتقدمة (تقدير)
::: field مستوى الخطر
🟡 متوسط — إدارة أقراص وبيانات (تقدير)
::: field المتطلبات
نسخة احتياطية أو نقطة استعادة قبل التنفيذ
::: field الخطوات
Storage Spaces يجمع أقراصاً فعلية في مساحة منطقية بخيارات مرآة/Parity. لا يُعد بديلاً عن نسخة احتياطية منفصلة؛ فقد يتأثر المسبح بعطل متزامن أو تلف أو حذف/تشفير الملفات. تحمّل الأعطال والسعة الفعلية يعتمدان على عدد الأقراص ونوع التخطيط وإصدار Windows.

| النوع | الوصف | الحماية |
|-------|-------|---------|
| Simple | دمج الأقراص كقرص واحد (JBOD) | ❌ لا يوجد |
| Mirror (Two-way) | نسخة مطابقة على قرصين | ✅ قرص واحد |
| Mirror (Three-way) | نسخة مطابقة على 3 أقراص | ✅ قرصان |
| Parity | مزيج من الأداء والحماية | ✅ قرص واحد |

⚠️ **لا تسمِّ المرآة نسخة احتياطية:** Two-way Mirror قد يحافظ على الإتاحة عند تعطل قرص واحد وفق التخطيط، لكنه لا يحمي من حذف الملفات أو برمجية الفدية أو الحريق/سرقة الجهاز؛ احتفظ بنسخة مستقلة.

📚 **مرجع:** [Microsoft - Storage Spaces](https://learn.microsoft.com/en-us/windows-server/storage/storage-spaces/overview)
::: field الأمر أو المسار
Control Panel → Storage Spaces → Create a new pool and storage space
::: field النتيجة المتوقعة
مساحة تخزين منطقية بمساحة أكبر حسب النوع (Simple/Mirror/Parity)
::: field التراجع
Control Panel ← Storage Spaces ← Delete pool بعد نقل البيانات (تقدير)
::: field المصدر
https://learn.microsoft.com/en-us/windows-server/storage/storage-spaces/overview
::: end

::: card
id: p16-2439
title: 16.6. WriteCache Policy للـ SSD
origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › 16.6. WriteCache Policy للـ SSD › الأسطر 2439–2451
::: field ببساطة
تشغيل التخزين المؤقت على قرص SSD بيسرّع الكتابة عليه.
تحتاجه لو عندك SSD وحاسس إن الكتابة عليه بطيئة، وتعرف إن ده ممكن يأثر لو الكهرباء قطعت.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
🟡 متوسط.
::: field المتطلبات
SSD + Device Manager؛ يفضّل جهاز ببطارية أو UPS
::: field الخطوات
**الآلية:** Windows يملك وضع كتابة محافظ للحماية من فقدان البيانات عند انقطاع الكهرباء، لكنه يُبطئ الكتابة على SSD.

⚠️ **تحذير:** إذا انقطعت الكهرباء فجأة قد تفقد بيانات غير محفوظة. على اللابتوب مع البطارية هذا أأمن منه على الكمبيوتر المكتبي.
::: field الأمر أو المسار
```
Device Manager ← Disk Drives ← انقر يمين على SSD ← Properties
← Policies ← Better Performance ← ✔ Enable write caching
```
::: field النتيجة المتوقعة
تمكين write caching يسرّع الكتابة على SSD، مع خطر فقدان بيانات غير محفوظة عند انقطاع الكهرباء
::: field التراجع
Device Manager ← Disk Drives ← SSD ← Properties ← Policies ← ألغِ Enable write caching on the device
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p16-2453
title: 16.7. ReadyBoost - السر المنسي لأجهزة HDD
origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › 16.7. ReadyBoost - السر المنسي لأجهزة HDD › الأسطر 2453–2472
::: field ببساطة
ReadyBoost بيستخدم فلاشة سريعة كذاكرة مساعدة.
تحتاجه على جهاز قديم بقرص عادي (مش SSD) وذاكرته قليلة.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 — ReadyBoost موجود، لكنه مش مفيد مع SSD
::: field مستوى الخطر
🟢 آمن.
::: field المتطلبات
فلاشة USB 3.0 وجهاز بـHDD أو RAM أقل من 8GB
::: field الخطوات
**الآلية:** Windows يمكنه استخدام فلاشة USB كذاكرة تخزين مؤقت لتسريع HDD.

**متى يفيد:**

- ✅ إذا كان لديك HDD (وليس SSD)

- ✅ إذا كان RAM أقل من 8GB

- ❌ لا فائدة منه مع SSD

**الخطوات:**

💡 **نصيحة:** استخدم USB 3.0 أو أحدث للحصول على أفضل أداء.
::: field الأمر أو المسار
```
أدخل USB عالي السرعة (USB 3.0 أفضل)
File Explorer ← انقر يمين على USB ← Properties ← ReadyBoost
اختر: Use this device ← خصص 4-8GB
```
::: field النتيجة المتوقعة
Windows بيستخدم الفلاشة ككاش لتسريع قراءة الملفات من الـHDD
::: field التراجع
Properties ← ReadyBoost ← Do not use this device
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p28-2792
title: 28.3. إعدادات الطاقة: ابدأ بالافتراضي والقياس
origin: الجزء الثامن والعشرون: إدارة الحرارة والطاقة (Thermal & Power Management) › 28.3. إعدادات الطاقة: ابدأ بالافتراضي والقياس › الأسطر 2792–2807
::: field ببساطة
بيوريك خطة الطاقة الحالية وإعداداتها من غير ما تغيّر حاجة.
تحتاجه قبل ما تعدّل إعداد طاقة، تعرف القيمة الأصلية اللي ترجع لها.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 11
::: field مستوى الخطر
🟢 منخفض — قراءة فقط (تقدير)
::: field المتطلبات
powercfg مدمج؛ الاستعلام ما بيحتاجش صلاحيات مسؤول (تقدير)
::: field الخطوات
تؤثر خطة الطاقة في الاستجابة واستهلاك الكهرباء والحرارة. خيار الأداء الأقصى قد يزيد استهلاك الطاقة والضوضاء ولا يضمن تحسناً ملموساً؛ لا تضبط الحد الأدنى للمعالج على 100% ولا توقف ميزات توفير الطاقة كإعداد عام.

- استخدم **Settings → System → Power & battery → Power mode** في Windows 11 (قد تختلف الخيارات بحسب الجهاز)، أو خيارات الطاقة التي توفرها الشركة المصنّعة.

- اختر **Balanced/Recommended** للاستخدام المعتاد، واختبر وضعاً آخر فقط عند حاجة قابلة للقياس. على اللابتوب، قارن على الكهرباء والبطارية كلٌّ على حدة.

- اترك USB Selective Suspend وPCIe Link State Power Management والإعدادات المتقدمة على قيمها الافتراضية ما لم توثق الشركة المصنّعة حاجة محددة.

- قبل أي تغيير، احفظ الحالة الحالية وسجّل القياس؛ أعد الإعداد الافتراضي إذا لم يظهر أثر واضح أو ارتفعت الحرارة/استهلاك البطارية.

- تجنب نسخ أوامر `powercfg -set*valueindex` عشوائية؛ أسماء الإعدادات وتوفرها تختلف، والقيم الخاطئة قد تؤثر في السكون والأجهزة المتصلة.
::: field الأمر أو المسار
للاستعلام دون تعديل:

```cmd
powercfg /getactivescheme
powercfg /query
```
::: field النتيجة المتوقعة
عرض الخطة النشطة وإعداداتها بدون تعديل
::: field التراجع
لا ينطبق — البطاقة استعلام فقط
::: field المصدر
https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options
::: end

::: card
id: p31-2880
title: 31.1. اختيار جهاز الإخراج والإدخال
origin: الجزء الحادي والثلاثون: إعداد الصوت وتشخيصه › 31.1. اختيار جهاز الإخراج والإدخال › الأسطر 2880–2884
::: field ببساطة
بيخليك تختار السماعة أو الميكروفون الصح وتظبط مستواه.
تحتاجه لما الصوت يطلع من الجهاز الغلط أو الميكروفون مش شغال.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
🟢 منخفض — إعداد قابل للعكس (تقدير)
::: field المتطلبات
جهاز إخراج/إدخال موصول ومعرّف
::: field الخطوات
افتح **Settings → System → Sound**، واختر جهاز الإخراج والإدخال الصحيحين. تحقق من مستوى الصوت، الكتم، التوصيل، ومؤشر اختبار الجهاز قبل تعديل التعريفات. عند استخدام شاشة HDMI/USB أو سماعة Bluetooth، قد يختار Windows ذلك الجهاز تلقائياً.

في **More sound settings / Sound Control Panel**، اجعل الجهاز المقصود افتراضياً عند الحاجة. لا ترفع مستوى الميكروفون إلى 100% تلقائياً؛ ابدأ بمستوى يمنع التشويه والضوضاء واختبر التسجيل.
::: field الأمر أو المسار
Settings → System → Sound
::: field النتيجة المتوقعة
اختيار جهاز الصوت الافتراضي الصحيح للإخراج والإدخال
::: field التراجع
Settings ← System ← Sound ← رجّع الجهاز السابق كافتراضي
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p31-2886
title: 31.2. Enhancements والصوت المكاني
origin: الجزء الحادي والثلاثون: إعداد الصوت وتشخيصه › 31.2. Enhancements والصوت المكاني › الأسطر 2886–2893
::: field ببساطة
مؤثرات الصوت المكاني والتحسينات بتخلي الصوت أوضح أو أعلى.
تحتاجه لو الصوت في الأفلام أو الألعاب مش واضح، أو بتحب تحس بالصوت حواليك.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 — الخيارات تظهر حسب التعريف
::: field مستوى الخطر
🟢 منخفض — إعداد قابل للعكس (تقدير)
::: field المتطلبات
تعريف صوت يدعم المؤثرات (Equalizer/Spatial)
::: field الخطوات
قد توفر بعض الأجهزة والمؤثرات خيارات مثل Equalizer أو Loudness Equalization أو Virtualization؛ وقد لا تظهر مع كل تعريف. هذه المعالجة تغيّر الصوت وقد تزيد التشويه أو التأخير، ولا تعني تحسناً موضوعياً لكل المحتوى.

- عطّل المؤثرات مؤقتاً عند التشخيص، ثم اختبرها واحدة تلو الأخرى بمقطع تعرفه.

- يمكن تفعيل **Mono audio** من **Settings → Accessibility → Audio** عند الحاجة لدمج القناتين.

- تتوفر خيارات Spatial audio بحسب إصدار Windows والجهاز والتطبيق والترخيص. تحقق من الخيارات الظاهرة ووثائق مزودها؛ لا تفترض أن صيغة مدفوعة/مجانية أو توافقاً معيناً ثابت عبر الزمن.

- عند استخدام سماعات ألعاب، تحقق هل التطبيق نفسه يطبق محاكاة مكانية لتجنب معالجة مزدوجة.
::: field الأمر أو المسار
Settings → Accessibility → Audio
::: field النتيجة المتوقعة
تطبيق أو إيقاف المؤثرات لتشخيص الفرق في الصوت
::: field التراجع
أعد تفعيل Disable all enhancements أو رجّع المؤثرات لحالتها السابقة
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p31-2895
title: 31.3. Sample rate وExclusive mode
origin: الجزء الحادي والثلاثون: إعداد الصوت وتشخيصه › 31.3. Sample rate وExclusive mode › الأسطر 2895–2899
::: field ببساطة
بيحدد جودة الصوت اللي بيتبادلها الجهاز مع السماعة، والوضع الحصري اللي بيمنع غيرك من استخدامها.
تحتاجه لما تسمع تشويش أو تقطيع، أو لما برنامج صوتي يرفض يشتغل.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
🟢 منخفض — إعداد قابل للعكس (تقدير)
::: field المتطلبات
Sound Control Panel ← Playback ← Properties ← Advanced
::: field الخطوات
افتح خصائص جهاز التشغيل من **Sound Control Panel → Playback → Properties → Advanced** إذا كانت هذه الصفحة متاحة. اختر تنسيقاً يدعمه الجهاز والتطبيق؛ 24-bit أو 96 kHz لا يضمنان جودة مسموعة أعلى، وقد يسبب اختلاف التنسيقات إعادة أخذ عينات أو مشكلات توافق.

خيار **Allow applications to take exclusive control** مخصص لتطبيقات تحتاج وصولاً حصرياً. عطّله مؤقتاً فقط إذا كان التطبيق يحتجز الجهاز أو يسبب تعارضاً، ثم اختبره وأعد الخيار السابق إن لم يساعد.
::: field الأمر أو المسار
Control Panel → Playback → Properties → Advanced
::: field النتيجة المتوقعة
تثبيت تنسيق التشغيل والسماح أو المنع للوضع الحصري (Exclusive mode)
::: field التراجع
رجّع التنسيق الافتراضي وأعد تفعيل Allow applications to take exclusive control of this device
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p9-2973
title: 9.2. إعدادات كرت الشبكة المتقدمة
origin: الجزء التاسع: تحسين الشبكات › 9.2. إعدادات كرت الشبكة المتقدمة › الأسطر 2973–2983
::: field ببساطة
إعدادات كارت الشبكة المتقدمة بتتحكم في سرعة الاتصال وسلوكه.
تحتاجه لو النت بيفصل أو السرعة أقل من المتوقع وانت واثق من الراوتر.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
🟡 متوسط — إعدادات شبكة قد تقطع الاتصال مؤقتاً (تقدير)
::: field المتطلبات
تعريف الشبكة + Device Manager؛ بعض الخيارات تحتاج صلاحيات مسؤول (تقدير)
::: field الخطوات
| الإعداد | القيمة | السبب |
|---------|--------|-------|
| Roaming Aggressiveness | ابدأ بالافتراضي؛ عدّله إذا كان الانتقال بين نقاط الوصول مشكلة | Lowest قد يضعف الانتقال؛ Highest قد يزيد المسح واستهلاك الطاقة |
| Transmit Power | ابدأ بالافتراضي؛ ارفعها فقط إذا كانت الإشارة ضعيفة | الأعلى لا يضمن أفضل اتصال وقد يزيد التداخل/استهلاك الطاقة |
| Throughput Booster | اترك الافتراضي ما لم توصي الشركة بخلاف ذلك | تختلف التسمية والأثر حسب التعريف؛ لا توجد قيمة مخصصة لكل الألعاب |
| Jumbo Packet | لا تفعّله إلا إذا دعمته كل الأجهزة والمسار | قيمة MTU غير المتوافقة قد تمنع الاتصال أو تجزئ الحزم |
| Wireless Mode | Auto أو القيمة المدعومة من نقطة الوصول | حصرها في معيار واحد قد يمنع الاتصال بشبكات أقدم |
::: field الأمر أو المسار
Device Manager → Network Adapters → [كرتك] → Properties → Advanced
::: field النتيجة المتوقعة
تغيير سلوك كرت الشبكة حسب القيم المختارة (التجوال، القدرة، إلخ)
::: field التراجع
Device Manager ← Network Adapters ← Properties ← Advanced ← Restore Defaults أو رجّع كل خيار لقيمته (تقدير)
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p9-2992
title: 9.4. تحسين إعدادات DNS
origin: الجزء التاسع: تحسين الشبكات › 9.4. تحسين إعدادات DNS › الأسطر 2992–3013
::: field ببساطة
بيخليك تغيّر سيرفر أسماء المواقع اللي بيستخدمه جهازك.
تحتاجه لو الصفحات بتتأخر في الفتح، أو بعض المواقع مش بتفتح خالص.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 — المسار تحت Advanced network settings في Win11
::: field مستوى الخطر
🟢 آمن.
::: field المتطلبات
صلاحيات مسؤول لتعديل خصائص المحول (تقدير)
::: field الخطوات
**الآلية:** DNS يترجم اسم النطاق إلى عنوان IP. تغيير المحلّل قد يؤثر في زمن حل الاسم والخصوصية والتصفية، لكنه لا يقلل عادةً زمن Ping بعد بدء الاتصال ولا يضمن تسريع التصفح؛ أداء المحلّلات يختلف حسب موقعك وشبكتك.

| مزود DNS | Primary | Secondary | المميزات |
|---------|---------|-----------|---------|
| **Google Public DNS** | 8.8.8.8 | 8.8.4.4 | محلّل عام؛ اختبر زمن الاستجابة وسياسة الخصوصية المناسبة لك |
| **Cloudflare DNS** | 1.1.1.1 | 1.0.0.1 | محلّل عام مع سياسة خصوصية منشورة؛ السرعة تختلف بحسب المسار والموقع |
| **OpenDNS** | 208.67.222.222 | 208.67.220.220 | ميزات التصفية تعتمد على الخدمة/الإعداد؛ لا تفترض أن العناوين العامة وحدها تحجب المواقع الضارة |

💡 **نصيحة:** لا يوجد مزوّد أسرع للجميع. قارن زمن حل الأسماء والموثوقية من شبكتك، واختر سياسة الخصوصية/التصفية التي تناسبك. إذا لم يتحسن شيء أو تعطلت خدمات داخلية، أعد إعداد DNS إلى تلقائي (DHCP).

📚 **مرجع:** [Cloudflare - 1.1.1.1](https://1.1.1.1/dns/) | [Google Public DNS](https://developers.google.com/speed/public-dns)
::: field الأمر أو المسار
```
Settings → Network & Internet → Advanced network settings
→ More network adapter options
→ انقر نقراً مزدوجاً على اتصالك (Wi-Fi أو Ethernet)
→ Properties → Internet Protocol Version 4 (TCP/IPv4) → Properties
→ Use the following DNS server addresses
```
::: field النتيجة المتوقعة
الجهاز بيستخدم محلل DNS المختار؛ التأثير في زمن حل الأسماء فقط
::: field التراجع
IPv4 Properties ← Obtain DNS server address automatically
::: field المصدر
https://1.1.1.1/dns/
::: end

::: card
id: p9-3015
title: 9.5. تعطيل بروتوكولات
origin: الجزء التاسع: تحسين الشبكات › 9.5. تعطيل بروتوكولات › الأسطر 3015–3031
::: field ببساطة
بيشيل بروتوكولات شبكة مش محتاجها من كارت الشبكة.
تحتاجه لو عايز تقلل الثغرات أو تحل مشكلة مشاركة ملفات قديمة.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
🟢 آمن (إذا لم تشارك ملفات على شبكة محلية).
::: field المتطلبات
مافيش مشاركة ملفات أو طابعات ولا Remote Desktop داخلي
::: field الخطوات
**الآلية:** تُبقي Windows يستمع على منافذ الشبكة لطلبات المشاركة، مما يستهلك موارد طفيفة ويفتح سطحاً هجومياً.

⚠️ **تحذير:** لا تعطّل هذه إذا:

- تشارك ملفات أو طابعات على شبكة منزلية/عمل

- تستخدم Remote Desktop داخلياً

- تحتاج إلى الوصول لمشاركات شبكية (Network Shares)
::: field الأمر أو المسار
```
Network adapter → Properties
→ ألغِ تحديد:
  ❌ File and Printer Sharing for Microsoft Networks
  ❌ Client for Microsoft Networks (إذا لا تحتاجه)
  ❌ Link-Layer Topology Discovery Responder
```
::: field النتيجة المتوقعة
عدد الخدمات اللي بتستمع على الشبكة يقل، فيقل السطح الهجومي
::: field التراجع
أعد تحديد File and Printer Sharing for Microsoft Networks وClient for Microsoft Networks في خصائص المحول
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p10-3480
title: 10.2. BitLocker بدون TPM
origin: الجزء العاشر: الأمن المتقدم › 10.2. BitLocker بدون TPM › الأسطر 3480–3487
::: field ببساطة
BitLocker بيشفّر القرص، ولو مفيش شريحة أمان ممكن تفعّله بشرط إضافي.
تحتاجه لو جهازك مفيهوش TPM وعايز تشفّر القرص بردو.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10/11 Pro وEnterprise — gpedit مش في Home (تقدير)
::: field مستوى الخطر
🟡 متوسط — تشفير قرص؛ فقدان مفتاح الاسترداد يعني فقدان البيانات (تقدير)
::: field المتطلبات
طبعة فيها Group Policy + كلمة مرور أو فلاش USB عند الإقلاع
::: field الخطوات
**الإعداد:** Require additional authentication at startup → Enabled → Allow BitLocker without a compatible TPM

💡 **البديل:** استخدم كلمة مرور أو فلاش USB عند الإقلاع.

📚 **مرجع:** [Microsoft - BitLocker](https://learn.microsoft.com/en-us/windows/security/information-protection/bitlocker/bitlocker-overview)
::: field الأمر أو المسار
GPEdit → Administrative Templates → Windows Components → BitLocker Drive Encryption → Operating System Drives
::: field النتيجة المتوقعة
BitLocker يشتغل على جهاز بدون TPM مع مصادقة إضافية عند الإقلاع
::: field التراجع
رجّع السياسة إلى Not Configured، وفكّ التشفير قبل تعطيل BitLocker (تقدير)
::: field المصدر
https://learn.microsoft.com/en-us/windows/security/information-protection/bitlocker/bitlocker-overview
::: end

::: card
id: p13-4430
title: 13.3. ضبط أداء WSL2
origin: الجزء الثالث عشر: WSL2 — Linux داخل Windows › 13.3. ضبط أداء WSL2 › الأسطر 4430–4444
::: field ببساطة
بيحدد قد إيه لينكس اللي جوه Windows يقدر يستخدم من ذاكرة ومعالجات.
تحتاجه لو WSL بياخد موارد الجهاز كله أو بطيء في شغلك.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 (2004 فأحدث) و11 مع WSL2 (تقدير)
::: field مستوى الخطر
🟡 متوسط — حدود غير مناسبة تعطّل عمليات Linux (تقدير)
::: field المتطلبات
WSL2 مثبت + ملف %UserProfile%\.wslconfig
::: field الخطوات
**تحديد سقف موارد WSL2 اختيارياً** — أنشئ ملف `.wslconfig` في مجلد المستخدم `%UserProfile%` فقط إذا كان حمل WSL يسبب ضغطاً ملحوظاً على Windows:

هذه حدود للـVM وليست حجزاً مسبقاً للموارد؛ القيم الافتراضية تختلف مع نسخة WSL. لا توقف swap دون سبب مقاس، فقد يؤدي ذلك إلى نفاد الذاكرة وتعطل عمليات Linux. دعم GPU يكون مفعّلاً افتراضياً عند التوافق؛ اتركه كما هو ما لم تتبع إعداداً موثقاً لحالة محددة.

⚠️ بعد التعديل أوقف VM بـ`wsl --shutdown` ثم ابدأ توزيعتك مجدداً. تحقق من الإعدادات المدعومة في إصدار WSL المثبت.

📚 **مرجع:** [Microsoft — WSL configuration](https://learn.microsoft.com/en-us/windows/wsl/wsl-config)
::: field الأمر أو المسار
```ini
[wsl2]
# أمثلة على حدود عليا؛ اخترها وفق RAM وحمل العمل
memory=8GB
processors=4
swap=2GB
```
::: field النتيجة المتوقعة
حدود موارد VM الـWSL2 (ذاكرة/معالجات/swap) بدل الاستهلاك غير المحدود
::: field التراجع
احذف ملف .wslconfig أو امسح الأسطر، ثم wsl --shutdown (تقدير)
::: field المصدر
https://learn.microsoft.com/en-us/windows/wsl/wsl-config
::: end

::: card
id: p14-4568
title: 14.2. إنشاء جهاز افتراضي (VM)
origin: الجزء الرابع عشر: Hyper-V وبيئات الاختبار › 14.2. إنشاء جهاز افتراضي (VM) › الأسطر 4568–4592
::: field ببساطة
بيعملك جهاز وهمي جوه جهازك تجرب عليه من غير ما تخاطر بالنظام الأصلي.
تحتاجه لما تحب تجرب نظام أو برنامج خطر في بيئة معزولة.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10/11 Pro وEnterprise وEducation (Hyper-V) (تقدير)
::: field مستوى الخطر
🟡 متوسط — إنشاء VM بياكل مساحة وموارد (تقدير)
::: field المتطلبات
Hyper-V مفعّل + ISO مرخّص + مساحة كافية + vSwitch موجود
::: field الخطوات
⚠️ يتطلب المثال ISO نظام تشغيل مرخصاً ومتوافقاً، ومساحة كافية. حدّد مساراً محلياً مناسباً؛ لا تضع ملفات VM داخل مجلد مزامن سحابياً. تأكد من وجود Hyper-V switch مناسب قبل الإنشاء.

بعد تثبيت نظام الضيف، أخرج ISO أو غيّر ترتيب الإقلاع. قد يختلف اسم الـswitch؛ اعرض الموجود باستخدام `Get-VMSwitch` واستخدم ما يناسب شبكة الاختبار.

| الإعداد | اعتبارات |
|---------|----------|
| Generation | اختر Generation 2 لمعظم أنظمة UEFI الحديثة؛ راجع توافق نظام الضيف. |
| RAM / CPU | خصص ما يحتاجه الضيف دون حرمان Windows المضيف؛ ابدأ بحدود متواضعة ثم راقب. |
| VHDX | القرص الديناميكي يوفر مساحة أولية لكنه قد ينمو حتى الحد المحدد؛ راقب السعة الحرة. |
::: field الأمر أو المسار
```powershell
# أنشئ مجلد التخزين، ثم عدّل المسارات قبل التشغيل
New-Item -ItemType Directory -Path 'D:\VMs' -Force | Out-Null
New-VM -Name 'TestVM' -MemoryStartupBytes 4GB -Generation 2 `
    -NewVHDPath 'D:\VMs\TestVM.vhdx' -NewVHDSizeBytes 60GB `
    -Path 'D:\VMs' -SwitchName 'Default Switch'

# أرفق ISO رسمياً متوافقاً، ثم اجعله وسيط الإقلاع الأول
Add-VMDvdDrive -VMName 'TestVM' -Path 'D:\ISO\Windows.iso'
$dvd = Get-VMDvdDrive -VMName 'TestVM'
Set-VMFirmware -VMName 'TestVM' -FirstBootDevice $dvd
Start-VM -Name 'TestVM'
```
::: field النتيجة المتوقعة
جهاز افتراضي Generation 2 بذاكرة 4GB وقرص VHD جديد
::: field التراجع
Remove-VM -Name 'TestVM' ثم احذف ملفات الـVHD (تقدير)
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p14-4608
title: 14.4. موارد الجلسة المحسّنة
origin: الجزء الرابع عشر: Hyper-V وبيئات الاختبار › 14.4. موارد الجلسة المحسّنة › الأسطر 4608–4618
::: field ببساطة
بيخلي شاشة الجهاز الوهمي تبقى بجودة أعلى وتمرر الأجهزة من الجهاز الأصلي.
تحتاجه لو الجهاز الوهمي ببطء في العرض أو الأجهزة مش بتظهر جواه.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10/11 Pro مع Hyper-V (تقدير)
::: field مستوى الخطر
منخفض — قراءة فقط بلا تغيير
::: field المتطلبات
صلاحيات المسؤول (Administrator)
::: field الخطوات
الجلسة المحسّنة ليست مشاركة مجلد تلقائية، ولا تدعمها كل أنظمة الضيف. للضيف Windows المدعوم، فعّل Enhanced Session Mode على المضيف، ثم عند الاتصال اختر موارد محلية محددة من نافذة VMConnect. لا تشارك أقراصاً أو حافظة أو أجهزة إلا عند الحاجة، خصوصاً في VM غير موثوق.

تحقق من توافق نظام الضيف وإعداداته قبل الاعتماد على النسخ/اللصق أو إعادة توجيه الموارد. للملفات، استخدم ISO للقراءة فقط أو طريقة مشاركة ضيقة ومؤقتة بدلاً من مشاركة مجلد حساس.
::: field الأمر أو المسار
قد يضبط النقل لهذا الضيف Windows باستخدام PowerShell كمسؤول:

```powershell
Set-VM -VMName 'TestVM' -EnhancedSessionTransportType HvSocket
```
::: field النتيجة المتوقعة
نقل الجلسة عبر HvSocket مع اختيار الموارد المحلية المشاركة من VMConnect
::: field التراجع
Set-VM -VMName 'TestVM' -EnhancedSessionTransportType Auto، أو عطّل Enhanced Session Mode (تقدير)
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p15-4641
title: 15.1. التفعيل
origin: الجزء الخامس عشر: Windows Sandbox › 15.1. التفعيل › الأسطر 4641–4650
::: field ببساطة
بيشغّل ميزة البيئة المعزولة في Windows.
تحتاجه لما تحب تفتح برنامج مش واثق فيه في بيئة بتتمسح لوحدها.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10
::: field مستوى الخطر
🟢 منخفض — ميزة معزولة وقابلة للإيقاف (تقدير)
::: field المتطلبات
🔴 Windows 10/11 Pro أو Enterprise | تفعيل Virtualization في BIOS
::: field الخطوات
أو: `Turn Windows features on or off → Windows Sandbox ✅`

📚 **مرجع:** [Microsoft - Windows Sandbox](https://learn.microsoft.com/en-us/windows/security/threat-protection/windows-sandbox/windows-sandbox-overview)
::: field الأمر أو المسار
```powershell
Enable-WindowsOptionalFeature -Online -FeatureName "Containers-DisposableClientVM"
```
::: field النتيجة المتوقعة
ميزة Containers-DisposableClientVM مفعّلة وWindows Sandbox متاح من قائمة Start
::: field التراجع
Disable-WindowsOptionalFeature -Online -FeatureName 'Containers-DisposableClientVM' أو ألغِ التحديد من Windows features
::: field المصدر
https://learn.microsoft.com/en-us/windows/security/threat-protection/windows-sandbox/windows-sandbox-overview
::: end

::: card
id: p15-4652
title: 15.2. إعداد Sandbox بأقل صلاحيات ومشاركة
origin: الجزء الخامس عشر: Windows Sandbox › 15.2. إعداد Sandbox بأقل صلاحيات ومشاركة › الأسطر 4652–4666
::: field ببساطة
إعدادات البيئة المعزولة: تشغيل الشبكة أو إيقافها، والذاكرة، والمشاركة.
تحتاجه لو عايز بيئة أضيق وأأمن أو محتاج تنقل ملفات جواها.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10/11 Pro وEnterprise وEducation (تقدير)
::: field مستوى الخطر
منخفض — قراءة فقط بلا تغيير
::: field المتطلبات
Windows Sandbox مفعّل + ملف .wsb
::: field الخطوات
ملفات `.wsb` قد تفعّل الشبكة وGPU وتشارك مجلدات المضيف أو تشغّل أوامر عند البدء. لفتح ملف غير موثوق، لا تشارك مجلدات حساسة ولا تشغّل `LogonCommand`، وعطّل الشبكة وvGPU ما لم تكن تحتاجهما.

انقل عينة الاختبار عبر وسيط مناسب وفق سياسة جهازك، ولا تفتحها على المضيف. إذا اضطررت لمشاركة ملف، استخدم مجلداً منفصلاً يحوي نسخة غير حساسة واجعله للقراءة فقط، ثم أزله بعد الجلسة. لا تعتمد على Sandbox وحده لتحليل عينات شديدة الخطورة.
::: field الأمر أو المسار
مثال إعداد بسيط:

```xml
<Configuration>
  <Networking>Disable</Networking>
  <vGPU>Disable</vGPU>
  <MemoryInMB>4096</MemoryInMB>
</Configuration>
```
::: field النتيجة المتوقعة
تشغيل Sandbox بدون شبكة وبدون vGPU وبحد ذاكرة 4GB
::: field التراجع
اقفل الـSandbox — الإعدادات في ملف .wsb ومش بتتغير على المضيف
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p26-4707
title: 26.2. Smart App Control — موازنة الحماية والتوافق
origin: الجزء السادس والعشرون: ميزات Windows 11 المتقدمة والأمان › 26.2. Smart App Control — موازنة الحماية والتوافق › الأسطر 4707–4714
::: field ببساطة
حماية ذكية بتقرر تسمح للبرنامج ولا لأ حسب سمعته وتوقيعه.
تحتاجه لو برامج شغلك بتتقفل، تعرف إن الحماية دي ممكن تكون السبب.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 11 (بس) — وغالباً متاح على تثبيت نظيف (تقدير)
::: field مستوى الخطر
🟡 ميزة حماية ضد التطبيقات غير الموثوقة أو الضارة؛ إيقافها يقلل طبقة حماية، ولا يُعد تحسين أداء عاماً.
::: field المتطلبات
Windows 11 بحالة تثبيت نظيفة؛ الخيار مش متاح دايماً بعدين (تقدير)
::: field الخطوات
**الآلية:** تستخدم سمعة التطبيق والتوقيع وخدمة الحماية لتقرير السماح أو الحظر؛ قد تمنع تطبيقاً غير موقّع حتى لو كان مقصوداً.

إذا حُظر تطبيق شرعي، تحقق من مصدره وتوقيعه واطلب نسخة موقعة/محدثة من المطور قبل التفكير في الإيقاف. إن أوقفتها من **Windows Security → App & browser control → Smart App Control settings**، تأكد من إصدار Windows وإمكانية إعادة تفعيلها في جهازك؛ السلوك والخيارات قد تختلف بالإصدار والسياسة.

📚 **مرجع:** [Microsoft Support — Smart App Control FAQ](https://support.microsoft.com/en-us/windows/security/threat-malware-protection/smart-app-control-frequently-asked-questions)
::: field الأمر أو المسار
Windows Security ← App & browser control ← Smart App Control
::: field النتيجة المتوقعة
Windows بيحظر التطبيقات غير الموثوقة حسب السمعة والتوقيع
::: field التراجع
Windows Security ← App & browser control ← Smart App Control ← Off — والرجوع لـOn مش مضمون بدون إعادة تثبيت
::: field المصدر
https://support.microsoft.com/en-us/windows/security/threat-malware-protection/smart-app-control-frequently-asked-questions
::: end

::: card
id: p26-4716
title: 26.3. Recall — إعداد اختياري للقطات الشاشة
origin: الجزء السادس والعشرون: ميزات Windows 11 المتقدمة والأمان › 26.3. Recall — إعداد اختياري للقطات الشاشة › الأسطر 4716–4723
::: field ببساطة
Recall بياخد لقطات من شاشتك كل فترة ويحفظها على الجهاز.
تحتاجه لو حابب ترجع لحاجة شوفتها قبل كده، وتعرف إن ده بيتحكم في الخصوصية.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
أجهزة Copilot+ فقط (Windows 11)
::: field مستوى الخطر
🟡 يعتمد على قرار المستخدم وإعدادات الخصوصية؛ لا يعمل حفظ اللقطات تلقائياً دون اختيار/تفعيل على الأجهزة المؤهلة.
::: field المتطلبات
جهاز Copilot+ مؤهل + Windows Hello
::: field الخطوات
**الآلية:** على أجهزة Copilot+ المؤهلة، يمكن لـRecall حفظ لقطات دورية محلياً لمساعدتك على البحث عن محتوى سابق. اللقطات مشفرة ومحمية بحساب Windows Hello، ويمكن ضبط التطبيقات والمواقع واستبعادها وإيقاف الحفظ أو حذفه.

لإدارة الخيار: **Settings → Privacy & Security → Recall & snapshots**. راجع سياسات الخصوصية ومتطلبات الجهاز قبل التفعيل؛ أوقف **Save snapshots** أو احذف البيانات من الصفحة نفسها إذا لم ترغب في الاحتفاظ بها. لا حاجة لتعطيله فوراً على جهاز لم يُفعّل حفظ اللقطات.

📚 **مرجع:** [Microsoft Support — Recall privacy and controls](https://support.microsoft.com/en-us/windows/ai/ai-features/retrace-your-steps-with-recall)
::: field الأمر أو المسار
Settings → Privacy & Security → Recall & snapshots
::: field النتيجة المتوقعة
حفظ لقطات دورية مشفّرة محلياً للبحث في المحتوى السابق
::: field التراجع
Settings ← Privacy & Security ← Recall & snapshots ← إيقاف الحفظ وحذف اللقطات
::: field المصدر
https://support.microsoft.com/en-us/windows/ai/ai-features/retrace-your-steps-with-recall
::: end

::: card
id: p26-4733
title: 26.5. إعدادات TPM 2.0 المتقدمة
origin: الجزء السادس والعشرون: ميزات Windows 11 المتقدمة والأمان › 26.5. إعدادات TPM 2.0 المتقدمة › الأسطر 4733–4770
::: field ببساطة
بيوريك حالة شريحة الأمان TPM وإصدارها.
تحتاجه لو بتفعّل BitLocker أو بتشوف ليه Windows 11 رافض يتثبت.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 11
::: field مستوى الخطر
🟡 متوسط — لا تُغيّر إلا إذا فهمت التأثير.
::: field المتطلبات
TPM موجود ومفعّل من UEFI/BIOS + صلاحيات مسؤول
::: field الخطوات
**الآلية:** TPM 2.0 يخزن مفاتيح وبيانات أمان ويشارك في الإقلاع الموثوق وميزات مثل BitLocker وWindows Hello. لا يُعد تعطيله تحسين أداء عاماً؛ عالج مشكلة TPM المحددة قبل التفكير في مسح الشريحة.

**التحقق من حالة TPM:**

**مسح TPM — إجراء استرداد أخير، لا تستخدمه لتحسين الأداء:**

🔴 مسح TPM يحذف المفاتيح المخزنة فيه وقد يطلب مفاتيح استرداد BitLocker أو يعطل مؤقتاً Windows Hello وشهادات/اعتمادات تعتمد على الشريحة. لا تتابع إلا بعد حفظ مفتاح الاسترداد خارج الجهاز، والتحقق من أنك تملكه فعلاً، ومراجعة مسؤول المؤسسة عند انطباق ذلك. لا تشارك مخرجات الأمر التالي لأنها قد تتضمن معلومات استرداد حساسة.

**تشخيص مشاكل TPM في Windows 11:**

| المشكلة | الفحص الأولي | الإجراء الآمن |
|---------|--------------|---------------|
| TPM لا يظهر | `tpm.msc` و`Get-Tpm` | تحقق من دعم الجهاز وإعداد UEFI مع دليل الشركة؛ لا تغيّر إعدادات BIOS عشوائياً. |
| خطأ "TPM is not ready" | `Get-Tpm` وسجل الحدث المحدد | ثبّت تحديثات Windows والتعريف/الـfirmware المعتمد؛ لا تمسح TPM قبل حفظ مفاتيح الاسترداد. |
| اشتباه بتأثير على الأداء | سجل الأداء/الحرارة والحمل | لا تُعطّل TPM أو سياسات الشهادات كحل عام؛ افصل التشخيص الأمني عن قياس الأداء. |

📚 **مرجع:** [Microsoft - TPM Fundamentals](https://learn.microsoft.com/en-us/windows/security/hardware-security/tpm/tpm-fundamentals)
::: field الأمر أو المسار
```cmd
:: فحص TPM عبر CMD
tpm.msc
```

```powershell
# أو عبر PowerShell
Get-Tpm | Select-Object TpmPresent, TpmReady, TpmEnabled, TpmActivated, TpmOwned, RestartPending
```

```powershell
# قراءة معلومات الحماية فقط؛ احفظ مفتاح الاسترداد في مكان آمن خارج الجهاز
manage-bde -protectors -get C:

# أمر مسح عالي الأثر — لا تشغّله إلا كجزء من إجراء استرداد موثق
Initialize-Tpm -AllowClear -AllowPhysicalPresence
```
::: field النتيجة المتوقعة
عرض حالة TPM (Present/Ready/Enabled/Owned) بدون تغيير
::: field التراجع
لا ينطبق — البطاقة فحص؛ مسح TPM إجراء استرداد مش قابل للتراجع
::: field المصدر
https://learn.microsoft.com/en-us/windows/security/hardware-security/tpm/tpm-fundamentals
::: end

::: card
id: p26-4796
title: 26.7. Auto HDR — الضبط الدقيق
origin: الجزء السادس والعشرون: ميزات Windows 11 المتقدمة والأمان › 26.7. Auto HDR — الضبط الدقيق › الأسطر 4796–4828
::: field ببساطة
بيحسّن الصورة على شاشات HDR ويشتغل تلقائي مع الألعاب.
تحتاجه لو شاشتك بتدعم HDR وعايز الألعاب تبان أحسن.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 11
::: field مستوى الخطر
🟡 آمن.
::: field المتطلبات
شاشة HDR متوافقة، إصدار Windows وتعريف رسومي يدعمان الميزة، ولعبة ضمن قائمة/سلوك الدعم. لا توجد فئة سطوع واحدة مثل DisplayHDR 600 مطلوبة لكل الحالات؛ راجع دعم جهازك واللعبة.
::: field الخطوات
**الآلية:** يحاول Auto HDR توسيع نطاق السطوع/الألوان لبعض ألعاب SDR المتوافقة عند عرضها على شاشة HDR. الدعم والنتيجة يعتمدان على إصدار Windows واللعبة والشاشة والتعريف؛ لا يعني ذلك تحويل كل تطبيق أو صورة إلى HDR بجودة أصلية.

**التفعيل والضبط:**

**Calibration متقدم (Windows 11 24H2):**

استخدم **Settings → System → Display → HDR** للتحقق من ظهور الخيارات وضبطها. اعتمد واجهة Windows ومعايرة الشاشة؛ لا تضف قيمة Registry عامة لتفعيل HDR، لأن توفر الميزة وطريقة تخزين إعداداتها يختلفان حسب الجهاز والبناء.

| الإعداد | طريقة الضبط |
|---------|-------------|
| Auto HDR intensity | اضبطه بصرياً لكل لعبة مدعومة؛ لا توجد نسبة مثلى عامة. |
| SDR content brightness | عايره في ظروف الإضاءة التي تستخدمها؛ لا تعتمد رقماً ثابتاً بوحدة nits لكل شاشة. |
| HDR brightness | استخدم أداة معايرة Windows ومواصفات الشاشة، ثم اختبر محتوى فعلياً. |

⚠️ **ملاحظة:** بعض الألعاب تبدو "مشبّعة" أو "مغسولة" مع Auto HDR — عطّله لهذه الألعاب تحديداً من Xbox Game Bar.

📚 **مرجع:** [Microsoft - Auto HDR](https://support.microsoft.com/en-us/windows/hardware/display-graphics/use-auto-hdr-for-better-gaming-in-windows)
::: field الأمر أو المسار
```
Settings → System → Display → HDR
→ Use HDR: On
→ Auto HDR: On
→ HDR video streaming: On (إذا دعمت الشاشة)
```

```
Settings → System → Display → HDR → Calibrate your display for HDR
→ أو ابحث عن "Windows HD Color Settings"
```
::: field النتيجة المتوقعة
توسيع السطوع والألوان لألعاب SDR متوافقة عند عرضها على شاشة HDR
::: field التراجع
Settings ← System ← Display ← HDR ← Auto HDR: Off
::: field المصدر
https://support.microsoft.com/en-us/windows/hardware/display-graphics/use-auto-hdr-for-better-gaming-in-windows
::: end

::: card
id: p29-4862
title: 29.2. تخصيص Quick Settings وشريط المهام
origin: الجزء التاسع والعشرون: ميزات Windows 11 بحسب الإصدار › 29.2. تخصيص Quick Settings وشريط المهام › الأسطر 4862–4882
::: field ببساطة
بيخليك ترتب الأزرار السريعة في شريط المهام على مزاجك.
تحتاجه لو محتاج توصل لحاجة بسرعة من غير ما تدور في الإعدادات.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 11 — Quick Settings وWin + A
::: field مستوى الخطر
🟢 آمن.
::: field المتطلبات
Settings — مفيش صلاحيات مسؤول (تقدير)
::: field الخطوات
**Quick Settings (تتوفر التفاصيل بحسب البناء):**

**إدارة أسطح المكتب الافتراضية:**

**تخصيص شريط المهام:** استخدم **Settings → Personalization → Taskbar** للتحكم بالأيقونات والعناصر المتاحة، و**Taskbar behaviors → Taskbar alignment** لمحاذاة العناصر إذا دعمها البناء. لا تستخدم مفاتيح Registry من قوائم قديمة؛ بعضها لا يؤدي الوصف المنسوب إليه أو يتغير بين الإصدارات.
::: field الأمر أو المسار
```
Win + A → انقر على أيقونة القلم (تعديل)
→ اسحب الأزرار لإعادة ترتيبها
→ أضف: Bluetooth, Night Light, Mobile Hotspot
→ احذف: ما لا تستخدمه
```

```
Win + Tab → New Desktop
→ انقر بزر الأيمن على Desktop → Rename
→ اسحب نوافذ بين Desktops
→ Win + Ctrl + ← / → للتنقل
```
::: field النتيجة المتوقعة
ترتيب أزرار Quick Settings وتخصيص عناصر شريط المهام وأسطح المكتب الافتراضية
::: field التراجع
Settings ← Personalization ← Taskbar ← رجّع العناصر، وأعد ترتيب أزرار Quick Settings يدوياً (تقدير)
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p29-4884
title: 29.3. إدارة Widgets
origin: الجزء التاسع والعشرون: ميزات Windows 11 بحسب الإصدار › 29.3. إدارة Widgets › الأسطر 4884–4888
::: field ببساطة
بيخفي زر الأخبار والودجات من شريط المهام.
تحتاجه لو الشريط زحمة ومش بتستخدم الودجات.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 11 — خيار Widgets في شريط المهام
::: field مستوى الخطر
🟢 إعداد واجهة قابل للعكس؛ لا تفترض أنه يحقق تحسناً ملموساً في الأداء.
::: field المتطلبات
Settings — مفيش صلاحيات مسؤول (تقدير)
::: field الخطوات
لإخفاء زر Widgets استخدم **Settings → Personalization → Taskbar → Widgets: Off** إذا ظهر الخيار. هذا يغيّر ظهور العنصر ولا يثبت أن جميع مكوناته أزيلت أو أن مقداراً محدداً من RAM/CPU سيُحرر. تجنب إزالة حزمة Web Experience Host أو تغيير سياسة Registry كحل عام؛ قد تتأثر وظائف تعتمد عليها وقد تختلف الإعدادات بحسب الإصدار والمؤسسة.
::: field الأمر أو المسار
Settings → Personalization → Taskbar → Widgets: Off
::: field النتيجة المتوقعة
زر Widgets يختفي من شريط المهام (من غير إزالة الحزمة)
::: field التراجع
Settings ← Personalization ← Taskbar ← Widgets: On
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p29-4890
title: 29.4. ميزات متفرقة جديدة في Windows 11 2026
origin: الجزء التاسع والعشرون: ميزات Windows 11 بحسب الإصدار › 29.4. ميزات متفرقة جديدة في Windows 11 2026 › الأسطر 4890–4915
::: field ببساطة
ميزات جديدة في Windows 11 الأخيرة وإزاي تظبطها أو تقفلها.
تحتاجه بعد تحديث كبير لقيت فيه حاجات جديدة مش عارفها.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 11 — ضغط 7z/TAR من 24H2 فأحدث
::: field مستوى الخطر
🟢 آمن.
::: field المتطلبات
Windows 11 24H2 فأحدث لصيغ 7z/TAR
::: field الخطوات
**Title Bar Shake (Aero Shake):**

**File Compression المدمج (7z, TAR) [24H2+]:**

**Windows Backup:**

راجع **Start → Windows Backup** لمعرفة ما يدعمه إصدارك. مزامنة مجلدات محددة مع OneDrive لا تعادل نسخة صورة كاملة، وقد تعتمد على تسجيل الدخول والمساحة/الاشتراك؛ لا تفترض أن كل ملفات المستخدم مشمولة. File History ميزة منفصلة لنسخ الملفات إلى وجهة تختارها. اختبر استعادة ملف ولا تجعل نسخة السحابة/المزامنة النسخة الوحيدة.

**Sudo في Windows (إذا توفر في إصدارك):**

يمكن تفعيل الخيار من **Settings → System → For developers → Sudo**. هذا يسمح لبعض أوامر Terminal بالعمل بصلاحيات مرتفعة؛ لا تفعّله إلا عند الحاجة، واختر وضعاً مناسباً، وافحص الأمر قبل تشغيله. لا تضف `sudo` إلى أوامر من الإنترنت دون فهمها؛ الرفع لا يجعلها آمنة.

---
::: field الأمر أو المسار
```
Settings → System → Multitasking
→ Title bar window shake: Off (إذا كنت تُعطّله بالخطأ)
```

```
File Explorer → انقر بزر الأيمن على أي ملف/مجلد
→ Compress to → ZIP / 7z / TAR (جديد في 24H2)
```
::: field النتيجة المتوقعة
ضغط الملفات بصيغ ZIP/7z/TAR من قائمة سياق File Explorer
::: field التراجع
لا ينطبق — الضغط بينتج ملف جديد؛ امسحه لو مش محتاجه (تقدير)
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p17-4965
title: 17.1. إنشاء مهمة مجدولة محدودة الصلاحيات
origin: الجزء السابع عشر: Task Scheduler — أتمتة المهام › 17.1. إنشاء مهمة مجدولة محدودة الصلاحيات › الأسطر 4965–4984
::: field ببساطة
بيعمل مهمة تشتغل لوحدها في وقت معين بصلاحيات محدودة.
تحتاجه لما تحب حاجة تتعمل تلقائي كل يوم من غير ما تفتكرها.
::: field القسم
2. الإعدادات
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
🟡 متوسط — مهمة مجدولة بتنفّذ سكربت تلقائياً (تقدير)
::: field المتطلبات
PowerShell + مسار محمي للسكربت + اختبار السكربت يدوياً قبل الجدولة
::: field الخطوات
أنشئ المهمة بعد اختبار السكربت يدوياً، واستخدم مساراً محمياً لا يستطيع مستخدم آخر استبدال ملفه. لا تشغّل مهام مجهولة مخفية أو بصلاحية Highest لمجرد أن الجدولة تتطلبها.

راجع المهمة في Task Scheduler، واختبرها مرة واحدة ثم احذفها إذا لم تعد مطلوبة.

📚 **مرجع:** [Microsoft — ScheduledTasks module](https://learn.microsoft.com/en-us/powershell/module/scheduledtasks/)
::: field الأمر أو المسار
```powershell
# مثال غير مدمّر يكتب وقت التشغيل في مجلد المستخدم
$scriptPath = Join-Path $env:USERPROFILE 'task-check.ps1'
Set-Content -LiteralPath $scriptPath `
    -Value 'Get-Date | Out-File "$env:USERPROFILE\task-check.log" -Append' -Encoding UTF8

$action = New-ScheduledTaskAction -Execute 'PowerShell.exe' `
    -Argument "-NoProfile -File `"$scriptPath`""
$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Sunday -At '03:00AM'
Register-ScheduledTask -TaskName 'UserTaskCheck' -Action $action -Trigger $trigger `
    -Description 'مهمة اختبار غير مدمّرة لحساب المستخدم الحالي'
```
::: field النتيجة المتوقعة
مهمة مجدولة بتشغّل السكربت تحت حساب محدود الصلاحيات
::: field التراجع
Unregister-ScheduledTask -TaskName '<اسم المهمة>' أو احذفها من Task Scheduler
::: field المصدر
https://learn.microsoft.com/en-us/powershell/module/scheduledtasks/
::: end

