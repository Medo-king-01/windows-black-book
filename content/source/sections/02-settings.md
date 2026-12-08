<!-- typed-section: 02-settings -->
<!-- entry: intro|1|1 lines: 121-144 origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.1. إدارة الموارد وبدء التشغيل (Resource & Startup Management) › الأسطر 121–144 -->
##### أ. تعطيل برامج بدء التشغيل غير الضرورية

> 🟢 **مستوى الأمان:** آمن جداً.
> **الآلية:** يمنع تشغيل البرامج تلقائياً مع إقلاع Windows، مما يُحرر دورات المعالج (CPU Cycles) ومساحة RAM فور تشغيل الجهاز.

**المسار:**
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

> ⚠️ **القاعدة:** إذا لم تكن تعرف وظيفة البرنامج، ابحث عنه أولاً قبل التعطيل.
> 📚 **مرجع:** [Microsoft - Tips to improve PC performance](https://support.microsoft.com/en-us/windows/experience/performance-optimization/tips-to-improve-pc-performance-in-windows)
<!-- entry: intro|1|2 lines: 146-172 origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.1. إدارة الموارد وبدء التشغيل (Resource & Startup Management) › الأسطر 146–172 -->
##### ب. تقييد تطبيقات الخلفية (Background Apps)

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** تستمر تطبيقات UWP في إرسال الإشعارات وتحديث البيانات في الخلفية، مما يستنزف البطارية والموارد. تقييدها يوجه الموارد للتطبيقات النشطة.

**في Windows 10:**
```
Settings → Privacy → Background apps
→ "Let apps run in the background": Off
```

**في Windows 11:**
```
Settings → Apps → Installed apps
→ اضغط النقاط الثلاث بجوار التطبيق → Advanced options
→ Background apps permissions: Never
```

| التطبيق | الإجراء |
|---------|---------|
| Maps | Never |
| Weather | Never |
| Xbox | Never |
| Your Phone | Never |
| Tips / Get Help | Never |

> 📚 **للتفصيل المتقدم:** إدارة بدء التشغيل وتطبيقات الخلفية عبر أدوات النظام في [الفصل 5](#/c/p5). هذا القسم يقتصر على إعداد سريع من واجهة Windows.
<!-- entry: intro|2|1 lines: 176-189 origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.2. إعدادات الطاقة والأداء (Power & Performance Settings) › الأسطر 176–189 -->
##### أ. تفعيل خطة الأداء العالي (High Performance Power Plan)

> 🟡 **مستوى الأمان:** آمن (لكنه يزيد استهلاك البطارية في الأجهزة المحمولة).
> **الآلية:** يفضّل خطة الطاقة سلوكاً أعلى للأداء على حساب استهلاك الطاقة؛ لكنه لا يضمن تثبيت تردد المعالج أو منع خفضه بسبب الحرارة أو حدود الطاقة أو سياسة الجهاز.

**المسار:**
1. اضغط `Win + R` واكتب `powercfg.cpl` ثم Enter
2. انقر على **Show additional plans**
3. اختر **High performance**

> 💡 **للمحترفين:** إذا لم تجدها، يمكنك إنشاؤها عبر "Create a power plan" من القائمة الجانبية.
> 💡 **للأجهزة المحمولة:** استخدم **Balanced** عند العمل على البطارية للحفاظ على عمرها.
> 📚 **مرجع:** [Microsoft - Power plans](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options)
> 📚 **للتفصيل:** خطط الطاقة المتقدمة وخيارات الأداء والحرارة في [الفصل 5](#/c/p5) و[الفصل 28](#/c/p28). اختيار High Performance قد يزيد استهلاك الطاقة، ولا يضمن تردداً ثابتاً للمعالج في كل جهاز.
<!-- entry: intro|3|1 lines: 193-213 origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.3. الرسوميات والمؤثرات البصرية (Graphics & Visual Effects) › الأسطر 193–213 -->
##### أ. ضبط المؤثرات المرئية لأفضل أداء

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** يستهلك العرض المرئي (UI Rendering) جزءاً كبيراً من موارد GPU والمعالج. تعطيل الحركات التجميلية (الظلال، الانزلاق، الشفافية) فعال جداً على الأجهزة ذات المواصفات المتوسطة أو GPU مدمج.

**المسار:**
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

> 💡 **البديل السريع:** اختر **Adjust for best performance** ثم أعد تفعيل الخيارين المذكورين فقط.
<!-- entry: intro|3|2 lines: 215-237 origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.3. الرسوميات والمؤثرات البصرية (Graphics & Visual Effects) › الأسطر 215–237 -->
##### ب. تفعيل Hardware-Accelerated GPU Scheduling

> 🟡 **مستوى الأمان:** آمن (يتطلب إعادة تشغيل).
> **الآلية:** يتيح هذا الخيار للـGPU إدارة جزء أكبر من جدولة الذاكرة والعمل المرتبط بها. قد يفيد بعض العتاد والأحمال، لكن الأثر يعتمد على التعريف والتطبيق ولا يضمن خفض زمن الانتقال أو زيادة الأداء.

**المتطلبات:** تتغير متطلبات دعم HAGS بحسب إصدار Windows وGPU وتعريف الشركة المصنّعة. لا تعتمد قائمة أجيال/إصدارات ثابتة هنا؛ تحقق من وثائق الشركة وإصدار Windows لديك. إذا لم يظهر الخيار، فلا تفرضه يدوياً عبر Registry.

**المسار:**
```
Settings → System → Display → Graphics
→ Change default graphics settings
→ Hardware-Accelerated GPU Scheduling: On
```

> ⚠️ **تحذير:**
> - يتطلب إعادة تشغيل
> - إذا ظهرت مشاكل رسومية، أعد تعطيله
> - قد لا يظهر إذا كرت الشاشة لا يدعمه
> - في بعض الحالات (encoding متعدد) قد يسبب latency spikes

> إذا لم يظهر الخيار في Settings، فغالباً أن الجهاز أو التعريف أو إصدار Windows لا يقدمه. لا تنشئ قيمة Registry لإجبار الميزة؛ حدّث Windows والتعريف من مصدر الشركة ثم تحقق من الوثائق الرسمية.
> 📚 **مرجع:** [Microsoft - GPU Scheduling](https://devblogs.microsoft.com/directx/hardware-accelerated-gpu-scheduling/)
> 📚 **للمقارنة:** إعدادات تعريف NVIDIA/AMD وتسريع المتصفح بتفصيل أكبر في [الفصل 5](#/c/p5). Hardware-Accelerated GPU Scheduling خيار مختلف عن Hardware Acceleration داخل المتصفح.
<!-- entry: intro|4|1 lines: 241-261 origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.4. التخزين والصيانة (Storage & Maintenance) › الأسطر 241–261 -->
##### أ. تفعيل Storage Sense

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** أداة صيانة مؤتمتة تحذف أنواعاً تختارها من الملفات المؤقتة ومحتويات سلة المحذوفات أو Downloads وفق الجدول المحدد؛ هدفها توفير مساحة، لا تسريع القرص مباشرةً. راجع خيارات الحذف قبل تفعيلها.

**المسار:**
```
Settings → System → Storage → Storage Sense: On
```

**الإعدادات المُوصى بها:**

| الخيار | القيمة | السبب |
|--------|--------|-------|
| Run Storage Sense | وفق حاجتك وسعة القرص | لا توجد فترة مثلى للجميع |
| Delete files in Recycle Bin | راجع المدة قبل التفعيل | الملفات المحذوفة قد تظل مطلوبة |
| Delete files in Downloads | اتركه مغلقاً ما لم تكن تدير المجلد بانتظام | قد يحذف ملفات محفوظة عمداً |
| Delete temporary files | اختر الأنواع بعد مراجعتها | بعض التطبيقات قد تحتاج ملفاتها المؤقتة |

> ⚠️ **تحذير:** لا تُفعّل حذف Downloads إذا كنت تُنزّل ملفات كبيرة وتتركها مؤقتاً.
> 📚 **حدود هذا الإجراء:** Storage Sense يدير الملفات المؤقتة والمساحة الحرة؛ لا يضبط الأقسام أو صحة القرص أو إعدادات SSD منخفضة المستوى. راجع [الفصل 16](#/c/p16) لهذه العمليات، و[الفصل 22](#/c/p22) لقياس الأداء.
<!-- entry: intro|6|1 lines: 284-307 origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.6. تحسينات متقدمة (Advanced Tweaks) › الأسطر 284–307 -->
##### أ. تحجيم الذاكرة الظاهرية (Virtual Memory / Pagefile)

> 🟡 **مستوى الأمان:** متقدم.
> **الآلية:** يستخدم Windows ملف الترحيل لدعم الذاكرة الملتزم بها واحتياجات تفريغ الأعطال. يُدار حجمه تلقائياً وفق استخدام النظام ومساحة القرص وإعدادات crash dump؛ لذلك لا توجد قيمة ثابتة مناسبة لكل الأجهزة.

> 🔴 **تحذير:** لا توقف Pagefile ولا تقلّصه عشوائياً؛ فقد يحد ذلك من الذاكرة الملتزم بها أو يمنع إنشاء تفريغ الأعطال.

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

> 📚 **مرجع:** [Microsoft - تحديد حجم ملف الترحيل وفق احتياج كل نظام](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/how-to-determine-the-appropriate-page-file-size-for-64-bit-versions-of-windows)
<!-- entry: p2|1|0 lines: 455-467 origin: الجزء الثاني: أدوات Windows المدمجة › 2.1. God Mode (لوحة التحكم المطورة) › الأسطر 455–467 -->
#### 2.1. God Mode (لوحة التحكم المطورة)

> 🟢 **الوظيفة:** مجلد خاص يجمع 200+ إعداد متقدم في مكان واحد.

**طريقة الإنشاء:**
1. أنشئ مجلدًا جديدًا
2. اسمِه بالضبط:
```
GodMode.{ED7BA470-8E54-465E-825C-99712043E01C}
```
3. سيتغير شكله ليصبح أيقونة Control Panel

> 📚 **مرجع:** [Microsoft - CLSID Key](https://learn.microsoft.com/en-us/windows/win32/com/clsid-key-hklm)
<!-- entry: p7|1|0 lines: 1305-1309 origin: الجزء السابع: Group Policy Editor › 7.1. Group Policy Editor ونسخة Windows Home › الأسطر 1305–1309 -->
#### 7.1. Group Policy Editor ونسخة Windows Home

المحرر المحلي `gpedit.msc` غير مدرج رسمياً في Windows Home. لا تستخدم ملفات BAT/PowerShell غير رسمية لإضافة حزم Group Policy إلى Home؛ قد تكون الحزم غير مناسبة للبناء أو تغيّر مكونات النظام. استخدم Settings أو الخيارات المدعومة في طبعتك، أو اختر طبعة Windows تدعم السياسة المطلوبة وفق الترخيص.

في الأجهزة المُدارة، لا تغيّر سياسات Domain/Intune/Group Policy محلياً دون موافقة المسؤول.
<!-- entry: p8|2|0 lines: 1342-1346 origin: الجزء الثامن: إدارة الخدمات › 8.2. إعداد بيانات التشخيص والخصوصية › الأسطر 1342–1346 -->
#### 8.2. إعداد بيانات التشخيص والخصوصية

تعطيل خدمات التشخيص أو حجب نطاقات Microsoft بملف hosts ليس طريقة موثوقة لإيقاف كل جمع بيانات، وقد يعطل وظائف أو تحديثات. استخدم **Settings → Privacy & security → Diagnostics & feedback** والإعدادات/السياسات الرسمية المناسبة لإصدار Windows والمؤسسة. اختر أقل مستوى مسموح به، مع إبقاء متطلبات التحديث والدعم، ولا تضف نطاقات إلى hosts كقائمة حظر عامة.

> 📚 **مرجع:** [Microsoft — Configure Windows diagnostic data](https://learn.microsoft.com/en-us/windows/privacy/configure-windows-diagnostic-data-in-your-organization)
<!-- entry: p5|2|0 lines: 1765-1771 origin: الجزء الخامس: تحسين الأداء الشامل › 5.2. ضبط بيانات التشخيص والخصوصية › الأسطر 1765–1771 -->
#### 5.2. ضبط بيانات التشخيص والخصوصية

راجع **Settings → Privacy & security → Diagnostics & feedback**، وأوقف **Send optional diagnostic data** إذا لم تكن تحتاجه. قد تختلف الخيارات المتاحة حسب إصدار Windows والطبعة وسياسة المؤسسة؛ البيانات المطلوبة للتشغيل/التحديث ليست كلها قابلة للإيقاف.

لا تستخدم Registry لفرض مستوى لا تدعمه طبعتك، ولا توقف `DiagTrack` أو تغيّر نوع بدءها كطريقة عامة للخصوصية أو الأداء. استخدم سياسات Microsoft الموثقة في بيئة مُدارة، وتحقق من أثرها على تحديثات Windows والدعم والتشخيص.

> 📚 **مرجع:** [Microsoft — Configure Windows diagnostic data](https://learn.microsoft.com/en-us/windows/privacy/configure-windows-diagnostic-data-in-your-organization)
<!-- entry: p5|3|0 lines: 1773-1791 origin: الجزء الخامس: تحسين الأداء الشامل › 5.3. إدارة التطبيقات في الخلفية (المستوى المتقدم) › الأسطر 1773–1791 -->
#### 5.3. إدارة التطبيقات في الخلفية (المستوى المتقدم)

> 💡 الإعداد الأساسي مُغطى في الجزء التمهيدي (ت.1). هنا نتناول الفحص الشامل عبر PowerShell.

**عرض جميع التطبيقات وإذن الخلفية الخاص بها:**
```powershell
Get-AppxPackage | Select-Object Name, PackageFullName | Sort-Object Name
```

**حظر تطبيق محدد من الخلفية برمجياً:**
```powershell
# الحصول على اسم الحزمة الكامل
$pkg = Get-AppxPackage -Name "*Weather*"

# سيحتاج المستخدم لتعديل الإعداد يدوياً من Settings → Apps
# لأن PowerShell لا يدعم تعديل BackgroundAppPermissions مباشرة في Win11
Write-Host "اسم الحزمة: $($pkg.PackageFullName)"
Write-Host "عدّل إذن الخلفية من: Settings → Apps → Installed apps → $($pkg.Name) → Advanced options"
```
<!-- entry: p5|9|1 lines: 1867-1895 origin: الجزء الخامس: تحسين الأداء الشامل › 5.9. ضبط إعدادات بطاقة الرسوميات (NVIDIA/AMD) › الأسطر 1867–1895 -->
##### لـ NVIDIA

**المسار:**
```
انقر بزر الماوس الأيمن على سطح المكتب ← NVIDIA Control Panel
← Manage 3D Settings ← Global Settings
```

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

> 💡 **ملاحظة:** إذا لاحظت تمزق الشاشة (Screen Tearing) بعد تعطيل V-Sync، فعّل Fast Sync بدلاً منه (إن دُعم).

**إعدادات الشاشة لـ NVIDIA [2026]:**
```
NVIDIA Control Panel ← Display ← Change resolution
```
- تأكد من تعيين أعلى Refresh Rate مدعوم (144Hz / 165Hz / 240Hz)
- فعّل G-Sync إذا كانت شاشتك تدعمه: `Set up G-SYNC ← Enable G-SYNC`
- لـ HDR: شغّله من `Windows Settings → System → Display → HDR` (وليس من NVIDIA)
<!-- entry: p5|9|2 lines: 1897-1917 origin: الجزء الخامس: تحسين الأداء الشامل › 5.9. ضبط إعدادات بطاقة الرسوميات (NVIDIA/AMD) › الأسطر 1897–1917 -->
##### لـ AMD

**المسار:**
```
انقر بزر الماوس الأيمن على سطح المكتب ← AMD Radeon Software
← Gaming ← Global Graphics
```

| الإعداد | القيمة الموصى بها |
|---------|-----------------|
| Graphics Profile | eSports أو Performance |
| Radeon Anti-Lag | اختبره في الألعاب المدعومة عند الحاجة لتقليل تأخر الإدخال |
| Radeon Boost | اختياري؛ قد يغيّر الدقة/جودة الصورة أثناء الحركة |
| Radeon Chill | اختياري لتقليل الطاقة والحرارة؛ لا تعطّله لمجرد وجوده |
| Wait for Vertical Refresh | حسب اللعبة والشاشة؛ قارن التمزق والاستجابة |
| **Surface Format Optimization** | اترك الافتراضي، وغيّره فقط إذا كان التطبيق/التعريف يوصي به | قد يؤثر على التوازن بين الأداء وجودة الصورة |
| **Power Efficiency** | اترك الإعداد الافتراضي؛ جرّب التغيير عند وجود سبب محدد | قد يغيّر استهلاك الطاقة/الأداء بحسب البطاقة والحمل |

> 💡 **FreeSync/HDMI 2.1 [2026]:** إذا كانت شاشتك تدعم FreeSync Premium، فعّله من `Radeon Software ← Display ← AMD FreeSync: Enabled`

> 📚 **مرجع:** [NVIDIA Control Panel Guide](https://www.nvidia.com/en-us/support/) | [AMD Radeon Software](https://www.amd.com/en/technologies/software)
<!-- entry: p5|10|0 lines: 1919-1940 origin: الجزء الخامس: تحسين الأداء الشامل › 5.10. تعطيل Hardware Acceleration في المتصفحات › الأسطر 1919–1940 -->
#### 5.10. تعطيل Hardware Acceleration في المتصفحات

> 🟡 **مستوى الأمان:** متوسط.
> **الآلية:** المتصفحات تستخدم GPU لتسريع عرض الصفحات والفيديو (Hardware Acceleration). في بعض الحالات (تعريفات قديمة، تعارضات رسومية) قد يسبب هذا تعليقاً أو استهلاكاً عالياً للموارد.

**Google Chrome / Microsoft Edge:**
```
Settings → System → Use hardware acceleration when available
→ Off (إذا واجهت مشاكل)
```

**Mozilla Firefox:**
```
Settings → General → Performance
→ ألغِ تحديد "Use recommended performance settings"
→ ألغِ تحديد "Use hardware acceleration when available"
```

> ⚠️ **تحذير:** في معظم الحالات، أبقِ Hardware Acceleration مفعّلاً لأنه يُحسّن الأداء. عطّله فقط إذا:
> - واجهت تعليقات متكررة في المتصفح
> - لاحظت استهلاكاً عالياً غير مبرر لـ GPU
> - يوجد تعارض مع تعريف كرت الشاشة
<!-- entry: p16|3|0 lines: 2382-2396 origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › 16.3. Storage Spaces (تجميع أقراص وإتاحة) › الأسطر 2382–2396 -->
#### 16.3. Storage Spaces (تجميع أقراص وإتاحة)

Storage Spaces يجمع أقراصاً فعلية في مساحة منطقية بخيارات مرآة/Parity. لا يُعد بديلاً عن نسخة احتياطية منفصلة؛ فقد يتأثر المسبح بعطل متزامن أو تلف أو حذف/تشفير الملفات. تحمّل الأعطال والسعة الفعلية يعتمدان على عدد الأقراص ونوع التخطيط وإصدار Windows.

**المسار:** Control Panel → Storage Spaces → Create a new pool and storage space

| النوع | الوصف | الحماية |
|-------|-------|---------|
| Simple | دمج الأقراص كقرص واحد (JBOD) | ❌ لا يوجد |
| Mirror (Two-way) | نسخة مطابقة على قرصين | ✅ قرص واحد |
| Mirror (Three-way) | نسخة مطابقة على 3 أقراص | ✅ قرصان |
| Parity | مزيج من الأداء والحماية | ✅ قرص واحد |

> ⚠️ **لا تسمِّ المرآة نسخة احتياطية:** Two-way Mirror قد يحافظ على الإتاحة عند تعطل قرص واحد وفق التخطيط، لكنه لا يحمي من حذف الملفات أو برمجية الفدية أو الحريق/سرقة الجهاز؛ احتفظ بنسخة مستقلة.
> 📚 **مرجع:** [Microsoft - Storage Spaces](https://learn.microsoft.com/en-us/windows-server/storage/storage-spaces/overview)
<!-- entry: p16|6|0 lines: 2439-2451 origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › 16.6. WriteCache Policy للـ SSD › الأسطر 2439–2451 -->
#### 16.6. WriteCache Policy للـ SSD

> 🟡 **مستوى الأمان:** متوسط.
> **الآلية:** Windows يملك وضع كتابة محافظ للحماية من فقدان البيانات عند انقطاع الكهرباء، لكنه يُبطئ الكتابة على SSD.

**المسار:**

```
Device Manager ← Disk Drives ← انقر يمين على SSD ← Properties
← Policies ← Better Performance ← ✔ Enable write caching
```

> ⚠️ **تحذير:** إذا انقطعت الكهرباء فجأة قد تفقد بيانات غير محفوظة. على اللابتوب مع البطارية هذا أأمن منه على الكمبيوتر المكتبي.
<!-- entry: p16|7|0 lines: 2453-2472 origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › 16.7. ReadyBoost - السر المنسي لأجهزة HDD › الأسطر 2453–2472 -->
#### 16.7. ReadyBoost - السر المنسي لأجهزة HDD

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** Windows يمكنه استخدام فلاشة USB كذاكرة تخزين مؤقت لتسريع HDD.

**متى يفيد:**

- ✅ إذا كان لديك HDD (وليس SSD)
- ✅ إذا كان RAM أقل من 8GB
- ❌ لا فائدة منه مع SSD

**الخطوات:**

```
أدخل USB عالي السرعة (USB 3.0 أفضل)
File Explorer ← انقر يمين على USB ← Properties ← ReadyBoost
اختر: Use this device ← خصص 4-8GB
```

> 💡 **نصيحة:** استخدم USB 3.0 أو أحدث للحصول على أفضل أداء.
<!-- entry: p28|3|0 lines: 2792-2807 origin: الجزء الثامن والعشرون: إدارة الحرارة والطاقة (Thermal & Power Management) › 28.3. إعدادات الطاقة: ابدأ بالافتراضي والقياس › الأسطر 2792–2807 -->
#### 28.3. إعدادات الطاقة: ابدأ بالافتراضي والقياس

تؤثر خطة الطاقة في الاستجابة واستهلاك الكهرباء والحرارة. خيار الأداء الأقصى قد يزيد استهلاك الطاقة والضوضاء ولا يضمن تحسناً ملموساً؛ لا تضبط الحد الأدنى للمعالج على 100% ولا توقف ميزات توفير الطاقة كإعداد عام.

- استخدم **Settings → System → Power & battery → Power mode** في Windows 11 (قد تختلف الخيارات بحسب الجهاز)، أو خيارات الطاقة التي توفرها الشركة المصنّعة.
- اختر **Balanced/Recommended** للاستخدام المعتاد، واختبر وضعاً آخر فقط عند حاجة قابلة للقياس. على اللابتوب، قارن على الكهرباء والبطارية كلٌّ على حدة.
- اترك USB Selective Suspend وPCIe Link State Power Management والإعدادات المتقدمة على قيمها الافتراضية ما لم توثق الشركة المصنّعة حاجة محددة.
- قبل أي تغيير، احفظ الحالة الحالية وسجّل القياس؛ أعد الإعداد الافتراضي إذا لم يظهر أثر واضح أو ارتفعت الحرارة/استهلاك البطارية.
- تجنب نسخ أوامر `powercfg -set*valueindex` عشوائية؛ أسماء الإعدادات وتوفرها تختلف، والقيم الخاطئة قد تؤثر في السكون والأجهزة المتصلة.

للاستعلام دون تعديل:

```cmd
powercfg /getactivescheme
powercfg /query
```
<!-- entry: p31|1|0 lines: 2880-2884 origin: الجزء الحادي والثلاثون: إعداد الصوت وتشخيصه › 31.1. اختيار جهاز الإخراج والإدخال › الأسطر 2880–2884 -->
#### 31.1. اختيار جهاز الإخراج والإدخال

افتح **Settings → System → Sound**، واختر جهاز الإخراج والإدخال الصحيحين. تحقق من مستوى الصوت، الكتم، التوصيل، ومؤشر اختبار الجهاز قبل تعديل التعريفات. عند استخدام شاشة HDMI/USB أو سماعة Bluetooth، قد يختار Windows ذلك الجهاز تلقائياً.

في **More sound settings / Sound Control Panel**، اجعل الجهاز المقصود افتراضياً عند الحاجة. لا ترفع مستوى الميكروفون إلى 100% تلقائياً؛ ابدأ بمستوى يمنع التشويه والضوضاء واختبر التسجيل.
<!-- entry: p31|2|0 lines: 2886-2893 origin: الجزء الحادي والثلاثون: إعداد الصوت وتشخيصه › 31.2. Enhancements والصوت المكاني › الأسطر 2886–2893 -->
#### 31.2. Enhancements والصوت المكاني

قد توفر بعض الأجهزة والمؤثرات خيارات مثل Equalizer أو Loudness Equalization أو Virtualization؛ وقد لا تظهر مع كل تعريف. هذه المعالجة تغيّر الصوت وقد تزيد التشويه أو التأخير، ولا تعني تحسناً موضوعياً لكل المحتوى.

- عطّل المؤثرات مؤقتاً عند التشخيص، ثم اختبرها واحدة تلو الأخرى بمقطع تعرفه.
- يمكن تفعيل **Mono audio** من **Settings → Accessibility → Audio** عند الحاجة لدمج القناتين.
- تتوفر خيارات Spatial audio بحسب إصدار Windows والجهاز والتطبيق والترخيص. تحقق من الخيارات الظاهرة ووثائق مزودها؛ لا تفترض أن صيغة مدفوعة/مجانية أو توافقاً معيناً ثابت عبر الزمن.
- عند استخدام سماعات ألعاب، تحقق هل التطبيق نفسه يطبق محاكاة مكانية لتجنب معالجة مزدوجة.
<!-- entry: p31|3|0 lines: 2895-2899 origin: الجزء الحادي والثلاثون: إعداد الصوت وتشخيصه › 31.3. Sample rate وExclusive mode › الأسطر 2895–2899 -->
#### 31.3. Sample rate وExclusive mode

افتح خصائص جهاز التشغيل من **Sound Control Panel → Playback → Properties → Advanced** إذا كانت هذه الصفحة متاحة. اختر تنسيقاً يدعمه الجهاز والتطبيق؛ 24-bit أو 96 kHz لا يضمنان جودة مسموعة أعلى، وقد يسبب اختلاف التنسيقات إعادة أخذ عينات أو مشكلات توافق.

خيار **Allow applications to take exclusive control** مخصص لتطبيقات تحتاج وصولاً حصرياً. عطّله مؤقتاً فقط إذا كان التطبيق يحتجز الجهاز أو يسبب تعارضاً، ثم اختبره وأعد الخيار السابق إن لم يساعد.
<!-- entry: p9|2|0 lines: 2973-2983 origin: الجزء التاسع: تحسين الشبكات › 9.2. إعدادات كرت الشبكة المتقدمة › الأسطر 2973–2983 -->
#### 9.2. إعدادات كرت الشبكة المتقدمة

**المسار:** Device Manager → Network Adapters → [كرتك] → Properties → Advanced

| الإعداد | القيمة | السبب |
|---------|--------|-------|
| Roaming Aggressiveness | ابدأ بالافتراضي؛ عدّله إذا كان الانتقال بين نقاط الوصول مشكلة | Lowest قد يضعف الانتقال؛ Highest قد يزيد المسح واستهلاك الطاقة |
| Transmit Power | ابدأ بالافتراضي؛ ارفعها فقط إذا كانت الإشارة ضعيفة | الأعلى لا يضمن أفضل اتصال وقد يزيد التداخل/استهلاك الطاقة |
| Throughput Booster | اترك الافتراضي ما لم توصي الشركة بخلاف ذلك | تختلف التسمية والأثر حسب التعريف؛ لا توجد قيمة مخصصة لكل الألعاب |
| Jumbo Packet | لا تفعّله إلا إذا دعمته كل الأجهزة والمسار | قيمة MTU غير المتوافقة قد تمنع الاتصال أو تجزئ الحزم |
| Wireless Mode | Auto أو القيمة المدعومة من نقطة الوصول | حصرها في معيار واحد قد يمنع الاتصال بشبكات أقدم |
<!-- entry: p9|4|0 lines: 2992-3013 origin: الجزء التاسع: تحسين الشبكات › 9.4. تحسين إعدادات DNS › الأسطر 2992–3013 -->
#### 9.4. تحسين إعدادات DNS

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** DNS يترجم اسم النطاق إلى عنوان IP. تغيير المحلّل قد يؤثر في زمن حل الاسم والخصوصية والتصفية، لكنه لا يقلل عادةً زمن Ping بعد بدء الاتصال ولا يضمن تسريع التصفح؛ أداء المحلّلات يختلف حسب موقعك وشبكتك.

**المسار:**
```
Settings → Network & Internet → Advanced network settings
→ More network adapter options
→ انقر نقراً مزدوجاً على اتصالك (Wi-Fi أو Ethernet)
→ Properties → Internet Protocol Version 4 (TCP/IPv4) → Properties
→ Use the following DNS server addresses
```

| مزود DNS | Primary | Secondary | المميزات |
|---------|---------|-----------|---------|
| **Google Public DNS** | 8.8.8.8 | 8.8.4.4 | محلّل عام؛ اختبر زمن الاستجابة وسياسة الخصوصية المناسبة لك |
| **Cloudflare DNS** | 1.1.1.1 | 1.0.0.1 | محلّل عام مع سياسة خصوصية منشورة؛ السرعة تختلف بحسب المسار والموقع |
| **OpenDNS** | 208.67.222.222 | 208.67.220.220 | ميزات التصفية تعتمد على الخدمة/الإعداد؛ لا تفترض أن العناوين العامة وحدها تحجب المواقع الضارة |

> 💡 **نصيحة:** لا يوجد مزوّد أسرع للجميع. قارن زمن حل الأسماء والموثوقية من شبكتك، واختر سياسة الخصوصية/التصفية التي تناسبك. إذا لم يتحسن شيء أو تعطلت خدمات داخلية، أعد إعداد DNS إلى تلقائي (DHCP).
> 📚 **مرجع:** [Cloudflare - 1.1.1.1](https://1.1.1.1/dns/) | [Google Public DNS](https://developers.google.com/speed/public-dns)
<!-- entry: p9|5|0 lines: 3015-3032 origin: الجزء التاسع: تحسين الشبكات › 9.5. تعطيل بروتوكولات › الأسطر 3015–3032 -->
#### 9.5. تعطيل بروتوكولات

> 🟢 **مستوى الأمان:** آمن (إذا لم تشارك ملفات على شبكة محلية).
> **الآلية:** تُبقي Windows يستمع على منافذ الشبكة لطلبات المشاركة، مما يستهلك موارد طفيفة ويفتح سطحاً هجومياً.

**المسار:**
```
Network adapter → Properties
→ ألغِ تحديد:
  ❌ File and Printer Sharing for Microsoft Networks
  ❌ Client for Microsoft Networks (إذا لا تحتاجه)
  ❌ Link-Layer Topology Discovery Responder
```

> ⚠️ **تحذير:** لا تعطّل هذه إذا:
> - تشارك ملفات أو طابعات على شبكة منزلية/عمل
> - تستخدم Remote Desktop داخلياً
> - تحتاج إلى الوصول لمشاركات شبكية (Network Shares)
<!-- entry: p10|2|0 lines: 3480-3487 origin: الجزء العاشر: الأمن المتقدم › 10.2. BitLocker بدون TPM › الأسطر 3480–3487 -->
#### 10.2. BitLocker بدون TPM

**المسار:** GPEdit → Administrative Templates → Windows Components → BitLocker Drive Encryption → Operating System Drives

**الإعداد:** Require additional authentication at startup → Enabled → Allow BitLocker without a compatible TPM

> 💡 **البديل:** استخدم كلمة مرور أو فلاش USB عند الإقلاع.
> 📚 **مرجع:** [Microsoft - BitLocker](https://learn.microsoft.com/en-us/windows/security/information-protection/bitlocker/bitlocker-overview)
<!-- entry: p13|3|0 lines: 4430-4444 origin: الجزء الثالث عشر: WSL2 — Linux داخل Windows › 13.3. ضبط أداء WSL2 › الأسطر 4430–4444 -->
#### 13.3. ضبط أداء WSL2

**تحديد سقف موارد WSL2 اختيارياً** — أنشئ ملف `.wslconfig` في مجلد المستخدم `%UserProfile%` فقط إذا كان حمل WSL يسبب ضغطاً ملحوظاً على Windows:
```ini
[wsl2]
# أمثلة على حدود عليا؛ اخترها وفق RAM وحمل العمل
memory=8GB
processors=4
swap=2GB
```

هذه حدود للـVM وليست حجزاً مسبقاً للموارد؛ القيم الافتراضية تختلف مع نسخة WSL. لا توقف swap دون سبب مقاس، فقد يؤدي ذلك إلى نفاد الذاكرة وتعطل عمليات Linux. دعم GPU يكون مفعّلاً افتراضياً عند التوافق؛ اتركه كما هو ما لم تتبع إعداداً موثقاً لحالة محددة.

> ⚠️ بعد التعديل أوقف VM بـ`wsl --shutdown` ثم ابدأ توزيعتك مجدداً. تحقق من الإعدادات المدعومة في إصدار WSL المثبت.
> 📚 **مرجع:** [Microsoft — WSL configuration](https://learn.microsoft.com/en-us/windows/wsl/wsl-config)
<!-- entry: p14|2|0 lines: 4568-4592 origin: الجزء الرابع عشر: Hyper-V وبيئات الاختبار › 14.2. إنشاء جهاز افتراضي (VM) › الأسطر 4568–4592 -->
#### 14.2. إنشاء جهاز افتراضي (VM)

> ⚠️ يتطلب المثال ISO نظام تشغيل مرخصاً ومتوافقاً، ومساحة كافية. حدّد مساراً محلياً مناسباً؛ لا تضع ملفات VM داخل مجلد مزامن سحابياً. تأكد من وجود Hyper-V switch مناسب قبل الإنشاء.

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

بعد تثبيت نظام الضيف، أخرج ISO أو غيّر ترتيب الإقلاع. قد يختلف اسم الـswitch؛ اعرض الموجود باستخدام `Get-VMSwitch` واستخدم ما يناسب شبكة الاختبار.

| الإعداد | اعتبارات |
|---------|----------|
| Generation | اختر Generation 2 لمعظم أنظمة UEFI الحديثة؛ راجع توافق نظام الضيف. |
| RAM / CPU | خصص ما يحتاجه الضيف دون حرمان Windows المضيف؛ ابدأ بحدود متواضعة ثم راقب. |
| VHDX | القرص الديناميكي يوفر مساحة أولية لكنه قد ينمو حتى الحد المحدد؛ راقب السعة الحرة. |
<!-- entry: p14|4|0 lines: 4608-4618 origin: الجزء الرابع عشر: Hyper-V وبيئات الاختبار › 14.4. موارد الجلسة المحسّنة › الأسطر 4608–4618 -->
#### 14.4. موارد الجلسة المحسّنة

الجلسة المحسّنة ليست مشاركة مجلد تلقائية، ولا تدعمها كل أنظمة الضيف. للضيف Windows المدعوم، فعّل Enhanced Session Mode على المضيف، ثم عند الاتصال اختر موارد محلية محددة من نافذة VMConnect. لا تشارك أقراصاً أو حافظة أو أجهزة إلا عند الحاجة، خصوصاً في VM غير موثوق.

قد يضبط النقل لهذا الضيف Windows باستخدام PowerShell كمسؤول:

```powershell
Set-VM -VMName 'TestVM' -EnhancedSessionTransportType HvSocket
```

تحقق من توافق نظام الضيف وإعداداته قبل الاعتماد على النسخ/اللصق أو إعادة توجيه الموارد. للملفات، استخدم ISO للقراءة فقط أو طريقة مشاركة ضيقة ومؤقتة بدلاً من مشاركة مجلد حساس.
<!-- entry: p15|1|0 lines: 4641-4650 origin: الجزء الخامس عشر: Windows Sandbox › 15.1. التفعيل › الأسطر 4641–4650 -->
#### 15.1. التفعيل

```powershell
Enable-WindowsOptionalFeature -Online -FeatureName "Containers-DisposableClientVM"
```

أو: `Turn Windows features on or off → Windows Sandbox ✅`

> 🔴 **المتطلبات:** Windows 10/11 Pro أو Enterprise | تفعيل Virtualization في BIOS
> 📚 **مرجع:** [Microsoft - Windows Sandbox](https://learn.microsoft.com/en-us/windows/security/threat-protection/windows-sandbox/windows-sandbox-overview)
<!-- entry: p15|2|0 lines: 4652-4666 origin: الجزء الخامس عشر: Windows Sandbox › 15.2. إعداد Sandbox بأقل صلاحيات ومشاركة › الأسطر 4652–4666 -->
#### 15.2. إعداد Sandbox بأقل صلاحيات ومشاركة

ملفات `.wsb` قد تفعّل الشبكة وGPU وتشارك مجلدات المضيف أو تشغّل أوامر عند البدء. لفتح ملف غير موثوق، لا تشارك مجلدات حساسة ولا تشغّل `LogonCommand`، وعطّل الشبكة وvGPU ما لم تكن تحتاجهما.

مثال إعداد بسيط:

```xml
<Configuration>
  <Networking>Disable</Networking>
  <vGPU>Disable</vGPU>
  <MemoryInMB>4096</MemoryInMB>
</Configuration>
```

انقل عينة الاختبار عبر وسيط مناسب وفق سياسة جهازك، ولا تفتحها على المضيف. إذا اضطررت لمشاركة ملف، استخدم مجلداً منفصلاً يحوي نسخة غير حساسة واجعله للقراءة فقط، ثم أزله بعد الجلسة. لا تعتمد على Sandbox وحده لتحليل عينات شديدة الخطورة.
<!-- entry: p26|2|0 lines: 4707-4714 origin: الجزء السادس والعشرون: ميزات Windows 11 المتقدمة والأمان › 26.2. Smart App Control — موازنة الحماية والتوافق › الأسطر 4707–4714 -->
#### 26.2. Smart App Control — موازنة الحماية والتوافق

> 🟡 **مستوى الأمان:** ميزة حماية ضد التطبيقات غير الموثوقة أو الضارة؛ إيقافها يقلل طبقة حماية، ولا يُعد تحسين أداء عاماً.
> **الآلية:** تستخدم سمعة التطبيق والتوقيع وخدمة الحماية لتقرير السماح أو الحظر؛ قد تمنع تطبيقاً غير موقّع حتى لو كان مقصوداً.

إذا حُظر تطبيق شرعي، تحقق من مصدره وتوقيعه واطلب نسخة موقعة/محدثة من المطور قبل التفكير في الإيقاف. إن أوقفتها من **Windows Security → App & browser control → Smart App Control settings**، تأكد من إصدار Windows وإمكانية إعادة تفعيلها في جهازك؛ السلوك والخيارات قد تختلف بالإصدار والسياسة.

> 📚 **مرجع:** [Microsoft Support — Smart App Control FAQ](https://support.microsoft.com/en-us/windows/security/threat-malware-protection/smart-app-control-frequently-asked-questions)
<!-- entry: p26|3|0 lines: 4716-4723 origin: الجزء السادس والعشرون: ميزات Windows 11 المتقدمة والأمان › 26.3. Recall — إعداد اختياري للقطات الشاشة › الأسطر 4716–4723 -->
#### 26.3. Recall — إعداد اختياري للقطات الشاشة

> 🟡 **مستوى الأمان:** يعتمد على قرار المستخدم وإعدادات الخصوصية؛ لا يعمل حفظ اللقطات تلقائياً دون اختيار/تفعيل على الأجهزة المؤهلة.
> **الآلية:** على أجهزة Copilot+ المؤهلة، يمكن لـRecall حفظ لقطات دورية محلياً لمساعدتك على البحث عن محتوى سابق. اللقطات مشفرة ومحمية بحساب Windows Hello، ويمكن ضبط التطبيقات والمواقع واستبعادها وإيقاف الحفظ أو حذفه.

لإدارة الخيار: **Settings → Privacy & Security → Recall & snapshots**. راجع سياسات الخصوصية ومتطلبات الجهاز قبل التفعيل؛ أوقف **Save snapshots** أو احذف البيانات من الصفحة نفسها إذا لم ترغب في الاحتفاظ بها. لا حاجة لتعطيله فوراً على جهاز لم يُفعّل حفظ اللقطات.

> 📚 **مرجع:** [Microsoft Support — Recall privacy and controls](https://support.microsoft.com/en-us/windows/ai/ai-features/retrace-your-steps-with-recall)
<!-- entry: p26|5|0 lines: 4733-4770 origin: الجزء السادس والعشرون: ميزات Windows 11 المتقدمة والأمان › 26.5. إعدادات TPM 2.0 المتقدمة › الأسطر 4733–4770 -->
#### 26.5. إعدادات TPM 2.0 المتقدمة

> 🟡 **مستوى الأمان:** متوسط — لا تُغيّر إلا إذا فهمت التأثير.
> **الآلية:** TPM 2.0 يخزن مفاتيح وبيانات أمان ويشارك في الإقلاع الموثوق وميزات مثل BitLocker وWindows Hello. لا يُعد تعطيله تحسين أداء عاماً؛ عالج مشكلة TPM المحددة قبل التفكير في مسح الشريحة.

**التحقق من حالة TPM:**

```cmd
:: فحص TPM عبر CMD
tpm.msc
```

```powershell
# أو عبر PowerShell
Get-Tpm | Select-Object TpmPresent, TpmReady, TpmEnabled, TpmActivated, TpmOwned, RestartPending
```

**مسح TPM — إجراء استرداد أخير، لا تستخدمه لتحسين الأداء:**

> 🔴 مسح TPM يحذف المفاتيح المخزنة فيه وقد يطلب مفاتيح استرداد BitLocker أو يعطل مؤقتاً Windows Hello وشهادات/اعتمادات تعتمد على الشريحة. لا تتابع إلا بعد حفظ مفتاح الاسترداد خارج الجهاز، والتحقق من أنك تملكه فعلاً، ومراجعة مسؤول المؤسسة عند انطباق ذلك. لا تشارك مخرجات الأمر التالي لأنها قد تتضمن معلومات استرداد حساسة.

```powershell
# قراءة معلومات الحماية فقط؛ احفظ مفتاح الاسترداد في مكان آمن خارج الجهاز
manage-bde -protectors -get C:

# أمر مسح عالي الأثر — لا تشغّله إلا كجزء من إجراء استرداد موثق
Initialize-Tpm -AllowClear -AllowPhysicalPresence
```

**تشخيص مشاكل TPM في Windows 11:**

| المشكلة | الفحص الأولي | الإجراء الآمن |
|---------|--------------|---------------|
| TPM لا يظهر | `tpm.msc` و`Get-Tpm` | تحقق من دعم الجهاز وإعداد UEFI مع دليل الشركة؛ لا تغيّر إعدادات BIOS عشوائياً. |
| خطأ "TPM is not ready" | `Get-Tpm` وسجل الحدث المحدد | ثبّت تحديثات Windows والتعريف/الـfirmware المعتمد؛ لا تمسح TPM قبل حفظ مفاتيح الاسترداد. |
| اشتباه بتأثير على الأداء | سجل الأداء/الحرارة والحمل | لا تُعطّل TPM أو سياسات الشهادات كحل عام؛ افصل التشخيص الأمني عن قياس الأداء. |

> 📚 **مرجع:** [Microsoft - TPM Fundamentals](https://learn.microsoft.com/en-us/windows/security/hardware-security/tpm/tpm-fundamentals)
<!-- entry: p26|7|0 lines: 4796-4828 origin: الجزء السادس والعشرون: ميزات Windows 11 المتقدمة والأمان › 26.7. Auto HDR — الضبط الدقيق › الأسطر 4796–4828 -->
#### 26.7. Auto HDR — الضبط الدقيق

> 🟡 **مستوى الأمان:** آمن.
> **الآلية:** يحاول Auto HDR توسيع نطاق السطوع/الألوان لبعض ألعاب SDR المتوافقة عند عرضها على شاشة HDR. الدعم والنتيجة يعتمدان على إصدار Windows واللعبة والشاشة والتعريف؛ لا يعني ذلك تحويل كل تطبيق أو صورة إلى HDR بجودة أصلية.

**المتطلبات:** شاشة HDR متوافقة، إصدار Windows وتعريف رسومي يدعمان الميزة، ولعبة ضمن قائمة/سلوك الدعم. لا توجد فئة سطوع واحدة مثل DisplayHDR 600 مطلوبة لكل الحالات؛ راجع دعم جهازك واللعبة.

**التفعيل والضبط:**

```
Settings → System → Display → HDR
→ Use HDR: On
→ Auto HDR: On
→ HDR video streaming: On (إذا دعمت الشاشة)
```

**Calibration متقدم (Windows 11 24H2):**

```
Settings → System → Display → HDR → Calibrate your display for HDR
→ أو ابحث عن "Windows HD Color Settings"
```

استخدم **Settings → System → Display → HDR** للتحقق من ظهور الخيارات وضبطها. اعتمد واجهة Windows ومعايرة الشاشة؛ لا تضف قيمة Registry عامة لتفعيل HDR، لأن توفر الميزة وطريقة تخزين إعداداتها يختلفان حسب الجهاز والبناء.

| الإعداد | طريقة الضبط |
|---------|-------------|
| Auto HDR intensity | اضبطه بصرياً لكل لعبة مدعومة؛ لا توجد نسبة مثلى عامة. |
| SDR content brightness | عايره في ظروف الإضاءة التي تستخدمها؛ لا تعتمد رقماً ثابتاً بوحدة nits لكل شاشة. |
| HDR brightness | استخدم أداة معايرة Windows ومواصفات الشاشة، ثم اختبر محتوى فعلياً. |

> ⚠️ **ملاحظة:** بعض الألعاب تبدو "مشبّعة" أو "مغسولة" مع Auto HDR — عطّله لهذه الألعاب تحديداً من Xbox Game Bar.
> 📚 **مرجع:** [Microsoft - Auto HDR](https://support.microsoft.com/en-us/windows/hardware/display-graphics/use-auto-hdr-for-better-gaming-in-windows)
<!-- entry: p29|2|0 lines: 4862-4882 origin: الجزء التاسع والعشرون: ميزات Windows 11 بحسب الإصدار › 29.2. تخصيص Quick Settings وشريط المهام › الأسطر 4862–4882 -->
#### 29.2. تخصيص Quick Settings وشريط المهام

> 🟢 **مستوى الأمان:** آمن.

**Quick Settings (تتوفر التفاصيل بحسب البناء):**
```
Win + A → انقر على أيقونة القلم (تعديل)
→ اسحب الأزرار لإعادة ترتيبها
→ أضف: Bluetooth, Night Light, Mobile Hotspot
→ احذف: ما لا تستخدمه
```

**إدارة أسطح المكتب الافتراضية:**
```
Win + Tab → New Desktop
→ انقر بزر الأيمن على Desktop → Rename
→ اسحب نوافذ بين Desktops
→ Win + Ctrl + ← / → للتنقل
```

**تخصيص شريط المهام:** استخدم **Settings → Personalization → Taskbar** للتحكم بالأيقونات والعناصر المتاحة، و**Taskbar behaviors → Taskbar alignment** لمحاذاة العناصر إذا دعمها البناء. لا تستخدم مفاتيح Registry من قوائم قديمة؛ بعضها لا يؤدي الوصف المنسوب إليه أو يتغير بين الإصدارات.
<!-- entry: p29|3|0 lines: 4884-4888 origin: الجزء التاسع والعشرون: ميزات Windows 11 بحسب الإصدار › 29.3. إدارة Widgets › الأسطر 4884–4888 -->
#### 29.3. إدارة Widgets

> 🟢 **مستوى الأمان:** إعداد واجهة قابل للعكس؛ لا تفترض أنه يحقق تحسناً ملموساً في الأداء.

لإخفاء زر Widgets استخدم **Settings → Personalization → Taskbar → Widgets: Off** إذا ظهر الخيار. هذا يغيّر ظهور العنصر ولا يثبت أن جميع مكوناته أزيلت أو أن مقداراً محدداً من RAM/CPU سيُحرر. تجنب إزالة حزمة Web Experience Host أو تغيير سياسة Registry كحل عام؛ قد تتأثر وظائف تعتمد عليها وقد تختلف الإعدادات بحسب الإصدار والمؤسسة.
<!-- entry: p29|4|0 lines: 4890-4914 origin: الجزء التاسع والعشرون: ميزات Windows 11 بحسب الإصدار › 29.4. ميزات متفرقة جديدة في Windows 11 2026 › الأسطر 4890–4914 -->
#### 29.4. ميزات متفرقة جديدة في Windows 11 2026

> 🟢 **مستوى الأمان:** آمن.

**Title Bar Shake (Aero Shake):**
```
Settings → System → Multitasking
→ Title bar window shake: Off (إذا كنت تُعطّله بالخطأ)
```

**File Compression المدمج (7z, TAR) [24H2+]:**
```
File Explorer → انقر بزر الأيمن على أي ملف/مجلد
→ Compress to → ZIP / 7z / TAR (جديد في 24H2)
```

**Windows Backup:**

راجع **Start → Windows Backup** لمعرفة ما يدعمه إصدارك. مزامنة مجلدات محددة مع OneDrive لا تعادل نسخة صورة كاملة، وقد تعتمد على تسجيل الدخول والمساحة/الاشتراك؛ لا تفترض أن كل ملفات المستخدم مشمولة. File History ميزة منفصلة لنسخ الملفات إلى وجهة تختارها. اختبر استعادة ملف ولا تجعل نسخة السحابة/المزامنة النسخة الوحيدة.

**Sudo في Windows (إذا توفر في إصدارك):**

يمكن تفعيل الخيار من **Settings → System → For developers → Sudo**. هذا يسمح لبعض أوامر Terminal بالعمل بصلاحيات مرتفعة؛ لا تفعّله إلا عند الحاجة، واختر وضعاً مناسباً، وافحص الأمر قبل تشغيله. لا تضف `sudo` إلى أوامر من الإنترنت دون فهمها؛ الرفع لا يجعلها آمنة.

---
<!-- entry: p17|1|0 lines: 4965-4984 origin: الجزء السابع عشر: Task Scheduler — أتمتة المهام › 17.1. إنشاء مهمة مجدولة محدودة الصلاحيات › الأسطر 4965–4984 -->
#### 17.1. إنشاء مهمة مجدولة محدودة الصلاحيات

أنشئ المهمة بعد اختبار السكربت يدوياً، واستخدم مساراً محمياً لا يستطيع مستخدم آخر استبدال ملفه. لا تشغّل مهام مجهولة مخفية أو بصلاحية Highest لمجرد أن الجدولة تتطلبها.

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

راجع المهمة في Task Scheduler، واختبرها مرة واحدة ثم احذفها إذا لم تعد مطلوبة.

> 📚 **مرجع:** [Microsoft — ScheduledTasks module](https://learn.microsoft.com/en-us/powershell/module/scheduledtasks/)
