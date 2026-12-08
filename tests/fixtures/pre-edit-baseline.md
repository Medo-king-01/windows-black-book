# الكتاب الأسود لنظام Windows

> دليل شامل للتحسين المتقدم وإدارة النظام

**الإصدار:** 5.1 (إعادة تنظيم موضوعي + دمج موسوعة أوامر CLI)  
**التوافق:** Windows 10 (20H2+) | Windows 11 (21H2+)  
**آخر تحديث:** دمج موسوعة CLI: 7 ديسمبر 2026 · المحتوى الأصلي: مايو 2026

---

## ⚠️ قبل البدء

> هذا الدليل يتضمن تعديلات عميقة على النظام. قد تؤدي الأخطاء إلى عدم استقرار أو فقدان البيانات.

### قائمة التحقق الإلزامية

- [ ] إنشاء نقطة استعادة نظام (System Restore Point)
- [ ] أخذ نسخة احتياطية كاملة للبيانات المهمة
- [ ] توصيل الجهاز بالكهرباء (للأجهزة المحمولة)
- [ ] التأكد من إصدار Windows (اكتب `winver` في Run)
- [ ] فهم ما يفعله التعديل بالضبط
- [ ] معرفة طريقة التراجع عن التعديل (راجع الملحق ج)
- [ ] إغلاق جميع البرامج المفتوحة
- [ ] الحصول على صلاحيات المسؤول (Administrator)
- [ ] قراءة قسم "التعارضات والتداخلات" (الجزء 25) إذا كنت ستطبق أكثر من تعديل

### رموز التحذير

| الرمز | المعنى |
|---|---|
| ⚠️ | تحذير - قد يسبب مشاكل |
| 🔴 | خطر - قد يعطل النظام |
| 🟡 | احترس - يتطلب فهمًا عميقًا |
| 🟢 | آمن - يمكن تطبيقه بثقة |
| 💡 | نصيحة إضافية |
| 📚 | مرجع تقني رسمي |

---

## فهرس المحتويات

**1. ابدأ من هنا** — الإعدادات الآمنة، الأساسيات، القياس وخريطة الصيانة
- الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن · _مبتدئ → متوسط_
- الجزء الأول: الأساسيات التقنية · _متوسط_
- الجزء الثاني: أدوات Windows المدمجة · _متوسط_
- الجزء الثاني والعشرون: دليل القياس والأداء (Benchmarking) · _متوسط → متقدم_
- الجزء الرابع والعشرون: جدول الصيانة الدورية وخريطة القرار · _جميع المستويات_
- الجزء الخامس والعشرون: التعارضات والتداخلات بين التعديلات · _متقدم_

**2. الأوامر والإدارة** — CMD وPowerShell وGroup Policy والخدمات والأتمتة
- الجزء الثالث: CMD المتقدم · _متوسط → متقدم_
- الجزء الرابع: PowerShell المتقدم · _متقدم_
- الجزء السابع: Group Policy Editor · _متقدم_
- الجزء الثامن: إدارة الخدمات · _متوسط → متقدم_
- الجزء السابع عشر: Task Scheduler — أتمتة المهام · _متقدم_
- الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة · _متوسط → متقدم_
- الجزء الثلاثون: أتمتة التحسينات (Automation Scripts) · _متوسط → متقدم_

**3. الأداء والعتاد** — المعالج والذاكرة والرسوميات والأقراص والحرارة والصوت
- الجزء الخامس: تحسين الأداء الشامل · _متوسط → متقدم_
- الجزء السادس: تعديلات الريجستري المتقدمة · _متقدم_
- الجزء الحادي عشر: إدارة التعريفات · _متقدم_
- الجزء السادس عشر: إدارة الأقراص المتقدمة · _متقدم_
- الجزء الثامن والعشرون: إدارة الحرارة والطاقة (Thermal & Power Management) · _متوسط → متقدم_
- الجزء الحادي والثلاثون: تحسينات الصوت (Audio Optimization) · _مبتدئ → متوسط_

**4. الشبكات** — TCP/IP وDNS وتحسين اتصال الألعاب
- الجزء التاسع: تحسين الشبكات · _متقدم_
- الجزء السابع والعشرون: تحسين الشبكة للألعاب (Gaming Network Optimization) · _متقدم_

**5. الأمن والخصوصية** — Defender وBitLocker والجدار الناري وسجل الأحداث
- الجزء العاشر: الأمن المتقدم · _متقدم_
- الجزء الثامن عشر: Windows Firewall المتقدم · _متقدم_
- الجزء التاسع عشر: Event Viewer — كشف الاختراق والمشاكل · _متقدم_

**6. الإصلاح والصيانة** — إصلاح النظام والإقلاع وWindows Update وملفات ISO
- الجزء الثاني عشر: حل المشكلات الشائعة · _متوسط → متقدم_
- الجزء العشرون: إصلاح مشاكل Windows Update · _متوسط → متقدم_
- الجزء الحادي والعشرون: بناء Windows Custom ISO · _متقدم_

**7. الأنظمة الافتراضية** — WSL2 وHyper-V وWindows Sandbox
- الجزء الثالث عشر: WSL2 — Linux داخل Windows · _متقدم_
- الجزء الثالث عشر — ملحق: مشاكل WSL2 الشائعة وحلولها · _متقدم_
- الجزء الرابع عشر: Hyper-V وبيئات الاختبار · _متقدم_
- الجزء الخامس عشر: Windows Sandbox · _متوسط → متقدم_

**8. أسرار Windows 11** — VBS وRecall وViVeTool وميزات 24H2/25H2
- الجزء السادس والعشرون: أسرار Windows 11 الحصرية · _متقدم_
- الجزء التاسع والعشرون: ميزات Windows 11 24H2/25H2 الجديدة [2026] · _متقدم_

**9. الأدلة العملية** — البرامج الموصى بها، المواقع، واختصارات لوحة المفاتيح
- الجزء 32: دليل البرامج الموصى بها (Windows Software Guide) · _مبتدئ → متقدم_
- الجزء الثالث والثلاثون: دليل المواقع والأدوات الأونلاين — الإنتاجية والتصميم والذكاء الاصطناعي والبرمجة · _مبتدئ → متقدم_
- الجزء الرابع والثلاثون: دليل شامل لاختصارات لوحة المفاتيح (Windows 10 & 11) · _مبتدئ → متقدم_

**10. الملاحق والمراجع** — التوافق والروابط والتراجع والأسئلة الشائعة
- الملحق أ: جدول التوافق · _مرجعي_
- الملحق ب: روابط الأدوات الخارجية · _مرجعي_
- الملحق ج: كيفية التراجع عن التعديلات · _مرجعي_
- الملحق د: الأسئلة الشائعة (FAQ) · _مرجعي_
- الملحق هـ: المراجع والمصادر · _مرجعي_
- خاتمة الكتاب · _مرجعي_


---

## المسار 1: ابدأ من هنا

> الإعدادات الآمنة، الأساسيات، القياس وخريطة الصيانة

### الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن

> 🟢 **مستوى:** مبتدئ إلى متوسط
> **الهدف:** إعدادات Windows UI المدمجة التي لا تتطلب Registry أو CMD، مع تصنيف كل إجراء حسب مستوى الأمان وتوضيح الآلية التقنية
> **متطلب سابق:** لا يوجد

#### ت.1. إدارة الموارد وبدء التشغيل (Resource & Startup Management)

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
> 📚 **مرجع:** [Microsoft - Tips to improve PC performance](https://support.microsoft.com/en-us/windows/tips-to-improve-pc-performance-in-windows-b3b3ef5b-5953-fb6a-2528-4bbfb935071a)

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

#### ت.2. إعدادات الطاقة والأداء (Power & Performance Settings)

##### أ. تفعيل خطة الأداء العالي (High Performance Power Plan)

> 🟡 **مستوى الأمان:** آمن (لكنه يزيد استهلاك البطارية في الأجهزة المحمولة).
> **الآلية:** يمنع النظام من خفض تردد المعالج (CPU Throttling) لتوفير الطاقة، مما يضمن عمل المعالج بأقصى طاقته الترددية.

**المسار:**
1. اضغط `Win + R` واكتب `powercfg.cpl` ثم Enter
2. انقر على **Show additional plans**
3. اختر **High performance**

> 💡 **للمحترفين:** إذا لم تجدها، يمكنك إنشاؤها عبر "Create a power plan" من القائمة الجانبية.
> 💡 **للأجهزة المحمولة:** استخدم **Balanced** عند العمل على البطارية للحفاظ على عمرها.
> 📚 **مرجع:** [Microsoft - Power plans](https://learn.microsoft.com/en-us/windows-hardware/design/component-guidelines/power-management)

#### ت.3. الرسوميات والمؤثرات البصرية (Graphics & Visual Effects)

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

##### ب. تفعيل Hardware-Accelerated GPU Scheduling

> 🟡 **مستوى الأمان:** آمن (يتطلب إعادة تشغيل).
> **الآلية:** ينقل إدارة ذاكرة الرسوميات (VRAM) من CPU إلى GPU نفسها، مما يُقلل زمن الانتقال (Latency) ويُحسّن الأداء في التصميم والألعاب.

**المتطلبات:**
- NVIDIA: GTX 10-series وأحدث مع Driver 451.48+
- AMD: RX 5600/5700 series وأحدث مع Adrenalin 20.5.1+
- Windows 10 May 2020 Update أو Windows 11 22H2+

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

> 💡 **الحل البديل إذا لم يظهر الخيار:**
> ```reg
> [HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\GraphicsDrivers]
> "HwSchMode"=dword:00000002
> ```
> 📚 **مرجع:** [Microsoft - GPU Scheduling](https://learn.microsoft.com/en-us/windows-hardware/drivers/display/gpu-scheduling)

#### ت.4. التخزين والصيانة (Storage & Maintenance)

##### أ. تفعيل Storage Sense

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** أداة صيانة مؤتمتة تحذف الملفات المؤقتة (Temp files) وذاكرة التخزين المؤقت وملفات سلة المحذوفات دورياً، مما يمنع اختناق مساحة التخزين ويحافظ على سرعة القرص.

**المسار:**
```
Settings → System → Storage → Storage Sense: On
```

**الإعدادات المُوصى بها:**

| الخيار | القيمة | السبب |
|--------|--------|-------|
| Run Storage Sense | Every week | تنظيف دوري |
| Delete files in Recycle Bin | After 30 days | منع الاكتظاظ |
| Delete files in Downloads | After 60 days | حماية الملفات الجديدة |
| Delete temporary files | ✅ | تلقائي |

> ⚠️ **تحذير:** لا تُفعّل حذف Downloads إذا كنت تُنزّل ملفات كبيرة وتتركها مؤقتاً.

#### ت.5. إدارة خدمات النظام (System Services)

##### أ. تعديل خدمة SysMain (SuperFetch سابقاً)

> 🟡 **مستوى الأمان:** متوسط.
> **الآلية:** تقوم بتحميل البرامج المستخدمة بكثرة في RAM مسبقاً. مفيدة مع **HDD**، لكن مع **SSD/NVMe** فإن سرعة القرص كافية وتفعيلها يؤدي إلى استهلاك دورات قراءة/كتابة غير مبررة.

**المسار:**
1. اضغط `Win + R`، اكتب `services.msc` واضغط Enter
2. ابحث عن خدمة **SysMain**
3. انقر نقراً مزدوجاً، غيّر **Startup type** إلى **Disabled**
4. اضغط **Stop** ثم **Apply**

> 💡 **للتراجع:** اجعل Startup type = **Automatic** واضغط **Start**.
> 📚 **مرجع:** [Microsoft - SysMain Service](https://learn.microsoft.com/en-us/windows/application-management/svchost-service-refactoring)

#### ت.6. تحسينات متقدمة (Advanced Tweaks)

##### أ. تحجيم الذاكرة الظاهرية (Virtual Memory / Pagefile)

> 🟡 **مستوى الأمان:** متقدم.
> **الآلية:** الذاكرة الظاهرية هي مساحة من القرص تُستخدم كـ RAM احتياطية. ترك Windows يديرها تلقائياً قد يؤدي إلى تجزئة القرص. تحديد حجم ثابت يمنع إعادة التحجيم الديناميكي.

> 🔴 **تحذير:** إيقاف Pagefile تماماً سيؤدي إلى انهيار النظام (BSOD) عند امتلاء RAM.

**المسار:**
1. اضغط `Win + R`، اكتب `sysdm.cpl` واضغط Enter
2. تبويب **Advanced** → تحت **Performance** اختر **Settings**
3. تبويب **Advanced** → تحت **Virtual memory** اختر **Change**
4. ألغِ تحديد "**Automatically manage paging file size for all drives**"
5. اختر **Custom size**:

| RAM المثبت | الحجم الأولي (Initial) | الحجم الأقصى (Maximum) |
|-----------|----------------------|----------------------|
| 8 GB | 4096 MB | 4096 MB |
| 16 GB | 8192 MB | 8192 MB |
| 32 GB | 4096 MB | 4096 MB |

> 💡 **القاعدة:** اجعل القيمتين متساويتين لتجنب إعادة التحجيم الديناميكي. مع 32GB+ RAM، يمكن تقليل الحجم لأن الاحتياج أقل.
> 📚 **مرجع:** [Microsoft - Pagefile](https://learn.microsoft.com/en-us/windows/client-management/change-virtual-memory-size)

##### ب. إزالة برامج التضخم المدمجة (Debloat) عبر PowerShell

> 🟡 **مستوى الأمان:** متقدم.
> **الآلية:** يأتي النظام محملاً بتطبيقات مسبقة التثبيت تستهلك موارد الخلفية ومساحة التخزين. أوامر DISM تزيلها من الجذور.

> 🔴 **تحذير:** إزالة حزم نظام معينة (مثل Xbox Game Bar) قد تؤثر على تجربة الألعاب إذا كنت تعتمد عليها.

**الخطوات:**
1. ابحث عن **PowerShell**، انقر بزر الماوس الأيمن واختر **Run as administrator**
2. لإزالة تطبيق معين:

```powershell
# عرض جميع التطبيقات المثبتة
Get-AppxPackage | Select Name, PackageFullName

# إزالة تطبيق محدد (مثال: Weather)
Get-AppxPackage *bingweather* | Remove-AppxPackage

# إزالة تطبيقات شائعة غير ضرورية
Get-AppxPackage *Microsoft.WindowsMaps* | Remove-AppxPackage
Get-AppxPackage *Microsoft.Windows.Photos* | Remove-AppxPackage
Get-AppxPackage *Microsoft.MicrosoftSolitaireCollection* | Remove-AppxPackage
```

> ⚠️ **لا تُزِل:** Microsoft Store، Calculator، أو أي تطبيق تستخدمه فعلاً.
> 📚 **مرجع:** [Microsoft - AppxPackage](https://learn.microsoft.com/en-us/powershell/module/appx/remove-appxpackage)

#### ت.7. جدول ملخص — الإعدادات المتوازنة الآمنة

| الإعداد | المسار | القيمة المُوصى بها | الأولوية | مستوى الأمان | التأثير المتوقع |
|---------|--------|-------------------|----------|-------------|----------------|
| Startup Apps | Task Manager → Startup | تعطيل غير الضروري | ⭐⭐⭐⭐⭐ | 🟢 آمن | التأثير يتفاوت حسب الجهاز والبرامج؛ المعدل الملاحظ في معظم الأجهزة: تعطيل 3-5 برامج → تحسين 5-15% في وقت الإقلاع، 10+ برامج → 15-40% |
| Background Apps | Settings → Apps → Advanced | Never للتطبيقات غير الضرورية | ⭐⭐⭐ | 🟢 آمن | التأثير يتفاوت؛ المعدل الملاحظ: توفير 50-200MB RAM في الخلفية حسب عدد التطبيقات وطبيعتها |
| Power Plan | powercfg.cpl | High Performance | ⭐⭐⭐⭐ | 🟡 احترس (البطارية) | استجابة CPU أفضل؛ التأثير يتفاوت حسب المعالج، ملموس في المهام المكثفة وأقل وضوحاً في الاستخدام العادي |
| Visual Effects | sysdm.cpl → Advanced → Performance | Custom (خطوط + thumbnails فقط) | ⭐⭐⭐ | 🟢 آمن | تحسين ملموس على GPU مدمج وأجهزة متوسطة؛ أقل تأثيراً على أجهزة بـ GPU مستقل قوي |
| Game Mode | Settings → Gaming | On | ⭐⭐⭐ | 🟢 آمن | تقليل DPC Latency أثناء الألعاب؛ التأثير يختلف حسب تعريفات النظام والخدمات العاملة |
| Storage Sense | Settings → System → Storage | On + Weekly | ⭐⭐⭐⭐ | 🟢 آمن | منع الاختناق التدريجي للمساحة (صيانة وقائية)؛ التأثير يظهر على المدى البعيد لا فورياً |
| GPU Settings (NVIDIA/AMD) | Control Panel/Radeon Software | Maximum Performance | ⭐⭐⭐⭐ | 🟢 آمن | تحسين ملاحظ في الألعاب والتطبيقات الثقيلة؛ يتفاوت حسب طراز GPU ونوع التطبيق |
| Hardware Acceleration | Browser Settings | Off (عند الحاجة فقط) | ⭐⭐ | 🟡 احترس | حل مشاكل التعليقات مع تعريفات قديمة؛ قد يُقلّل الأداء إذا عُطِّل دون سبب |
| Hardware-Accelerated GPU | Settings → Display → Graphics | On (إن دُعم) | ⭐⭐⭐ | 🟡 احترس | التأثير يتفاوت؛ المعدل الملاحظ: تقليل GPU latency بنسبة 5-15%، أكثر وضوحاً في الألعاب التنافسية |
| SysMain | services.msc | Disabled (مع SSD فقط) | ⭐⭐⭐ | 🟡 احترس | تقليل كتابة SSD غير مبررة؛ لا تأثير ملحوظ على الأداء الفوري، الفائدة وقائية لعمر SSD |
| Virtual Memory | sysdm.cpl → Advanced → Virtual Memory | Custom size ثابت | ⭐⭐ | 🟡 احترس | منع تجزئة القرص (وقائي)؛ لا تحسين فوري ملحوظ في معظم الحالات |
| Debloat (UWP) | PowerShell (Admin) | إزالة التطبيقات غير الضرورية | ⭐⭐ | 🟡 احترس | التأثير يتفاوت حسب التطبيقات المُزالة؛ المعدل الملاحظ: توفير 200MB-2GB مساحة، تقليل طفيف لنشاط الخلفية |

#### ت.8. قياس الأداء الأساسي قبل أي تعديل (Baseline Measurement)

> 🟢 **مستوى الأمان:** آمن تماماً — قراءة فقط، لا يُعدِّل النظام.
> **الهدف:** قياس أداء نظامك الحالي قبل تطبيق أي تحسين، حتى تتمكن من مقارنة النتائج بموضوعية وتحديد ما أثّر فعلاً وما لم يُحدث فرقاً.

> 💡 **لماذا هذه الخطوة ضرورية؟** بدون قياس أساسي (Baseline)، لن تعرف إن كان التحسين أفاد أم لا. كثير من التحسينات "تُحسَّ" نفسياً لكن لا تُقاس فعلياً — القياس يفصل الحقيقة عن الوهم.

##### أ. قياس الأداء العام بـ WinSAT (مدمج في Windows)

```cmd
winsat formal
```

> شغّل الأمر في CMD كمسؤول. سيستغرق 3-5 دقائق ويختبر CPU وRAM والقرص وGPU.

**عرض نتائج WinSAT:**
```cmd
winsat results
```

أو تحقق من التقرير المحفوظ في:
```
C:\Windows\Performance\WinSAT\DataStore\
```

> ⚠️ **سجّل النتائج** في ملف نصي أو صورة قبل المتابعة.

##### ب. قياس سرعة القرص

**الطريقة السريعة (Task Manager):**
```
Ctrl + Shift + Esc → Performance → Disk
→ لاحظ: Active time % / Read / Write speeds
```

**الأداة المتخصصة:**
- **CrystalDiskMark** (مجاني): يقيس سرعة القراءة/الكتابة التسلسلية والعشوائية
- **الرابط:** https://crystalmark.info/en/software/crystaldiskmark/

##### ج. قياس وقت الإقلاع

```powershell
# عرض وقت آخر إقلاع بالثواني
(Get-Date) - (gcim Win32_OperatingSystem).LastBootUpTime
```

أو من Event Viewer:
```
Event Viewer → Windows Logs → System
→ ابحث عن Event ID: 6013 (وقت التشغيل)
```

##### د. جدول تسجيل Baseline (احفظه قبل أي تعديل)

| المقياس | قبل التعديل | بعد التعديل | الفرق |
|--------|------------|------------|-------|
| وقت الإقلاع (ثانية) | | | |
| CPU عند الخمول % | | | |
| RAM المُستخدم عند الخمول (GB) | | | |
| سرعة قراءة القرص (MB/s) | | | |
| درجة WinSAT الكلية | | | |

> 💡 **النصيحة:** التقط لقطة شاشة لـ Task Manager → Performance بعد تشغيل النظام مباشرة (بدون فتح أي برنامج) — هذه هي قيمة Baseline الأدق.

### الجزء الأول: الأساسيات التقنية

> 🟡 **المستوى:** متوسط
> **متطلب سابق:** الجزء التمهيدي (مستحسن)

#### 1.1. فهم بنية Windows الداخلية

##### مراحل إقلاع النظام (Boot Process)

عند الضغط على زر التشغيل، يمر النظام بالمراحل التالية:

1. **UEFI/BIOS** - فحص الهاردوير الأولي (POST)
2. **Windows Boot Manager** (`bootmgfw.efi`) - تحديد موقع النظام
3. **Winload.efi** - تحميل نواة النظام (`ntoskrnl.exe`) وطبقة تجريد الهاردوير (`hal.dll`)
4. **Kernel Initialization** - بدء تشغيل النواة (الشاشة سوداء لكن النظام "حي")
5. **Session Manager** (`smss.exe`) - بدء الجلسات
6. **Winlogon & Services** (`winlogon.exe`, `services.exe`) - تشغيل الخدمات وتسجيل الدخول
7. **Explorer.exe** - "سطح المكتب" وشريط المهام

> 💡 **حقيقة مهمة:** إذا تعطل `Explorer.exe`، يمكنك الضغط على `Ctrl+Shift+Esc` وتشغيل `cmd` أو أي برنامج آخر. النظام يعمل بدون واجهة رسومية (Headless).
> 📚 **مرجع:** [Microsoft - Boot Process](https://learn.microsoft.com/en-us/windows-hardware/drivers/kernel/boot-options-in-windows)

#### 1.2. Hybrid Boot و Fast Startup

> 🟡 **فهم الفرق:**
> - **إيقاف التشغيل العادي (Shut down):** يغلق البرامج فقط ويحفظ حالة النواة في `hiberfil.sys`
> - **إعادة التشغيل (Restart):** إعادة تشغيل حقيقية (Cold Boot) - يُنصح به للمشاكل
> - **السبات (Hibernate):** يحفظ كل شيء في الذاكرة ويغلق الجهاز

##### ⚠️ متى تكون Fast Startup مشكلة؟

- عند وجود Memory Leaks
- عند مشاكل في التعريفات لا تُحل
- عند تثبيت تحديثات النظام
- عند العمل على بيئة تطوير (Development)

##### كيفية الإغلاق الحقيقي (Full Shutdown)

**الطريقة الأولى:** اضغط Shift أثناء النقر على Shut down

**الطريقة الثانية:** استخدم الأمر التالي في CMD (كمسؤول):
```cmd
shutdown /s /t 0
```

**الطريقة الثالثة:** تعطيل Fast Startup نهائيًا:
```cmd
powercfg /h off
```
> ⚠️ هذا يعطل Hibernate أيضًا ويحرر مساحة القرص المساوية لحجم RAM.
> 📚 **مرجع:** [Microsoft - Fast Startup](https://learn.microsoft.com/en-us/windows-hardware/design/component-guidelines/fast-startup)

#### 1.3. الملفات والمجلدات المحمية

| المجلد/الملف | الوظيفة | المالك |
|-------------|---------|--------|
| `System Volume Information` | نقاط استعادة النظام وقاعدة بيانات الفهرسة | SYSTEM |
| `$WinREAgent` | تحديثات النظام ومحاولات الاسترداد | TrustedInstaller |
| `Pagefile.sys` | الذاكرة الافتراضية (RAM على القرص) | SYSTEM |
| `Swapfile.sys` | تبديل التطبيقات الحديثة (UWP) | SYSTEM |
| `hiberfil.sys` | ملف السبات (Fast Startup) | SYSTEM |

> 🔴 **تحذير:** لا تحاول تغيير صلاحيات هذه الملفات يدويًا. استخدم أدوات مثل **NSudo** أو **PowerRun** للوصول المؤقت.
> 📚 **مرجع:** [Microsoft - File Permissions](https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/access-control)

### الجزء الثاني: أدوات Windows المدمجة

> 🟢 **المستوى:** متوسط
> **متطلب سابق:** الجزء الأول (مستحسن)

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

#### 2.2. PSR (Problem Steps Recorder)

> 🟢 **الوظيفة:** يسجل كل نقرة ونافذة وخطأ في ملف HTML واحد.

**للتشغيل:** اضغط `Win + R` واكتب `psr.exe`

**الاستخدامات:**
- شرح مشكلة تقنية لشخص آخر
- توثيق إجراءات العمل
- إنشاء دليل تعليمي

> ⚠️ **ملاحظة:** تم إخفاء هذه الأداة في Windows 11 24H2 لكنها لا تزال موجودة.

#### 2.3. Reliability Monitor

> 🟢 **الوظيفة:** رسم بياني يومي لاستقرار النظام (1-10).

**للتشغيل:** `Win + R` → `perfmon /rel`

**ما يظهره:**
- متى انهار تطبيق؟
- متى تم تثبيت تعريف جديد؟
- متى ظهرت شاشة زرقاء (BSOD)؟

#### 2.4. Resource Monitor (resmon)

> 🟢 **الوظيفة:** كشف دقيق لاستهلاك الموارد.

**للتشغيل:** `Win + R` → `resmon`

**التبويبات المهمة:**
- **CPU:** العمليات التي تستهلك المعالج
- **Memory:** البرامج التي تستهلك الذاكرة
- **Disk:** الملفات التي يتم قراءتها/كتابتها الآن
- **Network:** الاتصالات النشطة والمنافذ المفتوحة (مفيد لاكتشاف التروجانات)

#### 2.5. أدوات Sysinternals

> 🟡 **المصدر:** Microsoft (مجانية)
> **الرابط:** https://learn.microsoft.com/sysinternals

| الأداة | الوظيفة | البديل عن |
|--------|---------|-----------|
| **Process Explorer** | شجرة العمليات مع VirusTotal | Task Manager |
| **Autoruns** | كل ما يعمل عند الإقلاع | msconfig |
| **TCPView** | الاتصالات اللحظية | netstat |
| **Process Monitor** | مراقبة ملفات/ريجستري في الوقت الفعلي | - |

> 📚 **مرجع:** [Microsoft - Sysinternals](https://learn.microsoft.com/en-us/sysinternals/)


#### أوامر CLI إضافية مُدمجة من الموسوعة



##### fastfetch — معلومات النظام

> **الفئة:** System Diagnostics · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

ملخص سريع للعتاد والنظام بمخرجات نصية.

**الأمر:**

```bat
fastfetch --structure OS:Host:CPU:GPU:Memory:Disk
```

- **المتطلبات:** winget install Fastfetch-cli.Fastfetch
- **طريقة الاستخدام:** --logo none لإخفاء الشعار.
- **أمثلة أو أوامر مرتبطة:**
  - `fastfetch --logo none`
- **النتيجة:** قائمة مواصفات منسقة.
- **الفائدة:** مشاركة مواصفات الجهاز سريعًا.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** winget uninstall Fastfetch-cli.Fastfetch
- **المرجع:** <https://github.com/fastfetch-cli/fastfetch>

##### Get-HotFix — التحديثات المثبتة

> **الفئة:** System Diagnostics · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يسرد تحديثات KB المثبتة بتواريخها.

**الأمر:**

```powershell
Get-HotFix | Sort InstalledOn -Descending | Select -First 10
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** للتحقق من تطبيق تحديث أمني معيّن.
- **أمثلة أو أوامر مرتبطة:**
  - `Get-HotFix -Id KB5000000`
- **النتيجة:** آخر التحديثات.
- **الفائدة:** التأكد من ترقيع الثغرات.
- **التوافق:** PowerShell 2+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-hotfix>

##### Get-ComputerInfo — تقرير شامل

> **الفئة:** System Diagnostics · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يجمع معلومات النظام والعتاد والـ BIOS في كائن واحد.

**الأمر:**

```powershell
Get-ComputerInfo | Select WindowsVersion,OsBuildNumber,CsProcessors,BiosVersion,OsUptime
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** ثقيل نسبيًا؛ اختر الحقول.
- **أمثلة أو أوامر مرتبطة:**
  - `systeminfo`
- **النتيجة:** مواصفات تفصيلية.
- **الفائدة:** بديل systeminfo بكائنات.
- **التوافق:** PowerShell 5.1+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-computerinfo>

##### handle — من يقفل هذا الملف؟ (Sysinternals)

> **الفئة:** Process & Service Management · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يعرض العمليات التي تفتح ملفًا أو مجلدًا، لحل «الملف قيد الاستخدام».

**الأمر:**

```bat
handle64 -nobanner C:\Path\file.txt
```

- **المتطلبات:** تنزيل Sysinternals (مجاني، غير مفتوح المصدر)
- **طريقة الاستخدام:** أغلق البرنامج المالك بدل إغلاق المقبض قسرًا.
- **النتيجة:** اسم العملية وPID.
- **الفائدة:** فك قفل ملف قبل حذفه.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/sysinternals/downloads/handle>

##### Get-WindowsCapability — ميزات اختيارية

> **الفئة:** Windows Hidden Commands & Features · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يسرد القدرات الاختيارية (OpenSSH، RSAT) ويثبّتها من سطر الأوامر.

**الأمر:**

```powershell
Get-WindowsCapability -Online | Where State -eq Installed | Select Name
```

- **المتطلبات:** إنترنت للتثبيت
- **طريقة الاستخدام:** للتثبيت: Add-WindowsCapability -Online -Name OpenSSH.Client~~~~0.0.1.0
- **أمثلة أو أوامر مرتبطة:**
  - `Get-WindowsCapability -Online | Where Name -like 'OpenSSH*'`
- **النتيجة:** قائمة بالمثبّت.
- **الفائدة:** إضافة SSH دون برامج إضافية.
- **التوافق:** Windows 10 1809+
- **التراجع/الإزالة:** Remove-WindowsCapability -Online -Name <Name>
- **المرجع:** <https://learn.microsoft.com/powershell/module/dism/get-windowscapability>

##### البرامج المثبّتة من السجل

> **الفئة:** System Diagnostics · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يسرد البرامج المثبّتة (64 و32 بت) بنسخها وناشريها.

**الأمر:**

```powershell
Get-ItemProperty HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*,HKLM:\Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\* | Where DisplayName | Select DisplayName,DisplayVersion,Publisher | Sort DisplayName
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** بديل أسرع وآمن من Win32_Product الذي قد يُشغّل إصلاح MSI.
- **النتيجة:** جدول البرامج.
- **الفائدة:** جرد برامج الجهاز أو كشف برنامج مجهول.
- **التوافق:** PowerShell 2+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-itemproperty>

##### DISM /Get-Features — ميزات Windows

> **الفئة:** Windows Hidden Commands & Features · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** Administrator

يسرد ميزات التشغيل المفعّلة والمعطّلة (Hyper-V، .NET 3.5، Sandbox).

**الأمر:**

```bat
DISM /Online /Get-Features /Format:Table
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** للتفعيل: DISM /Online /Enable-Feature /FeatureName:NetFx3 /All
- **أمثلة أو أوامر مرتبطة:**
  - `DISM /Online /Enable-Feature /FeatureName:Containers-DisposableClientVM /All`
- **النتيجة:** جدول بالميزات وحالتها.
- **الفائدة:** تفعيل Windows Sandbox وغيره بلا واجهة.
- **التوافق:** Windows 8+
- **التراجع/الإزالة:** DISM /Online /Disable-Feature /FeatureName:<الاسم>
- **المرجع:** <https://learn.microsoft.com/windows-hardware/manufacture/desktop/enable-or-disable-windows-features-using-dism>

---

### الجزء الثاني والعشرون: دليل القياس والأداء (Benchmarking)

> 🟡 **المستوى:** متوسط → متقدم
> **متطلب سابق:** الجزء الحادي والعشرون
> **تحذير ما قبل التنفيذ:** [ ] سجلت قياسات أساسية قبل أي تعديل

> 💡 **القاعدة الذهبية:** لا تقيّم تعديلاً بدون قياس قبله وبعده. الشعور الذاتي خادع.

#### 22.1. قياس الأداء قبل وبعد التعديل

**أدوات القياس الموصى بها:**

| الأداة | ما تقيسه | مجاناً؟ |
|--------|---------|---------|
| **LatencyMon** | تأخير النظام في الوقت الفعلي (DPC Latency) | ✅ |
| **CrystalDiskMark** | سرعة القراءة والكتابة للقرص | ✅ |
| **3DMark** | أداء الألعاب (GPU+CPU) | ✅ (نسخة أساسية) |
| **AIDA64** | فحص شامل لكل المكونات | 💰 |
| **HWiNFO64** | مراقبة الحرارة والأداء لحظياً | ✅ |
| **Cinebench R24** | قياس أداء المعالج | ✅ |

> 📚 **مرجع:** [Microsoft - Performance Tuning](https://learn.microsoft.com/en-us/windows-hardware/test/weg/)

#### 22.2. قياس تأخير النظام (DPC Latency)

```
الأداة: LatencyMon
المؤشر الجيد: DPC Latency < 1000 µs باستمرار
الخطر: > 2000 µs يعني مشاكل في الصوت والألعاب
```

**مشاكل شائعة تسبب DPC Latency عالي:**
- تعريف Wi-Fi قديم → حدّثه أو استبدله
- `ndis.sys` (الشبكة) → جرب تعطيل Network Adapter مؤقتاً للتشخيص
- تعريف صوت Realtek → استخدم تعريف Generic بدلاً منه

#### 22.3. جدول القياس الموصى به

| قبل تطبيق التعديل | الأداة | بعد تطبيق التعديل |
|------------------|--------|-----------------|
| قياس DPC Latency | LatencyMon | قياس DPC Latency |
| قياس سرعة القرص | CrystalDiskMark | قياس سرعة القرص |
| قياس وقت الإقلاع | `systeminfo \| find "Boot Time"` | قياس وقت الإقلاع |
| قياس أداء GPU | 3DMark | قياس أداء GPU |


#### أوامر CLI إضافية مُدمجة من الموسوعة



##### typeperf — عدّادات الأداء

> **الفئة:** System Monitoring & Logging · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يطبع قيم عدّادات الأداء (Performance Counters) في الطرفية أو CSV.

**الأمر:**

```bat
typeperf "\Processor(_Total)\% Processor Time" -si 2 -sc 5
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** -si الفاصل بالثواني، -sc عدد العيّنات، -o لحفظ CSV.
- **أمثلة أو أوامر مرتبطة:**
  - `typeperf "\Memory\Available MBytes" -sc 3`
  - `typeperf -q Memory`
- **النتيجة:** سطر لكل عيّنة بالقيمة والوقت.
- **الفائدة:** مراقبة CPU/RAM بسكربت دون واجهة.
- **التوافق:** Windows XP+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/typeperf>

##### logman — جمع عدّادات الأداء في الخلفية

> **الفئة:** System Monitoring & Logging · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

ينشئ مجمّع بيانات أداء يعمل في الخلفية ويحفظ القيم في ملف.

**الأمر:**

```bat
logman create counter PerfLog -c "\Processor(_Total)\% Processor Time" "\Memory\Available MBytes" -si 5 -o C:\PerfLogs\perf
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** شغّله بـ logman start ثم أوقفه بـ logman stop، وافتح الملف الناتج (CSV/BLG).
- **أمثلة أو أوامر مرتبطة:**
  - `logman start PerfLog`
  - `logman stop PerfLog`
  - `logman delete PerfLog`
- **النتيجة:** ملف أداء يغطي فترة المراقبة.
- **الفائدة:** رصد بطء متقطّع على مدى ساعات.
- **التوافق:** Windows XP+
- **التراجع/الإزالة:** logman delete PerfLog
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/logman>

##### Get-Counter — عدّادات الأداء بـ PowerShell

> **الفئة:** System Monitoring & Logging · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يقرأ عدّادات الأداء ككائنات يمكن تصفيتها وتصديرها.

**الأمر:**

```powershell
Get-Counter '\Processor(_Total)\% Processor Time' -SampleInterval 2 -MaxSamples 5
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** Get-Counter -ListSet * لاستكشاف العدّادات المتاحة.
- **أمثلة أو أوامر مرتبطة:**
  - `Get-Counter '\Memory\Available MBytes' -Continuous`
  - `Get-Counter -ListSet Memory`
- **النتيجة:** عيّنات بقيمة العدّاد والوقت.
- **الفائدة:** بديل typeperf بكائنات.
- **التوافق:** PowerShell 2+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.diagnostics/get-counter>

##### wpr — تسجيل أداء Windows

> **الفئة:** System Diagnostics · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يسجّل أثرًا (ETL) للمعالج والقرص والإقلاع لتحليل عميق لاحقًا.

**الأمر:**

```bat
wpr -start GeneralProfile -filemode
```

- **المتطلبات:** لا شيء (التحليل يحتاج WPA من Windows ADK)
- **طريقة الاستخدام:** أعد إنتاج المشكلة ثم: wpr -stop C:\trace.etl
- **أمثلة أو أوامر مرتبطة:**
  - `wpr -profiles`
  - `wpr -cancel`
- **النتيجة:** ملف ETL.
- **الفائدة:** تحديد سبب بطء الإقلاع أو التجمّد.
- **التوافق:** Windows 10+
- **التراجع/الإزالة:** wpr -cancel
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/wpr>

##### tracerpt — تحويل ملفات ETL

> **الفئة:** System Monitoring & Logging · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يحوّل ملفات التتبع (ETL) إلى CSV أو XML قابلة للقراءة.

**الأمر:**

```bat
tracerpt C:\trace.etl -o C:\trace.csv -of CSV -y
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** يعمل مع مخرجات wpr وpktmon وlogman.
- **النتيجة:** تقارير CSV.
- **الفائدة:** قراءة الأثر بدون برامج رسومية.
- **التوافق:** Windows XP+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/tracerpt_1>

---

### الجزء الرابع والعشرون: جدول الصيانة الدورية وخريطة القرار

> 🟢 **المستوى:** جميع المستويات
> **متطلب سابق:** أي جزء سابق

#### 24.1. خريطة القرار — من أين تبدأ؟

> 💡 **كيفية الاستخدام:** حدد هدفك الأساسي، ثم اتبع المسار المُقترح بالترتيب. لا تحتاج لتطبيق كل الأجزاء في المسار — أوقف عند الجزء الذي يحقق هدفك.

##### 🎮 تحسين أداء الألعاب

```
الجزء التمهيدي (ت.2: High Performance + ت.3: GPU Scheduling)
    ↓
الجزء 5 (تحسين الأداء: MSI Mode + Core Parking)
    ↓
الجزء 9 (تحسين الشبكة: TCP + DNS للألعاب أونلاين)
    ↓
الجزء 11 (التعريفات: DDU + تحديث GPU Driver)
    ↓ [اختياري للمتقدمين]
الجزء 22 (قياس التحسن: LatencyMon + 3DMark)
```

##### 🔒 تأمين النظام

```
الجزء التمهيدي (إعدادات الخصوصية الأساسية)
    ↓
الجزء 10 (الأمن: Defender + BitLocker + AppLocker + ASR)
    ↓
الجزء 18 (Firewall: قواعد متقدمة + Whitelist Mode)
    ↓
الجزء 19 (Event Viewer: مراقبة Event IDs الخطيرة)
    ↓ [اختياري]
القسم 8.2 (تعطيل Telemetry الكاملة)
```

##### 🧹 تخصيص Windows وإزالة الانتفاخ

```
الجزء التمهيدي (ت.6: Debloat + تعطيل Background Apps)
    ↓
الجزء 6 (الريجستري: واجهة مخصصة + تعديلات الاستجابة)
    ↓
الجزء 7 (GPO: منع التحديثات الإجبارية + التحكم بالخصوصية)
    ↓
الجزء 8 (الخدمات: تعطيل الخدمات غير المستخدمة)
    ↓ [للمتقدمين جداً]
الجزء 21 (Custom ISO — اقرأ التحذيرات القانونية أولاً)
```

##### 🔧 حل مشكلة حالية

```
هل المشكلة في ملفات النظام؟
    → الجزء 12 (SFC + DISM + Bootloader)

هل المشكلة في Windows Update؟
    → الجزء 20 (إعادة تعيين Update + DISM)

هل المشكلة في التعريفات (BSOD / جهاز لا يعمل)؟
    → الجزء 11 (DDU + إعادة تثبيت التعريف)

هل المشكلة شبكة / إنترنت؟
    → الجزء 3 (netsh reset) + الجزء 9

هل المشكلة في WSL أو بيئة افتراضية؟
    → ملحق الجزء 13 (مشاكل WSL الشائعة)
         + ملحق الجزء 14 (مشاكل Hyper-V)
```

##### 💻 بيئة تطوير احترافية

```
الجزء 13 (WSL2: تثبيت + ضبط الأداء + Docker)
    ↓
الجزء 14 (Hyper-V: VMs للاختبار)
    ↓
الجزء 15 (Windows Sandbox: لاختبار البرامج المجهولة)
    ↓ [اختياري]
الجزء 18 (Firewall: استثناءات WSL2 / Docker)
```

##### ⚙️ أتمتة وإدارة النظام

```
الجزء 17 (Task Scheduler: جدولة مهام مخصصة)
    ↓
الجزء 23 (سكربتات جاهزة: تنظيف + نسخ احتياطي + إعداد جهاز)
    ↓
الجزء 24 (جدول الصيانة الدورية)
```

**جدول التقدير الزمني للتطبيق:**

| المسار | الوقت المتوقع | المستوى المطلوب |
|--------|--------------|----------------|
| 🎮 ألعاب (أساسي) | 30-60 دقيقة | مبتدئ |
| 🎮 ألعاب (متقدم) | 2-3 ساعات | متوسط |
| 🔒 أمن النظام | 1-2 ساعة | متوسط → متقدم |
| 🧹 إزالة الانتفاخ | 45-90 دقيقة | متوسط |
| 🔧 حل مشكلة محددة | 15-60 دقيقة | حسب المشكلة |
| 💻 بيئة تطوير | 1-2 ساعة | متقدم |

#### 24.2. جدول الصيانة الدورية

| التكرار | المهمة | الأداة/الأمر | المرجع |
|---------|--------|-------------|--------|
| **أسبوعياً** | تحديث Windows والبرامج | `winget upgrade --all` | الجزء 23 |
| **أسبوعياً** | تفريغ الـ Temp والمؤقتة | سكربت التنظيف (الجزء 23.2) | الجزء 23 |
| **شهرياً** | فحص ملفات النظام | `sfc /scannow` | الجزء 12 |
| **شهرياً** | تحديث التعريفات | Device Manager / منصات الشركة | الجزء 11 |
| **شهرياً** | فحص القرص | CrystalDiskMark | الجزء 22 |
| **كل 3 أشهر** | نسخ احتياطي للتعريفات | سكربت النسخ (الجزء 23.3) | الجزء 23 |
| **كل 3 أشهر** | مراجعة الخدمات والبدء | Autoruns | الجزء 2 |
| **كل 6 أشهر** | فحص الأداء الشامل | سكربت الفحص (الجزء 23.4) | الجزء 23 |
| **سنوياً** | مراجعة قواعد Firewall | PowerShell (الجزء 18) | الجزء 18 |
| **سنوياً** | مسح تاريخ Event Viewer | `wevtutil cl System` | الجزء 19 |

### الجزء الخامس والعشرون: التعارضات والتداخلات بين التعديلات

> 🔴 **المستوى:** متقدم
> **متطلب سابق:** جميع الأجزاء السابقة
> **تحذير:** هذا الجزء ضروري قبل تطبيق أكثر من تعديل معاً. تجاهله قد يؤدي إلى عدم استقرار.

#### 25.1. جدول التعارضات المعروفة

| التعديل الأول | التعديل الثاني | نوع التعارض | الحل |
|-------------|-------------|------------|------|
| **Ultimate Performance Power Plan** (5.4) | **Core Parking يدوي** (5.6) | تكرار وظيفي | Ultimate Performance تلغي Core Parking تلقائياً. لا تطبق الاثنين معاً. |
| **GPU Settings Maximum Performance** (5.1) | **Hardware Acceleration تعطيل** (5.2) | تناقض منطقي | تعطيل Hardware Acceleration في المتصفحات لا يتعارض مع إعدادات GPU العامة. لكن تفعيل كليهما قد يسبب استهلاكاً مرتفعاً للطاقة. |
| **Timer Resolution** (5.3) | **HPET** (5.4) | تناقض تقني | Timer Resolution وHPET يتعارضان في الإعدادات. اختبر كليهما واختر الأفضل لجهازك. |
| **CPU Parking تعطيل** (5.5) | **Power Throttling** (10.7) | تكرار وظيفي | كلاهما يمنع Windows من تقييد أداء المعالج. لا حاجة لتطبيق كليهما معاً. |
| **Nagle Algorithm** (9.6) | **Network Buffer** (9.7) | إيجابي | يُحسّنان الأداء الشبكي معاً دون تعارض. |
| **VBS/HVCI** (26.1) | **Credential Guard** (10.4) | تكرار وظيفي | كلاهما يستخدم Virtualization Based Security. تعطيل VBS يعطل Credential Guard أيضاً. |
| **Spectre/Meltdown** (10.5) | **Windows Update** | خطر أمني | تعطيل Spectre/Meltdown يُعرّضك لثغرات أمنية. تأكد من تفعيل Windows Update كبديل. |
| **تعطيل SysMain** (ت.5 / 8.1) | **SSD حديث NVMe** | إيجابي (لا تعارض) | مع SSD NVMe، تعطيل SysMain مُستحسن. |
| **تعطيل SysMain** (ت.5 / 8.1) | **HDD قديم** | سلبي | مع HDD، SysMain مفيد. لا تعطلها. |
| **تفعيل MSI Mode** (5.7) | **كرت الصوت أو USB** | خطر | MSI Mode مخصص لـ GPU فقط. تطبيقه على كرت الصوت يعطله. |
| **Hardware-Accelerated GPU Scheduling** (ت.3) | **تعديلات الريجستري للشبكة** (6.7) | محتمل | قد يسبب latency spikes في encoding متعدد. اختبر كل تعديل على حدة. |
| **تعطيل Telemetry** (8.2) | **Windows Update** | محتمل | قد تمنع بعض تحديثات Windows من العمل. استخدم "Basic" بدلاً من "Security" إذا احتجت التحديثات. |
| **تعطيل Windows Search** (8.1) | **استخدام Everything** | إيجابي | Everything بديل أسرع. التعطيل مُستحسن. |
| **تعطيل Print Spooler** (8.1) | **الطباعة عبر الشبكة** | سلبي | Print Spooler ضروري للطباعة. لا تعطلها إذا كنت تطبع. |
| **Fast Startup = Off** (1.2) | **Hibernate = On** | تناقض منطقي | `powercfg /h off` يعطل الاثنين. إذا أردت Hibernate مع إيقاف Fast Startup، استخدم `powercfg /h /type reduced`. |
| **Whitelist Firewall Mode** (18.2) | **WSL2 / Docker** | سلبي | يحظر اتصالات WSL2. أضف استثناءات صريحة لـ WSL2 وDocker. |
| **تعطيل Memory Compression** (5.8) | **RAM < 16GB** | سلبي | مع RAM أقل من 16GB، Memory Compression مفيد. لا تعطلها. |
| **تعديلات الريجستري العميقة** (6.x) | **Group Policy** (7.x) | تكرار | GPO تتجاوز الريجستري في كثير من الحالات. استخدم GPO إذا متاح. |

#### 25.2. قواعد التطبيق الآمن

1. **قاعدة التدرج:** طبق تعديلاً واحداً في كل مرة، ثم اختبر الاستقرار لمدة 24-48 ساعة.
2. **قاعدة القياس:** سجل قياساً أساسياً (Baseline) قبل أي تعديل (راجع الجزء 22).
3. **قاعدة التوثيق:** دوّن كل تعديل تطبقه مع التاريخ، لسهولة التراجع.
4. **قاعدة الاستثناء:** إذا كنت تستخدم بيئة تطوير (WSL2, Docker, Hyper-V)، راجع التعارضات المتعلقة بالشبكة والافتراضية أولاً.
5. **قاعدة الاحتياطي:** دائماً أنشئ System Restore Point قبل تطبيق تعديلات متعددة.

#### 25.3. سيناريوهات شائعة

**السيناريو 1: جهاز ألعاب + SSD NVMe**
- ✅ Ultimate Performance (5.4)
- ✅ تعطيل SysMain (ت.5)
- ✅ MSI Mode للـ GPU (5.7)
- ✅ تعطيل Windows Search (8.1) + استخدام Everything
- ❌ لا تطبق Core Parking يدوياً (5.6) — مكرر

**السيناريو 2: لابتوب للعمل + HDD**
- ✅ Balanced Power Plan (بدلاً من Ultimate)
- ✅ إبقاء SysMain مفعلاً
- ✅ تعطيل Background Apps (ت.1)
- ❌ لا تعطل SysMain — سيؤدي إلى بطء فاضح

**السيناريو 3: بيئة تطوير (WSL2 + Docker)**
- ✅ WSL2 مفعل (13)
- ✅ Docker Desktop مع WSL2 Backend
- ❌ لا تستخدم Whitelist Firewall (18.2) بدون استثناءات WSL2
- ✅ Hardware-Accelerated GPU Scheduling (ت.3) إذا دُعم

---

## المسار 2: الأوامر والإدارة

> CMD وPowerShell وGroup Policy والخدمات والأتمتة

### الجزء الثالث: CMD المتقدم

> 🟡 **المستوى:** متوسط → متقدم
> **متطلب سابق:** الجزء الثاني
> **تحذير ما قبل التنفيذ:** [ ] أنشأت نقطة استعادة | [ ] أفهم ما يفعله كل أمر

#### 3.1. أوامر CMD المتقدمة

##### WMIC (Windows Management Instrumentation)

> ⚠️ **ملاحظة:** تم إهمال هذه الأداة رسمياً في Windows 10/11. استخدم PowerShell بدلاً منها للمهام الجديدة. الأوامر التالية مُدرجة للتوافق مع الأنظمة القديمة فقط.

**حذف برنامج لا يقبل الحذف:**
```cmd
wmic product where name="اسم_البرنامج" call uninstall /nointeractive
```
> استبدل `اسم_البرنامج` بالاسم الدقيق كما يظهر في Programs and Features.

**معرفة الرقم التسلسلي للجهاز:**
```cmd
wmic bios get serialnumber
wmic baseboard get product,Manufacturer,version,serialnumber
```

> 💡 **البديل الحديث في PowerShell:**
> ```powershell
> Get-CimInstance Win32_BIOS | Select SerialNumber
> Get-CimInstance Win32_BaseBoard | Select Product,Manufacturer,Version,SerialNumber
> ```
> 📚 **مرجع:** [Microsoft - WMIC Deprecation](https://learn.microsoft.com/en-us/windows/win32/wmisdk/wmic)

##### Cipher (الحذف الآمن)

> ⚠️ **تحذير:** هذا الأمر يستغرق ساعات طويلة ويمنع استعادة البيانات نهائيًا.

**مسح المساحة الفارغة في القرص C:**
```cmd
cipher /w:C:
```
> 💡 **نصيحة:** استبدل `C:` بالقرص المستهدف. تأكد من وجود مساحة كافية.
> 📚 **مرجع:** [Microsoft - Cipher](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cipher)

##### Driverquery (كشف التعريفات)

**تقرير كامل عن التعريفات:**
```cmd
driverquery /v /fo list > C:\drivers_report.txt
```
> 💡 **للبحث عن تعريفات غير موقعة (مؤشر على Rootkits):**
> ```cmd
> driverquery /v | findstr "False"
> ```

#### 3.2. إدارة الصلاحيات (NTFS Permissions)

##### الاستيلاء على الملكية (Take Ownership)

```cmd
takeown /f "C:\Windows\System32\example.exe" /a
```
> `/a` تعطي الملكية لمجموعة Administrators وليس للمستخدم الحالي.

##### منح صلاحيات كاملة

```cmd
icacls "C:\Windows\System32\example.exe" /grant Administrators:F
```
> 💡 **للتراجع:** `icacls "..." /reset`
> 📚 **مرجع:** [Microsoft - Icacls](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls)

#### 3.3. شبكات CMD المتقدمة

**استخراج كلمة مرور Wi-Fi محفوظة:**
```cmd
netsh wlan show profile name="اسم_الشبكة" key=clear
```

**إعادة بناء الشبكة بالكامل:**
```cmd
netsh int ip reset
netsh winsock reset
ipconfig /flushdns
```
> 💡 **متى تستخدم:** بعد انقطاع الإنترنت الغامض، أو تغيير الشبكة.
> 📚 **مرجع:** [Microsoft - Netsh](https://learn.microsoft.com/en-us/windows-server/networking/technologies/netsh/netsh)


#### أوامر CLI إضافية مُدمجة من الموسوعة



##### robocopy /MIR /L — مزامنة آمنة (تجربة)

> **الفئة:** File & Directory Operations · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** مرتفعة · **الصلاحيات:** عادي

مزامنة مجلدين؛ /L يعرض ما سيحدث دون تنفيذ.

**الأمر:**

```bat
robocopy D:\Src E:\Backup /MIR /L /NP /NDL
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** احذف /L للتنفيذ الفعلي. /MIR يحذف من الوجهة الملفات غير الموجودة بالمصدر.
- **أمثلة أو أوامر مرتبطة:**
  - `robocopy D:\Src E:\Backup /E /R:2 /W:2 /MT:16`
- **النتيجة:** قائمة بالملفات التي ستُنسخ أو تُحذف.
- **الفائدة:** نسخ احتياطي سريع متعدد الخيوط.
- **التوافق:** Windows Vista+
- **التراجع/الإزالة:** لا رجوع بعد /MIR الفعلي — جرّب /L دائمًا
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/robocopy>

##### certutil -hashfile / Get-FileHash

> **الفئة:** File & Directory Operations · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

حساب بصمة ملف (SHA256…) للتحقق من سلامة التنزيلات.

**الأمر:**

```powershell
Get-FileHash .\file.iso -Algorithm SHA256
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** في CMD: certutil -hashfile file.iso SHA256
- **أمثلة أو أوامر مرتبطة:**
  - `certutil -hashfile file.iso SHA256`
- **النتيجة:** قيمة الهاش للمقارنة.
- **الفائدة:** التحقق من ملفات ISO والبرامج.
- **التوافق:** PowerShell 4+ / certutil Windows 7+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.utility/get-filehash>

##### gsudo — sudo لـ Windows

> **الفئة:** User & Permission Management · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** تعديل · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** عادي (يطلب UAC)

رفع الصلاحيات من نفس الطرفية دون فتح نافذة جديدة.

**الأمر:**

```bat
gsudo sfc /scannow
```

- **المتطلبات:** winget install gerardog.gsudo
- **طريقة الاستخدام:** gsudo !! لإعادة آخر أمر بصلاحيات.
- **أمثلة أو أوامر مرتبطة:**
  - `gsudo notepad`
  - `gsudo !!`
- **النتيجة:** ينفّذ الأمر بصلاحيات Administrator.
- **الفائدة:** سير عمل أسرع بالطرفية.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** winget uninstall gerardog.gsudo
- **المرجع:** <https://github.com/gerardog/gsudo>

##### attrib — كشف وإخفاء الملفات

> **الفئة:** Windows Hidden Commands & Features · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** عادي

يعرض أو يغيّر سمات الملف (مخفي، نظام، للقراءة فقط).

**الأمر:**

```bat
attrib -h -s /s /d E:\*
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** مفيد لفلاشة فيها ملفات اختفت بسبب فيروس اختصارات. لا تنفذه على C:\.
- **أمثلة أو أوامر مرتبطة:**
  - `attrib +h secret.txt`
- **النتيجة:** تظهر الملفات المخفية.
- **الفائدة:** استعادة ملفات مخفية.
- **التوافق:** Windows 2000+
- **التراجع/الإزالة:** attrib +h +s
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/attrib>

##### mklink — روابط رمزية ووصلات

> **الفئة:** Windows Hidden Commands & Features · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** Administrator (للرمزية /D ما لم يُفعّل Developer Mode)

ينشئ رابطًا رمزيًا أو وصلة (Junction) لنقل مجلد كبير لقرص آخر دون كسر المسارات.

**الأمر:**

```bat
mklink /J C:\Users\Me\Big D:\Big
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** انقل المجلد أولًا إلى الوجهة ثم أنشئ الوصلة بالمسار الأصلي.
- **أمثلة أو أوامر مرتبطة:**
  - `mklink /D C:\link D:\target`
- **النتيجة:** مجلد يظهر بالمسارين.
- **الفائدة:** تحرير القرص C: دون تغيير إعدادات البرامج.
- **التوافق:** Windows Vista+
- **التراجع/الإزالة:** rmdir C:\Users\Me\Big (يحذف الوصلة فقط)
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/mklink>

##### fsutil file createnew — ملف اختبار

> **الفئة:** Windows Hidden Commands & Features · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

ينشئ ملفًا بحجم محدد لاختبار السرعة أو المساحة.

**الأمر:**

```bat
fsutil file createnew C:\test.bin 1073741824
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** الحجم بالبايت (1 جيجا هنا).
- **النتيجة:** ملف 1GB.
- **الفائدة:** اختبار النسخ والشبكة.
- **التوافق:** Windows XP+
- **التراجع/الإزالة:** del C:\test.bin
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/fsutil-file>

##### tar — أرشفة مدمجة

> **الفئة:** File & Directory Operations · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

ينشئ ويفك أرشيفات zip وtar دون برامج إضافية.

**الأمر:**

```bat
tar -a -c -f C:\out.zip -C C:\Docs .
```

- **المتطلبات:** bsdtar مدمج بـ Windows 10 1803+
- **طريقة الاستخدام:** الامتداد يحدد الصيغة. للفك: tar -xf out.zip -C D:\dest
- **أمثلة أو أوامر مرتبطة:**
  - `tar -xf C:\out.zip -C D:\dest`
- **النتيجة:** ملف الأرشيف.
- **الفائدة:** ضغط سريع بلا تثبيت.
- **التوافق:** Windows 10 1803+
- **التراجع/الإزالة:** احذف الأرشيف
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/tar>

##### quser — من مسجّل الدخول على الجهاز

> **الفئة:** User & Permission Management · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يعرض جلسات المستخدمين النشطة (محلية أو RDP) ووقت الدخول.

**الأمر:**

```bat
quser
```

- **المتطلبات:** Windows Pro أو أعلى (غير متوفر في Home)
- **طريقة الاستخدام:** للجهاز البعيد: quser /server:اسم_الجهاز
- **أمثلة أو أوامر مرتبطة:**
  - `query session`
- **النتيجة:** جدول جلسات بوقت الدخول.
- **الفائدة:** كشف جلسة RDP غير متوقعة أو مستخدم متصل.
- **التوافق:** Windows Vista+ (Pro/Enterprise)
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/quser>

##### fc /b — مقارنة ملفين بايت ببايت

> **الفئة:** File & Directory Operations · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يقارن ملفين ثنائيين ويعرض الفروقات.

**الأمر:**

```bat
fc /b original.iso copy.iso
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** للنصوص: fc a.txt b.txt
- **أمثلة أو أوامر مرتبطة:**
  - `fc /n a.txt b.txt`
- **النتيجة:** FC: no differences encountered إن تطابقا.
- **الفائدة:** التأكد من سلامة نسخة بعد النقل.
- **التوافق:** Windows 2000+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/fc>

##### subst — قرص افتراضي لمسار طويل

> **الفئة:** Productivity & Time-Saving Commands · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يعيّن حرف قرص لمجلد عميق فيصبح الوصول إليه قصيرًا.

**الأمر:**

```bat
subst X: C:\Projects\Client\2026\Reports
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** للإزالة: subst X: /d. لا يبقى بعد إعادة التشغيل.
- **أمثلة أو أوامر مرتبطة:**
  - `subst`
- **النتيجة:** يظهر X: كقرص جديد.
- **الفائدة:** اختصار مسارات طويلة أو تجاوز حد 260 حرفًا.
- **التوافق:** Windows 2000+
- **التراجع/الإزالة:** subst X: /d
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/subst>

##### tree /f — شجرة المجلدات

> **الفئة:** File & Directory Operations · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يطبع بنية المجلدات والملفات على شكل شجرة للتوثيق.

**الأمر:**

```bat
tree C:\Project /f /a > tree.txt
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** /a لحروف ASCII فقط حتى لا يتخرّب النص.
- **النتيجة:** ملف نصي بالبنية.
- **الفائدة:** توثيق مشروع أو مشاركة بنية مجلدات.
- **التوافق:** Windows XP+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/tree>

---

### الجزء الرابع: PowerShell المتقدم

> 🟡 **المستوى:** متقدم
> **متطلب سابق:** الجزء الثالث
> **تحذير ما قبل التنفيذ:** [ ] فهمت سياسة التنفيذ | [ ] أدرك مخاطر الأوامر الإدارية

#### 4.1. تجاوز سياسة التنفيذ (Execution Policy)

> ⚠️ **تحذير:** تغيير هذه السياسة يقلل من أمان النظام.

**الطريقة المؤقتة (للسكربت الحالي فقط):**
```powershell
PowerShell.exe -ExecutionPolicy Bypass -File .\Script.ps1
```

**الطريقة الدائمة (يتطلب Admin):**
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

> 📚 **مرجع:** [Microsoft - Execution Policy](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/set-executionpolicy)

#### 4.2. أوامر One-Liner قوية

**تحميل ملف من الإنترنت:**
```powershell
Invoke-WebRequest -Uri "https://example.com/file.exe" -OutFile "C:\file.exe"
```
> ⚠️ **تم تصحيح خطأ طباعي:** المسار الأصلي كان `C:\file.exe` (يحتوي على فراغ غير صحيح).

**أكبر 10 ملفات تستهلك المساحة:**
```powershell
Get-ChildItem C:\ -Recurse -ErrorAction SilentlyContinue | 
    Sort-Object Length -Descending | 
    Select-Object -First 10 Name, @{Name="MB";Expression={$_.Length / 1MB}}
```

**تصدير جميع تعريفات الجهاز:**
```powershell
Export-WindowsDriver -Online -Destination "D:\DriversBackup"
```
> 💡 **استبدل** `D:\DriversBackup` بالمسار المناسب لجهازك.
> 📚 **مرجع:** [Microsoft - Export-WindowsDriver](https://learn.microsoft.com/en-us/powershell/module/dism/export-windowsdriver)

#### 4.3. إدارة العمليات والخدمات

**إيقاف جميع عمليات Edge:**
```powershell
Get-Process | Where-Object {$_.Name -like "*Edge*"} | Stop-Process -Force
```

**الخدمات التي تعمل حاليًا:**
```powershell
Get-Service | Where-Object {$_.Status -eq 'Running'}
```

#### 4.4. إدارة Windows Defender (للمحترفين فقط)

> 🔴 **تحذير:** هذه الأوامر تقلل من حماية النظام. استخدمها فقط في بيئات معزولة أو للاختبار. يجب وجود حل أمني بديل إذا كنت ستعطل Defender بشكل دائم.

**تعطيل المراقبة اللحظية (مؤقتًا):**
```powershell
Set-MpPreference -DisableRealtimeMonitoring $true
```

**إضافة استثناء:**
```powershell
Add-MpPreference -ExclusionPath "C:\MyTools"
```
> استبدل `C:\MyTools` بالمسار الفعلي.

**تعطيل إرسال العينات:**
```powershell
Set-MpPreference -MAPSReporting 0
Set-MpPreference -SubmitSamplesConsent 0
```

> 📚 **مرجع:** [Microsoft - Set-MpPreference](https://learn.microsoft.com/en-us/powershell/module/defender/set-mppreference)


#### أوامر CLI إضافية مُدمجة من الموسوعة



##### Get-Content -Wait — متابعة ملف سجل

> **الفئة:** Productivity & Time-Saving Commands · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يعرض آخر أسطر ملف ويتابع الإضافات (مثل tail -f).

**الأمر:**

```powershell
Get-Content C:\logs\app.log -Tail 20 -Wait
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** Ctrl+C للخروج.
- **النتيجة:** بث حي للسجل.
- **الفائدة:** تتبّع الأخطاء لحظيًا.
- **التوافق:** PowerShell 3+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-content>

##### Measure-Command — قياس زمن أمر

> **الفئة:** Productivity & Time-Saving Commands · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يقيس زمن تنفيذ كتلة أوامر.

**الأمر:**

```powershell
Measure-Command { Get-ChildItem C:\Windows -Recurse -ErrorAction SilentlyContinue }
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** للمقارنة بين طريقتين لنفس العمل.
- **النتيجة:** TotalSeconds وغيرها.
- **الفائدة:** تحسين سكربتاتك.
- **التوافق:** PowerShell 2+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.utility/measure-command>

##### Start-BitsTransfer — تنزيل ملف

> **الفئة:** Task Automation & Scripting · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

تنزيل بخلفية BITS يستأنف عند الانقطاع.

**الأمر:**

```powershell
Start-BitsTransfer -Source https://example.com/file.zip -Destination C:\Downloads\file.zip
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** -Asynchronous لتنزيل في الخلفية.
- **النتيجة:** الملف في المجلد المحدد.
- **الفائدة:** تنزيلات كبيرة وغير مستقرة.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** احذف الملف
- **المرجع:** <https://learn.microsoft.com/powershell/module/bitstransfer/start-bitstransfer>

##### سجل أوامر PowerShell وخصوصيته

> **الفئة:** Security & Privacy · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** عادي

يحدد ملف سجل أوامرك الذي قد يحوي كلمات سر وتوكنات كتبتها بالأوامر.

**الأمر:**

```powershell
(Get-PSReadLineOption).HistorySavePath
```

- **المتطلبات:** PSReadLine
- **طريقة الاستخدام:** للحذف: Remove-Item (Get-PSReadLineOption).HistorySavePath. افحصه قبل المشاركة.
- **أمثلة أو أوامر مرتبطة:**
  - `Get-Content (Get-PSReadLineOption).HistorySavePath -Tail 20`
- **النتيجة:** مسار ملف ConsoleHost_history.txt.
- **الفائدة:** منع تسرّب أسرار مكتوبة بالأوامر.
- **التوافق:** PowerShell 5.1+
- **التراجع/الإزالة:** لا رجوع بعد الحذف
- **المرجع:** <https://learn.microsoft.com/powershell/module/psreadline/get-psreadlineoption>

---

### الجزء السابع: Group Policy Editor

> 🟡 **المستوى:** متقدم
> **متطلب سابق:** الجزء السادس
> **تحذير ما قبل التنفيذ:** [ ] أستخدم Windows Pro/Enterprise | [ ] أو فعّلت GPEdit يدوياً في Home

> 💡 **ملاحظة:** يتضمن هذا الجزء الآن إعدادات DNS وتحسينات الشبكات الأساسية (القسم 7.1 و7.2) بالإضافة إلى Group Policy.

#### 7.1. تفعيل GPEdit في Windows Home

> 🟡 **ملاحظة:** GPEdit غير متوفر رسميًا في نسخة Home.

**الحل:** أنشئ ملف `enable_gpedit.bat` والصق فيه:
```batch
@echo off
pushd "%~dp0"
dir /b %SystemRoot%\servicing\Packages\Microsoft-Windows-GroupPolicy-ClientExtensions-Package~3*.mum >List.txt
dir /b %SystemRoot%\servicing\Packages\Microsoft-Windows-GroupPolicy-ClientTools-Package~3*.mum >>List.txt
for /f %%i in ('findstr /i . List.txt 2^>nul') do dism /online /norestart /add-package:"%SystemRoot%\servicing\Packages\%%i"
pause
```

شغّل الملف كمسؤول وأعد التشغيل.

#### 7.2. إعدادات Group Policy المهمة

**منع تحديثات التعريفات الإجبارية:**
```
المسار: Computer Configuration → Administrative Templates → Windows Components → Windows Update → Manage updates offered from Windows Update
الإعداد: Do not include drivers with Windows Updates
الحالة: Enabled
```

**منع إعادة التشغيل التلقائية:**
```
المسار: Computer Configuration → Administrative Templates → Windows Components → Windows Update → Legacy Policies
الإعداد: No auto-restart with logged on users for scheduled automatic updates installations
الحالة: Enabled
```

**تحرير عرض النطاق الترددي المحجوز:**
```
المسار: Computer Configuration → Administrative Templates → Network → QoS Packet Scheduler
الإعداد: Limit reservable bandwidth
الحالة: Enabled → 0%
```

> 📚 **مرجع:** [Microsoft - Group Policy](https://learn.microsoft.com/en-us/windows/security/threat-protection/windows-security-configuration-framework/group-policy)

### الجزء الثامن: إدارة الخدمات

> 🟡 **المستوى:** متوسط → متقدم
> **متطلب سابق:** الجزء السابع
> **تحذير ما قبل التنفيذ:** [ ] فهمت وظيفة كل خدمة قبل التعطيل | [ ] غيّرت إلى Manual بدلاً من Disabled كإجراء أولي

#### 8.1. الخدمات الآمنة للتعطيل

> 🟡 **القاعدة الذهبية:** غيّر إلى Manual بدلًا من Disabled كإجراء آمن.

| الخدمة | الوظيفة | الإجراء |
|--------|---------|---------|
| Connected User Experiences and Telemetry | جمع البيانات | **Disable** |
| SysMain (Superfetch) | التحميل المسبق | Disable فقط مع SSD |
| Windows Search | البحث في الملفات | Manual إذا استخدمت Everything |
| Print Spooler | الطباعة | Disable إذا لم تكن تطبع |
| Downloaded Maps Manager | خرائط Windows | Disable |
| Touch Keyboard Service | لوحة المفاتيح اللمسية | Disable إذا لم تستخدم شاشة لمس |
| Diagnostic Policy Service | تشخيص المشاكل | Manual |
| Xbox Live services | ألعاب Xbox | Manual أو Disable |
| Remote Registry | التحكم عن بُعد | Disable |
| Remote Desktop Services | سطح المكتب البعيد | Manual |

#### 8.2. تعطيل التجسس (Telemetry) بشكل كامل

> 🔴 **تحذير:** هذا قد يمنع بعض تحديثات Windows من العمل. راجع الجزء 25 للتعارضات المحتملة.

**الطريقة الآمنة عبر PowerShell:**
```powershell
# إيقاف الخدمات
Stop-Service DiagTrack -Force
Stop-Service dmwappushservice -Force

# تعطيل بدء التشغيل
Set-Service DiagTrack -StartupType Disabled
Set-Service dmwappushservice -StartupType Disabled
```

**حظر خوادم Microsoft عبر ملف hosts:**
أضف إلى `C:\Windows\System32\drivers\etc\hosts`:
```
0.0.0.0 vortex.data.microsoft.com
0.0.0.0 vortex-win.data.microsoft.com
0.0.0.0 telecommand.telemetry.microsoft.com
0.0.0.0 oca.telemetry.microsoft.com
0.0.0.0 sqm.telemetry.microsoft.com
```

> 📚 **مرجع:** [Microsoft - Diagnostic Data](https://learn.microsoft.com/en-us/windows/privacy/configure-windows-diagnostic-data-in-your-organization)


#### أوامر CLI إضافية مُدمجة من الموسوعة



##### Get-Process — أثقل العمليات

> **الفئة:** Process & Service Management · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يعرض أكثر العمليات استهلاكًا للذاكرة أو المعالج.

**الأمر:**

```powershell
Get-Process | Sort-Object WorkingSet64 -Descending | Select-Object -First 10 Name,Id,@{n='MB';e={[int]($_.WorkingSet64/1MB)}}
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** غيّر الترتيب إلى CPU لعرض الأكثر استخدامًا للمعالج.
- **أمثلة أو أوامر مرتبطة:**
  - `Get-Process | Sort CPU -Desc | Select -First 5 Name,CPU`
  - `Stop-Process -Name notepad`
- **النتيجة:** جدول بأعلى 10 عمليات.
- **الفائدة:** إيجاد المتسبب في البطء.
- **التوافق:** PowerShell 2+
- **التراجع/الإزالة:** Stop-Process لا يُتراجع عنه
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-process>

##### tasklist /svc — العمليات وخدماتها

> **الفئة:** Process & Service Management · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يربط كل عملية بالخدمات التي تستضيفها (مفيد مع svchost).

**الأمر:**

```bat
tasklist /svc /fi "imagename eq svchost.exe"
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** /fi للتصفية، /m لعرض الوحدات المحمّلة.
- **أمثلة أو أوامر مرتبطة:**
  - `tasklist /m ntdll.dll`
  - `tasklist /v /fo csv`
- **النتيجة:** قائمة PID مع أسماء الخدمات.
- **الفائدة:** معرفة أي خدمة داخل svchost تستهلك الموارد.
- **التوافق:** Windows XP+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/tasklist>

##### Win32_Process — سطر أوامر كل عملية

> **الفئة:** Process & Service Management · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يعرض الأمر الكامل الذي شغّل كل عملية (غير متاح في Get-Process).

**الأمر:**

```powershell
Get-CimInstance Win32_Process | Select ProcessId,Name,CommandLine | Where CommandLine
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** أضف Where Name -eq 'chrome.exe' للتصفية.
- **أمثلة أو أوامر مرتبطة:**
  - `Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Select CommandLine`
- **النتيجة:** قائمة بأسطر الأوامر.
- **الفائدة:** كشف عمليات مريبة أو معاملات تشغيل.
- **التوافق:** PowerShell 3+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/windows/win32/cimwin32prov/win32-process>

##### خدمات تلقائية متوقفة

> **الفئة:** Process & Service Management · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يعرض الخدمات المضبوطة تلقائية لكنها لا تعمل.

**الأمر:**

```powershell
Get-Service | Where {$_.StartType -eq 'Automatic' -and $_.Status -ne 'Running'} | Select Name,Status
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** بعضها طبيعي (Delayed Start، مهام تشغيل مرة واحدة).
- **أمثلة أو أوامر مرتبطة:**
  - `Get-Service | Group Status`
- **النتيجة:** قائمة بالخدمات المتوقفة.
- **الفائدة:** إيجاد خدمة فشلت عند الإقلاع.
- **التوافق:** PowerShell 3+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-service>

##### sc.exe failure — إعادة تشغيل خدمة تلقائيًا

> **الفئة:** Task Automation & Scripting · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** Administrator

يضبط ماذا تفعل الخدمة عند انهيارها (إعادة تشغيل، تشغيل أمر).

**الأمر:**

```bat
sc.exe failure MyService reset= 86400 actions= restart/60000/restart/60000/restart/60000
```

- **المتطلبات:** اسم الخدمة
- **طريقة الاستخدام:** المسافة بعد علامة = ضرورية. القيم بالميلي ثانية.
- **أمثلة أو أوامر مرتبطة:**
  - `sc.exe qfailure MyService`
- **النتيجة:** تسجيل سياسة الفشل.
- **الفائدة:** خدمة تنهار من حين لآخر.
- **التوافق:** Windows XP+
- **التراجع/الإزالة:** sc.exe failure MyService reset= 0 actions= ""
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/sc-failure>

---

### الجزء السابع عشر: Task Scheduler — أتمتة المهام

> 🟡 **المستوى:** متقدم
> **متطلب سابق:** الجزء السادس عشر
> **تحذير ما قبل التنفيذ:** [ ] فهمت تأثير المهمة المجدولة | [ ] اختبرت السكربت يدوياً أولاً

#### 17.1. إنشاء مهمة مجدولة عبر PowerShell

**مثال: تنظيف تلقائي كل أسبوع:**
```powershell
# تعريف الإجراء
$Action = New-ScheduledTaskAction -Execute "PowerShell.exe" `
    -Argument "-NoProfile -WindowStyle Hidden -File C:\Scripts\cleanup.ps1"

# تعريف الوقت (كل أحد الساعة 3 صباحاً)
$Trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Sunday -At "03:00AM"

# إعدادات المهمة
$Settings = New-ScheduledTaskSettingsSet `
    -RunOnlyIfIdle $false `
    -StartWhenAvailable $true `
    -WakeToRun $false

# تسجيل المهمة
Register-ScheduledTask `
    -TaskName "WeeklyCleanup" `
    -Action $Action `
    -Trigger $Trigger `
    -Settings $Settings `
    -RunLevel Highest `
    -Force
```

> 📚 **مرجع:** [Microsoft - Scheduled Tasks](https://learn.microsoft.com/en-us/powershell/module/scheduledtasks/)

#### 17.2. أنواع المشغلات (Triggers) المفيدة

```powershell
# عند تشغيل Windows
New-ScheduledTaskTrigger -AtStartup

# عند تسجيل دخول المستخدم
New-ScheduledTaskTrigger -AtLogOn

# كل X دقيقة
New-ScheduledTaskTrigger -RepetitionInterval (New-TimeSpan -Minutes 30) -Once -At "00:00"

# عند حدث معين في Event Viewer
$CIMTriggerClass = Get-CimClass -ClassName MSFT_TaskEventTrigger -Namespace Root/Microsoft/Windows/TaskScheduler
$Trigger = New-CimInstance -CimClass $CIMTriggerClass -ClientOnly
$Trigger.Subscription = '<QueryList><Query Id="0"><Select Path="System">*[System[EventID=6006]]</Select></Query></QueryList>'
```

#### 17.3. إدارة المهام الموجودة

```powershell
# عرض جميع المهام
Get-ScheduledTask | Where-Object {$_.State -ne 'Disabled'}

# تشغيل مهمة يدوياً
Start-ScheduledTask -TaskName "WeeklyCleanup"

# تعطيل مهمة
Disable-ScheduledTask -TaskName "MicrosoftEdgeUpdateTaskMachineCore"

# حذف مهمة
Unregister-ScheduledTask -TaskName "WeeklyCleanup" -Confirm:$false

# عرض سجل تنفيذ مهمة
Get-ScheduledTaskInfo -TaskName "WeeklyCleanup"
```

> 💡 **مهام Microsoft الموصى بتعطيلها:**
> - `MicrosoftEdgeUpdateTaskMachineCore` — تحديثات Edge الإجبارية
> - `Adobe Acrobat Update Task` — إذا لا تحتاج التحديث التلقائي
> - `GoogleUpdateTask*` — تحديثات Chrome (يمكن تحديثه يدوياً)

### الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة

> 🟡 **المستوى:** متوسط → متقدم
> **متطلب سابق:** الجزء الثاني والعشرون
> **ملاحظة:** تم توحيد الأوامر المتكررة من الأجزاء السابقة هنا لتجنب التكرار.

#### 23.1. سكربت تحديث البرامج

```powershell
#Requires -RunAsAdministrator
winget upgrade --all --include-unknown --accept-package-agreements --accept-source-agreements
```

#### 23.2. سكربت التنظيف العميق

```batch
@echo off
echo [INFO] بدء التنظيف العميق...

:: حذف ملفات Temp
del /s /f /q %temp%\*.* 2>nul
rmdir /s /q %temp% 2>nul
mkdir %temp%

:: حذف Temp النظام
del /s /f /q C:\Windows\Temp\*.* 2>nul

:: حذف Prefetch (يُعاد بناؤه تلقائيًا)
del /s /f /q C:\Windows\Prefetch\*.* 2>nul

:: إعادة تعيين Store
wsreset.exe

:: تفريغ DNS
ipconfig /flushdns

echo [OK] تم التنظيف بنجاح!
pause
```

#### 23.3. سكربت نسخ التعريفات

```powershell
#Requires -RunAsAdministrator
$Destination = "D:\DriversBackup_$(Get-Date -Format 'yyyyMMdd')"
New-Item -ItemType Directory -Path $Destination -Force
Export-WindowsDriver -Online -Destination $Destination
Write-Host "تم النسخ إلى: $Destination" -ForegroundColor Green
```

> 💡 **ملاحظة:** هذا السكربت يوحد الأوامر من الجزء 4.2 والجزء 11.3 في مكان واحد.

#### 23.4. سكربت فحص صحة النظام الشامل

```powershell
#Requires -RunAsAdministrator
# ==============================
# Windows Health Check Script
# ==============================
Write-Host "=== فحص صحة النظام ===" -ForegroundColor Cyan

# فحص ملفات النظام
Write-Host "`n[1/5] فحص ملفات النظام (SFC)..." -ForegroundColor Yellow
sfc /scannow

# فحص القرص
Write-Host "`n[2/5] فحص القرص..." -ForegroundColor Yellow
$disk = Get-PhysicalDisk | Select-Object FriendlyName, OperationalStatus, HealthStatus, MediaType
$disk | Format-Table -AutoSize

# فحص الذاكرة
Write-Host "`n[3/5] حالة الذاكرة..." -ForegroundColor Yellow
$mem = Get-CimInstance Win32_OperatingSystem
$totalRAM = [math]::Round($mem.TotalVisibleMemorySize / 1MB, 2)
$freeRAM  = [math]::Round($mem.FreePhysicalMemory / 1MB, 2)
$usedRAM  = $totalRAM - $freeRAM
Write-Host "RAM المستخدم: $usedRAM GB / $totalRAM GB"

# فحص درجات الحرارة (إذا كانت مدعومة)
Write-Host "`n[4/5] حالة البطاريات (إن وجدت)..." -ForegroundColor Yellow
powercfg /batteryreport /output "C:\battery_report.html" 2>$null
if ($?) { Write-Host "تقرير البطارية: C:\battery_report.html" }

# ملخص محركات الأقراص
Write-Host "`n[5/5] ملخص الأقراص..." -ForegroundColor Yellow
Get-PSDrive -PSProvider FileSystem | 
    Where-Object {$_.Used -gt 0} |
    Select-Object Name, 
        @{N="الإجمالي (GB)";E={[math]::Round($_.Used/1GB + $_.Free/1GB,1)}},
        @{N="المستخدم (GB)";E={[math]::Round($_.Used/1GB,1)}},
        @{N="الحر (GB)";E={[math]::Round($_.Free/1GB,1)}} |
    Format-Table -AutoSize

Write-Host "`n=== انتهى الفحص ===" -ForegroundColor Green
```

#### 23.5. سكربت إعداد جهاز جديد من الصفر

```powershell
#Requires -RunAsAdministrator
# ==============================
# New PC Setup Script
# ==============================
Write-Host "=== إعداد الجهاز الجديد ===" -ForegroundColor Cyan

# تثبيت البرامج الأساسية عبر winget
$Apps = @(
    "Google.Chrome",
    "Mozilla.Firefox",
    "7zip.7zip",
    "Microsoft.VisualStudioCode",
    "VideoLAN.VLC",
    "Notepad++.Notepad++",
    "WinDirStat.WinDirStat",
    "voidtools.Everything"
)

foreach ($App in $Apps) {
    Write-Host "تثبيت: $App" -ForegroundColor Yellow
    winget install --id $App -e --silent --accept-package-agreements --accept-source-agreements
}

# إعدادات النظام الأساسية
Write-Host "`nضبط إعدادات النظام..." -ForegroundColor Yellow

# تفعيل عرض امتدادات الملفات
Set-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" `
    -Name "HideFileExt" -Value 0

# تفعيل عرض الملفات المخفية
Set-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" `
    -Name "Hidden" -Value 1

# تعطيل Sticky Keys
Set-ItemProperty -Path "HKCU:\Control Panel\Accessibility\StickyKeys" `
    -Name "Flags" -Value "506"

Write-Host "`n=== اكتمل الإعداد! ===" -ForegroundColor Green
Write-Host "يُنصح بإعادة التشغيل الآن." -ForegroundColor Yellow
```

#### 23.6. سكربت نسخ احتياطي تلقائي مجدول

```powershell
#Requires -RunAsAdministrator
# ==============================
# Auto Backup Script
# ==============================

$Source      = "$env:USERPROFILE\Documents"
$Destination = "D:\Backup\$(Get-Date -Format 'yyyy-MM-dd')"
$LogFile     = "D:\Backup\backup_log.txt"

# إنشاء مجلد الوجهة
New-Item -ItemType Directory -Path $Destination -Force | Out-Null

Write-Host "بدء النسخ الاحتياطي..." -ForegroundColor Yellow
"[$(Get-Date)] بدء النسخ: $Source → $Destination" | Out-File $LogFile -Append

# النسخ مع تجاهل الأخطاء
robocopy $Source $Destination /E /COPYALL /R:3 /W:5 /LOG+:$LogFile /NP

# حذف النسخ الأقدم من 30 يوماً
Get-ChildItem "D:\Backup" -Directory | 
    Where-Object {$_.CreationTime -lt (Get-Date).AddDays(-30)} |
    Remove-Item -Recurse -Force

"[$(Get-Date)] انتهى النسخ بنجاح" | Out-File $LogFile -Append
Write-Host "تم النسخ إلى: $Destination" -ForegroundColor Green
```

**جدولة السكربت تلقائياً:**
```powershell
$Action  = New-ScheduledTaskAction -Execute "PowerShell.exe" -Argument "-File C:\Scripts\backup.ps1"
$Trigger = New-ScheduledTaskTrigger -Daily -At "02:00AM"
Register-ScheduledTask -TaskName "DailyBackup" -Action $Action -Trigger $Trigger -RunLevel Highest -Force
```


#### أوامر CLI إضافية مُدمجة من الموسوعة



##### Remove-Item -WhatIf — تنظيف TEMP بتجربة

> **الفئة:** System Optimization & Performance · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** مرتفعة · **الصلاحيات:** عادي

يحذف الملفات المؤقتة؛ -WhatIf يعرض ما سيحدث دون حذف.

**الأمر:**

```powershell
Remove-Item "$env:TEMP\*" -Recurse -Force -WhatIf
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** احذف -WhatIf للتنفيذ. أغلق البرامج أولًا؛ الملفات المقفلة تُتجاهل مع -ErrorAction SilentlyContinue.
- **أمثلة أو أوامر مرتبطة:**
  - `Clear-RecycleBin -Force`
- **النتيجة:** قائمة بما سيُحذف.
- **الفائدة:** استرجاع مساحة وتنظيف آثار.
- **التوافق:** PowerShell 3+
- **التراجع/الإزالة:** لا رجوع بعد الحذف
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.management/remove-item>

##### forfiles — حذف ملفات أقدم من 30 يومًا

> **الفئة:** File & Directory Operations · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** مرتفعة · **الصلاحيات:** عادي

ينفّذ أمرًا على ملفات أقدم من عدد أيام محدد.

**الأمر:**

```bat
forfiles /p C:\Logs /s /m *.log /d -30 /c "cmd /c echo @path"
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** بدّل echo @path بـ del @path بعد مراجعة القائمة.
- **النتيجة:** قائمة المسارات.
- **الفائدة:** تنظيف سجلات قديمة مجدولًا.
- **التوافق:** Windows Vista+
- **التراجع/الإزالة:** لا رجوع بعد del
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/forfiles>

##### متغير بيئة دائم عبر .NET بدل setx

> **الفئة:** Task Automation & Scripting · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** عادي (Machine يحتاج Administrator)

يضبط متغير بيئة للمستخدم دون حد 1024 حرفًا الذي يقطع PATH بـ setx.

**الأمر:**

```powershell
[Environment]::SetEnvironmentVariable("MY_VAR","value","User")
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** تظهر القيمة في النوافذ الجديدة فقط. لا تُعدّل PATH دون نسخ قيمته أولًا.
- **أمثلة أو أوامر مرتبطة:**
  - `[Environment]::GetEnvironmentVariable("Path","User")`
- **النتيجة:** متغير دائم.
- **الفائدة:** أتمتة إعداد بيئة تطوير.
- **التوافق:** PowerShell 2+
- **التراجع/الإزالة:** [Environment]::SetEnvironmentVariable("MY_VAR",$null,"User")
- **المرجع:** <https://learn.microsoft.com/dotnet/api/system.environment.setenvironmentvariable>

---

### الجزء الثلاثون: أتمتة التحسينات (Automation Scripts)

> 🟡 **المستوى:** متوسط → متقدم
> **متطلب سابق:** الجزء الرابع (PowerShell)
> **تحذير ما قبل التنفيذ:** [ ] قرأت وفهمت كل أمر قبل تشغيله | [ ] أنشأت System Restore Point

> 💡 **الهدف:** سكربتات جاهزة تُطبّق التحسينات الآمنة بنقرة واحدة، مع سكربت Rollback للتراجع الفوري.

#### 30.1. سكربت التحسين الآمن الشامل (Safe Optimizer)

```powershell
# ============================================================
# Windows Black Book v5.0 - Safe Optimizer Script
# يُطبّق فقط التحسينات الآمنة (🟢) بدون مخاطر
# شغّله كمسؤول (Run as Administrator)
# آخر اختبار: مايو 2026 | Windows 10 (20H2+) / Windows 11 (21H2+)
# ============================================================

param([switch]$DryRun) # استخدم -DryRun للمعاينة بدون تطبيق

$ErrorActionPreference = "Continue"
$log = @()

function Apply-Tweak {
    param($Name, $ScriptBlock)
    Write-Host "⏳ $Name..." -ForegroundColor Yellow
    if (-not $DryRun) {
        try {
            & $ScriptBlock
            $script:log += "✅ $Name"
            Write-Host "✅ $Name" -ForegroundColor Green
        } catch {
            $script:log += "❌ $Name - $_"
            Write-Host "❌ $Name - $_" -ForegroundColor Red
        }
    } else {
        Write-Host "   [DryRun] سيُطبَّق: $Name" -ForegroundColor Cyan
    }
}

Write-Host "=== Windows Black Book v5.0 - Safe Optimizer ===" -ForegroundColor Cyan
Write-Host "الوضع: $(if($DryRun){'معاينة فقط'}else{'تطبيق فعلي'})" -ForegroundColor White

# 1. تنظيف الملفات المؤقتة
Apply-Tweak "تنظيف Temp Files" {
    Remove-Item "$env:TEMP\*" -Recurse -Force -ErrorAction SilentlyContinue
    Remove-Item "C:\Windows\Temp\*" -Recurse -Force -ErrorAction SilentlyContinue
}

# 2. مسح DNS Cache
Apply-Tweak "مسح DNS Cache" { Clear-DnsClientCache }

# 3. تعطيل Nagle Algorithm
Apply-Tweak "تعطيل Nagle Algorithm" {
    $regPath = "HKLM:\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters\Interfaces"
    Get-ChildItem $regPath | ForEach-Object {
        $ip = (Get-ItemProperty $_.PSPath -ErrorAction SilentlyContinue).DhcpIPAddress
        if ($ip) {
            Set-ItemProperty -Path $_.PSPath -Name "TcpAckFrequency" -Value 1 -Type DWord
            Set-ItemProperty -Path $_.PSPath -Name "TCPNoDelay" -Value 1 -Type DWord
        }
    }
}

# 4. تعطيل Widgets
Apply-Tweak "تعطيل Widgets" {
    $regPath = "HKLM:\SOFTWARE\Policies\Microsoft\Dsh"
    if (-not (Test-Path $regPath)) { New-Item -Path $regPath -Force | Out-Null }
    Set-ItemProperty -Path $regPath -Name "AllowNewsAndInterests" -Value 0 -Type DWord
}

# 5. تحسين TCP
Apply-Tweak "تحسين إعدادات TCP" {
    netsh int tcp set global autotuninglevel=normal | Out-Null
    netsh int tcp set global rss=enabled | Out-Null
    netsh int tcp set global timestamps=disabled | Out-Null
}

# 6. تعطيل Telemetry
Apply-Tweak "تقليل Telemetry" {
    Set-Service DiagTrack -StartupType Disabled -ErrorAction SilentlyContinue
    Stop-Service DiagTrack -Force -ErrorAction SilentlyContinue
}

# 7. تحسين الذاكرة الافتراضية
Apply-Tweak "تحسين Memory Management" {
    Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\Memory Management" `
        -Name "ClearPageFileAtShutdown" -Value 0 -Type DWord
    Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\Memory Management" `
        -Name "DisablePagingExecutive" -Value 1 -Type DWord
}

# تقرير نهائي
Write-Host "`n=== تقرير التحسين ===" -ForegroundColor Cyan
$log | ForEach-Object { Write-Host $_ }
Write-Host "`n✅ اكتمل. أعد تشغيل الجهاز لتطبيق جميع التغييرات." -ForegroundColor Green

# حفظ اللوج
$log | Out-File "$env:USERPROFILE\Desktop\BlackBook_Optimizer_Log.txt"
Write-Host "📄 تم حفظ اللوج على سطح المكتب" -ForegroundColor Yellow
```

**طريقة الاستخدام:**
```powershell
# معاينة فقط (بدون تطبيق):
.\SafeOptimizer.ps1 -DryRun

# تطبيق فعلي:
.\SafeOptimizer.ps1
```

#### 30.2. سكربت Rollback (التراجع عن التحسينات)

```powershell
# ============================================================
# Windows Black Book v5.0 - Rollback Script
# يُعيد الإعدادات المُعدَّلة لحالتها الافتراضية
# آخر اختبار: مايو 2026 | Windows 10 (20H2+) / Windows 11 (21H2+)
# ============================================================

Write-Host "=== Windows Black Book - Rollback ===" -ForegroundColor Red

# 1. استعادة Nagle Algorithm
$regPath = "HKLM:\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters\Interfaces"
Get-ChildItem $regPath | ForEach-Object {
    Remove-ItemProperty -Path $_.PSPath -Name "TcpAckFrequency" -ErrorAction SilentlyContinue
    Remove-ItemProperty -Path $_.PSPath -Name "TCPNoDelay" -ErrorAction SilentlyContinue
}
Write-Host "✅ تمت استعادة Nagle Algorithm"

# 2. استعادة Widgets
Remove-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Dsh" `
    -Name "AllowNewsAndInterests" -ErrorAction SilentlyContinue
Write-Host "✅ تمت استعادة Widgets"

# 3. استعادة Telemetry
Set-Service DiagTrack -StartupType Automatic -ErrorAction SilentlyContinue
Start-Service DiagTrack -ErrorAction SilentlyContinue
Write-Host "✅ تمت استعادة Telemetry"

# 4. استعادة Memory Management
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\Memory Management" `
    -Name "DisablePagingExecutive" -Value 0 -Type DWord -ErrorAction SilentlyContinue
Write-Host "✅ تمت استعادة Memory Management"

# 5. استعادة TCP
netsh int tcp set global autotuninglevel=normal | Out-Null
Write-Host "✅ تمت استعادة إعدادات TCP"

Write-Host "`n✅ اكتمل الـ Rollback. أعد تشغيل الجهاز." -ForegroundColor Green
```

#### 30.3. Task Scheduler للصيانة الدورية

```powershell
# جدولة تنظيف تلقائي أسبوعياً
$action = New-ScheduledTaskAction -Execute "PowerShell.exe" `
    -Argument "-WindowStyle Hidden -Command `"Remove-Item '$env:TEMP\*' -Recurse -Force -EA SilentlyContinue; Clear-DnsClientCache`""

$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Sunday -At "3:00AM"

$settings = New-ScheduledTaskSettingsSet `
    -RunOnlyIfIdle -IdleDuration 00:05:00 `
    -StopIfGoingOffIdle:$false

Register-ScheduledTask -TaskName "BlackBook-WeeklyCleanup" `
    -Action $action -Trigger $trigger -Settings $settings `
    -RunLevel Highest -Force

Write-Host "✅ تم جدولة التنظيف الأسبوعي (الأحد 3 صباحاً)"
```

#### 30.4. WinUtil — البديل الرسومي الشامل

> 💡 **WinUtil** أداة مجتمعية مفتوحة المصدر تجمع مئات التحسينات في واجهة رسومية.
> **المطوّر:** Chris Titus Tech
> **الرابط:** https://github.com/ChrisTitusTech/winutil

```powershell
# تشغيل WinUtil مباشرة (يتطلب اتصالاً بالإنترنت)
irm "https://christitus.com/win" | iex
```

> ⚠️ **تحذير:** راجع ما تُفعّله كل خيار قبل التطبيق. الأداة قوية جداً وبعض خياراتها تعديلات عميقة.

---

## المسار 3: الأداء والعتاد

> المعالج والذاكرة والرسوميات والأقراص والحرارة والصوت

### الجزء الخامس: تحسين الأداء الشامل

> 🟡 **المستوى:** متوسط → متقدم
> **متطلب سابق:** الجزء الرابع
> **تحذير ما قبل التنفيذ:** [ ] قمت بقياس الأداء الأساسي | [ ] فهمت التعارضات المحتملة (راجع الجزء 25)

> 💡 **ملاحظة:** الإعدادات الأساسية لبدء التشغيل وتطبيقات الخلفية مُغطاة في الجزء التمهيدي (ت.1). هذا الجزء يتناول أدوات وتقنيات متقدمة تبني على تلك الأساسيات، بالإضافة إلى إعدادات GPU والمتصفحات.

#### 5.1. إدارة بدء التشغيل بأدوات Sysinternals (المستوى المتقدم)

> 🟡 **لماذا Autoruns وليس Task Manager؟**
> Task Manager يُظهر فقط مفتاح `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` في الريجستري. أداة **Autoruns** تكشف عن **كل** نقطة إقلاع في النظام: Scheduled Tasks، Browser Extensions، Drivers، Codecs، وأكثر من 20 موقع آخر.

**الأداة:** Autoruns (من Sysinternals — مجانية من Microsoft)
**الرابط:** https://learn.microsoft.com/en-us/sysinternals/downloads/autoruns

**كيفية الاستخدام:**
1. شغّل Autoruns كمسؤول (Admin)
2. انتقل لتبويب **Everything** للرؤية الشاملة
3. العناصر **باللون الأصفر:** الملف المرتبط مفقود (أمان إزالته عالٍ)
4. العناصر **باللون الوردي:** غير موقعة رقمياً (راجعها بعناية)
5. اضغط بزر الماوس الأيمن على أي عنصر → **Submit to VirusTotal** للتحقق الفوري

**التبويبات المهمة للمراجعة:**

| التبويب | ما يُظهره | الأهمية |
|---------|----------|---------|
| **Logon** | برامج بدء التشغيل الكلاسيكية | ⭐⭐⭐⭐⭐ |
| **Scheduled Tasks** | المهام المجدولة المخفية | ⭐⭐⭐⭐⭐ |
| **Services** | الخدمات غير الموقعة | ⭐⭐⭐⭐ |
| **Drivers** | التعريفات في مرحلة الإقلاع | ⭐⭐⭐ |
| **Browser Extensions** | إضافات المتصفح | ⭐⭐⭐ |

> 💡 **تصفية التشخيص:** Options → Scan Options → Check VirusTotal.com للفحص الجماعي التلقائي.

#### 5.2. تقليل بيانات التشخيص المتقدم (Diagnostic Data)

> 🟡 **الآلية:** Windows يُرسل بيانات استخدام وأعطال إلى خوادم Microsoft بصورة دورية. تقليلها يُوفر حزمة شبكة صغيرة ويُقلل أنشطة الخلفية، لكن لا يوجد قياس ملموس لتأثيرها على الأداء المحلي.

**المستوى الأساسي:**
```
Settings → Privacy & security → Diagnostics & feedback
→ أوقف: "Send optional diagnostic data"
```

**المستوى المتقدم عبر PowerShell:**
```powershell
# ضبط مستوى التشخيص على الحد الأدنى (Security فقط)
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\DataCollection" `
    -Name "AllowTelemetry" -Value 0 -Type DWord

# إيقاف خدمة جمع البيانات
Stop-Service DiagTrack -Force
Set-Service DiagTrack -StartupType Disabled
```

> ⚠️ **ملاحظة:** الإعداد `0` (Security) متاح فقط في Windows Enterprise. في Home/Pro، الحد الأدنى هو `1` (Basic) وسيتجاهل النظام القيمة `0`.
> 📚 **مرجع:** [Microsoft - Diagnostic Data](https://learn.microsoft.com/en-us/windows/privacy/configure-windows-diagnostic-data-in-your-organization)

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

#### 5.4. إعدادات الطاقة المتقدمة

**تفعيل خطة Ultimate Performance (مخفية):**
```cmd
powercfg -duplicatescheme e9a42b02-d5df-448d-aa00-03f14749eb61
```

**التحقق من أوضاع النوم:**
```cmd
powercfg /a
```

> 🟡 **إذا ظهر S0 (Modern Standby) فقط:**
> هذا يعني أن الجهاز لا يدعم النوم الحقيقي (S3). للأجهزة المحمولة، قد يسبب استنزاف البطارية.
> 📚 **مرجع:** [Microsoft - Powercfg](https://learn.microsoft.com/en-us/windows-hardware/design/component-guidelines/powercfg-command-options)

#### 5.5. إدارة الذاكرة الاحتياطية (Standby Memory)

> ⚠️ **المشكلة:** Windows يحتفظ بذاكرة غير مستخدمة كـ "Standby" ولا يحررها بسرعة.

**الحل:** استخدم أداة **ISLC (Intelligent Standby List Cleaner)**
- **الإعداد:** Free memory is lower than [نصف RAM] → Purge Standby List
- **مثال:** إذا كان لديك 16GB، اجعل القيمة 8192

#### 5.6. إدارة Core Parking

> ⚠️ **تحذير:** يزيد من استهلاك الطاقة والحرارة. غير موصى به للأجهزة المحمولة.

**الطريقة الأولى:** غيّر خطة الطاقة إلى **High Performance**

**الطريقة الثانية:** استخدم **ParkControl** أو عدّل الريجستري:
```
المسار: HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Power\PowerSettings\54533251-82be-4824-96c1-47b60b740d00\0cc5b647-c1df-4637-891a-dec35c318583
القيمة: Attributes = 0 (لإظهار الخيار في Power Options)
```

> 📚 **مرجع:** [Microsoft - Core Parking](https://learn.microsoft.com/en-us/windows-server/administration/performance-tuning/hardware/power/power-performance-tuning)

#### 5.7. تقليل زمن المقاطعة (MSI Mode)

> 🟡 **الفائدة:** يقلل تأخير الاتصال بين GPU والمعالج.

**الأداة المطلوبة:** MSI Mode Utility v3 (شغّل كمسؤول)

**الخطوات:**
1. ابحث عن كرت الشاشة (NVIDIA/AMD)
2. ضع علامة صح على صندوق **MSI**
3. اضبط **Interrupt Priority** على **High**
4. اضغط Apply وأعد التشغيل

> 🔴 **لا تفعل هذا لكرت الصوت أو USB Controllers!**
> 📚 **مرجع:** [Microsoft - Message Signaled Interrupts](https://learn.microsoft.com/en-us/windows-hardware/drivers/kernel/introduction-to-message-signaled-interrupts)

#### 5.8. ضغط الذاكرة (Memory Compression)

**التحقق من الحالة:**
```powershell
Get-MMAgent | Select MemoryCompression
```

**للتعطيل (⚠️ فقط إذا كان RAM ≥ 16GB):**
```powershell
Disable-MMAgent -mc
```

**لإعادة التفعيل:**
```powershell
Enable-MMAgent -mc
```

> 📚 **مرجع:** [Microsoft - Memory Compression](https://learn.microsoft.com/en-us/windows-hardware/drivers/kernel/memory-compression)

> 📌 **انتقال:** الأقسام من 5.1 إلى 5.8 تناولت تحسينات داخل نواة Windows وإدارة الموارد. الأقسام التالية (5.9 وما بعدها) تتناول إعدادات برامج خارجية (GPU، متصفحات) وضبط مؤقتات النظام — وهي تُكمّل التحسينات السابقة وتُضاعف تأثيرها، لكنها تعمل خارج نطاق النواة مباشرة.

#### 5.9. ضبط إعدادات بطاقة الرسوميات (NVIDIA/AMD)

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** يتيح لك التحكم في كيفية إدارة GPU للطاقة والجودة، مما يُؤثر مباشرةً على الأداء في الألعاب والتطبيقات الثقيلة.

##### لـ NVIDIA

**المسار:**
```
انقر بزر الماوس الأيمن على سطح المكتب ← NVIDIA Control Panel
← Manage 3D Settings ← Global Settings
```

| الإعداد | القيمة الموصى بها | السبب |
|---------|-------------------|-------|
| Power Management Mode | Prefer Maximum Performance | يمنع GPU من خفض تردداته في أوقات الخمول |
| Texture Filtering - Quality | High Performance | يُفضّل السرعة على جودة الفلاتر |
| Vertical Sync | Off (للألعاب) | يُلغي تأخير الانتظار بين الإطارات |
| Low Latency Mode | On | يُقلل وقت الاستجابة بين الإدخال والعرض |
| Threaded Optimization | On | يُفعّل معالجة متعددة المسارات |
| **Shader Cache Size** | **Unlimited** | **[2026]** يمنع إعادة تجميع Shaders ويُحسّن أوقات التحميل |
| **Maximum Pre-rendered Frames** | **1** | **[2026]** يُقلّل input lag بشكل ملموس في الألعاب التنافسية |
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

##### لـ AMD

**المسار:**
```
انقر بزر الماوس الأيمن على سطح المكتب ← AMD Radeon Software
← Gaming ← Global Graphics
```

| الإعداد | القيمة الموصى بها |
|---------|-----------------|
| Graphics Profile | eSports أو Performance |
| Radeon Anti-Lag | Enabled |
| Radeon Boost | Enabled |
| Radeon Chill | Disabled (قد يُقيّد الأداء) |
| Wait for Vertical Refresh | Disabled (للألعاب) |
| **Surface Format Optimization** | **Enabled** | **[2026]** يُحسّن كفاءة معالجة textures |
| **Power Efficiency** | **Off** | **[2026]** يمنع خفض الأداء لتوفير الطاقة |

> 💡 **FreeSync/HDMI 2.1 [2026]:** إذا كانت شاشتك تدعم FreeSync Premium، فعّله من `Radeon Software ← Display ← AMD FreeSync: Enabled`

> 📚 **مرجع:** [NVIDIA Control Panel Guide](https://www.nvidia.com/en-us/drivers/nvcp-help/) | [AMD Radeon Software](https://www.amd.com/en/technologies/software)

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
#### 5.11. Timer Resolution المخفي

> 🟡 **مستوى الأمان:** متوسط.
> **الآلية:** Windows يستخدم مؤقتاً (Timer) لجدولة العمليات، الدقة الافتراضية 15.6ms وهذه القيمة العالية تعني أن Windows قد يتأخر حتى 15ms قبل تنفيذ أي مهمة.

**التأثير الحقيقي:**
- في الألعاب: frames غير منتظمة وتأخر في الاستجابة
- في الصوت: تشويش خفي
- في الشبكة: تأخير إضافي

**كيف تُقلّل Timer Resolution إلى 0.5ms:**

افتح PowerShell كمسؤول:

```powershell
# التحقق من القيمة الحالية
Get-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\kernel" -Name "GlobalTimerResolutionRequests"
```

أو استخدم أمر CMD كمسؤول:

```cmd
bcdedit /set useplatformclock true
bcdedit /set useplatformtick yes
bcdedit /set disabledynamictick yes
```

> ⚠️ **تحذير:** أعد التشغيل لتطبيق التغيير.

#### 5.12. HPET (High Precision Event Timer)

> 🟡 **مستوى الأمان:** متوسط.
> **الآلية:** مؤقت دقيق على المعالج، لكن المثير للجدال أنه يضر الأداء في الألعاب على معظم الأجهزة الحديثة.

**تعطيله عبر CMD كمسؤول:**

```cmd
bcdedit /deletevalue useplatformclock
```

**أو تعطيله من BIOS:**

```
BIOS ← Advanced ← HPET Mode ← Disabled
```

> ⚠️ **تحذير:** اختبر الفرق بنفسك، بعض الأجهزة تتحسن وبعضها لا يتأثر.

#### 5.13. تعطيل CPU Parking - الطريقة المتقدمة

> 🟡 **مستوى الأمان:** متوسط.
> **الآلية:** Windows يُوقف نوى المعالج الفارغة تماماً لتوفير الطاقة، وعندما تحتاجها فجأة يستغرق إيقاظها وقتاً يسبب تأخيرات خفية محسوسة في الألعاب والبرامج الثقيلة.

**كيف تتحقق أن نوى معالجك مُوقفة:**

```
Win + R ← perfmon /res
```

ثم راقب "CPU" - إذا رأيت بعض النوى عند صفر دائماً، فهي مُوقفة.

**الحل عبر Registry:**

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Power\PowerSettings
54533251-82be-4824-96c1-47b60b740d00\cc5b647-c1df-4637-891a-dec35c318583
```

ابحث عن `ValueMax` وغيّره إلى `0`.

**الحل الأسهل عبر PowerShell كمسؤول:**

```powershell
powercfg -setacvalueindex scheme_current sub_processor CPMINCORES 100
powercfg -setactive scheme_current
```

> ⚠️ **تحذير:** لا تفعل هذا على لابتوب يعمل بالبطارية.

#### 5.14. GPU Priority المخفي

> 🟡 **مستوى الأمان:** متوسط.
> **الآلية:** يمكنك إخبار Windows بإعطاء أولوية قصوى لبطاقة الرسوميات عند تشغيل الألعاب.

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Multimedia\SystemProfile\Tasks\Games
```

عدّل هذه القيم:

| القيمة | البيانات الافتراضية | البيانات المحسّنة |
|--------|-------------------|-----------------|
| GPU Priority | 8 | 8 (الحد الأقصى) |
| Priority | 2 | 6 |
| Scheduling Category | Medium | High |
| SFIO Priority | Normal | High |

> 💡 **نصيحة:** هذه الإعدادات تُطبق تلقائياً عند تشغيل الألعاب دون التأثير على الأداء العام.

#### 5.15. تعطيل MPO (Multiplane Overlay)

> 🟡 **مستوى الأمان:** متوسط.
> **الآلية:** ميزة في Windows تسمح لـ GPU بعرض طبقات متعددة بشكل منفصل، لكنها تسبب مشاكل خفية في بعض الأحيان: تمزق الصورة، تجميد مفاجئ، crash.

**تعطيله:**

```
HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\Dwm
```

أنشئ DWORD: `OverlayTestMode = 5`

> ⚠️ **تحذير:** مفيد إذا كنت تعاني من تمزق الصورة أو crashes غير مفسّرة. في Windows 11 24H2+ يُنصح بتجربة `OverlayMinFPS=0` كبديل. [^26^]


#### أوامر CLI إضافية مُدمجة من الموسوعة



##### powercfg /energy — تقرير كفاءة الطاقة

> **الفئة:** System Diagnostics · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يراقب النظام 60 ثانية ويولّد تقرير HTML عن مشاكل الطاقة والمؤقتات.

**الأمر:**

```bat
powercfg /energy /output "%USERPROFILE%\energy.html"
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** أغلق البرامج الثقيلة أثناء الفحص لنتيجة دقيقة.
- **أمثلة أو أوامر مرتبطة:**
  - `powercfg /batteryreport`
  - `powercfg /sleepstudy`
  - `powercfg /requests`
- **النتيجة:** ملف HTML يسرد الأخطاء والتحذيرات.
- **الفائدة:** استنزاف البطارية وإيقاظ الجهاز دون سبب.
- **التوافق:** Windows 7+ (sleepstudy: 10+)
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/powercfg>

##### Get-CimInstance — حالة الذاكرة

> **الفئة:** CPU & RAM Management · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يقرأ الذاكرة الحرة والكلية من CIM (بديل wmic المهجور).

**الأمر:**

```powershell
Get-CimInstance Win32_OperatingSystem | Select TotalVisibleMemorySize,FreePhysicalMemory
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** القيم بالكيلوبايت.
- **أمثلة أو أوامر مرتبطة:**
  - `Get-CimInstance Win32_Processor | Select Name,NumberOfCores,LoadPercentage`
  - `Get-CimInstance Win32_PhysicalMemory | Select Capacity,Speed,Manufacturer`
- **النتيجة:** كائنات بقيم الذاكرة.
- **الفائدة:** استبدال wmic الذي أُزيل من Windows 11 الحديثة.
- **التوافق:** PowerShell 3+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/cimcmdlets/get-ciminstance>

##### compact /compactos — ضغط النظام

> **الفئة:** System Optimization & Performance · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** Administrator

يضغط ملفات Windows لتحرير عدة جيجابايتات.

**الأمر:**

```bat
compact /compactos:query
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** query للاستعلام فقط. always للتفعيل.
- **أمثلة أو أوامر مرتبطة:**
  - `compact /compactos:always`
  - `compact /compactos:never`
- **النتيجة:** يعرض الحالة أو يضغط/يفك الضغط.
- **الفائدة:** مساحة على أقراص صغيرة.
- **التوافق:** Windows 10+
- **التراجع/الإزالة:** compact /compactos:never
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/compact>

---

### الجزء السادس: تعديلات الريجستري المتقدمة

> 🔴 **المستوى:** متقدم
> **متطلب سابق:** الجزء الخامس
> **تحذير ما قبل التنفيذ:** [ ] أنشأت نسخة احتياطية من الريجستري | [ ] أعرف كيف أستعيدها | [ ] قرأت الجزء 25 (التعارضات)

> 🔴 **تحذير:** قبل أي تعديل، أنشئ نسخة احتياطية:
> ```cmd
> reg export "HKLM\..." "C:\backup.reg"
> ```

#### 6.1. استعادة قائمة النقر الأيمن الكلاسيكية (Windows 11)

**التفعيل:**
```cmd
reg add "HKCU\Software\Classes\CLSID\{86ca1aa0-34aa-4e8b-a509-50c905bae2a2}\InprocServer32" /f /ve
```

**التراجع:**
```cmd
reg delete "HKCU\Software\Classes\CLSID\{86ca1aa0-34aa-4e8b-a509-50c905bae2a2}" /f
```

> 💡 **التأثير:** تظهر القائمة الكاملة فورًا عند النقر الأيمن. يتطلب إعادة تشغيل Explorer.

#### 6.2. تسريع استجابة القوائم

> **الآلية:** Windows يُضيف تأخيراً مقصوداً قبل عرض القوائم المنسدلة لمنع الفتح العرضي عند تمرير المؤشر. تقليل هذا التأخير يجعل القوائم تستجيب فورياً لنقرات الماوس، مما يُحسس المستخدم بسرعة الواجهة حتى لو لم يتغير أداء المعالج فعلياً.

```
المسار: HKEY_CURRENT_USER\Control Panel\Desktop
القيمة: MenuShowDelay
الافتراضي: 400
الموصى به: 50-100 (0 للسرعة القصوى لكن قد يسبب فتحًا بالخطأ)
```

#### 6.3. رسائل الحالة التفصيلية

> **الآلية:** في الوضع الافتراضي، يُخفي Windows رسائل الحالة أثناء بدء التشغيل والإغلاق (مثل "Starting services" أو "Configuring updates") لإعطاء مظهر أكثر سلاسة. تفعيل هذا المفتاح يُظهر هذه الرسائل، مما يُساعد في تشخيص بطء الإقلاع وتحديد الخدمات أو البرامج التي تُسبّب التأخير.

```
المسار: HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System
القيمة: VerboseStatus (DWORD 32-bit)
البيانات: 1
```

#### 6.4. تجاوز متطلبات TPM 2.0 (للتثبيت على أجهزة قديمة)

> ⚠️ **تحذير:** هذا يقلل من أمان النظام. استخدمه فقط للاختبار.

أثناء التثبيت، اضغط `Shift+F10` لفتح CMD ثم `regedit`:
```
المسار: HKEY_LOCAL_MACHINE\SYSTEM\Setup
إجراء: أنشئ مفتاح LabConfig
القيم المطلوبة (DWORD 32-bit = 1):
  - BypassTPMCheck
  - BypassSecureBootCheck
  - BypassRAMCheck
  - BypassCPUCheck
```

> 📚 **مرجع:** [Microsoft - Windows 11 Requirements](https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements)

#### 6.5. تعطيل شاشة القفل نهائيًا

```
المسار: HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\Personalization
القيمة: NoLockScreen (DWORD)
البيانات: 1
```

#### 6.6. تسريع إغلاق الخدمات

> **الآلية:** عند الإغلاق، يمنح Windows كل خدمة فترة انتظار قبل إنهائها قسراً. القيمة الافتراضية (5000ms) مُصممة للخوادم التي تحتاج وقتاً لإتمام العمليات. على أجهزة سطح المكتب العادية، تقليلها إلى 2000ms يُسرّع الإغلاق دون خطر فعلي، طالما لا تعمل قواعد بيانات أو خوادم حقيقية على الجهاز.

```
المسار: HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control
القيمة: WaitToKillServiceTimeout
الافتراضي: 5000 (5 ثوانٍ)
الموصى به: 2000 (2 ثانية)
```

> 🔴 **لا تجعلها أقل من 2000!** قد لا تلحق البرامج بحفظ بياناتها.

#### 6.7. تسريع الشبكة (Network Throttling)

> **الآلية:** هذا المفتاح يُخبر Windows بعدد الحزم الشبكية (packets) التي يُرسلها في كل دورة معالجة ضمن نظام الوسائط المتعددة (Multimedia Scheduler). الافتراضي (10) موجود لمنع الشبكة من إغراق المعالج أثناء تشغيل الصوت والفيديو. تغييره إلى `ffffffff` يُزيل هذا الحد.

> ⚠️ **تنبيه الفاعلية:** اختبارات متعددة أجراها مجتمع تحسين Windows تُشير إلى أن هذا التعديل **لا يُحدث فرقاً ملموساً** في Windows 10 21H1+ وWindows 11، لأن المُجدوّل الحديث يتجاوز هذا القيد تلقائياً. نُدرجه للتوثيق وللأجهزة التي تعمل بإصدارات أقدم.

```
المسار: HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Multimedia\SystemProfile
القيمة: NetworkThrottlingIndex
الافتراضي: 10 (محدود)
الموصى به: ffffffff (Hex - غير محدود)
```

#### 10.2. ضبط الريجستري لتسريع لوحة المفاتيح

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** يتحكم في سرعة تكرار الضغط على المفتاح (Repeat Rate) والتأخير قبل بدء التكرار (Repeat Delay). مفيد للكتابة السريعة والألعاب.

```
المسار: HKEY_CURRENT_USER\Control Panel\Keyboard
```

| القيمة | الافتراضي | الموصى به | التأثير |
|--------|----------|----------|---------|
| KeyboardDelay | 1 | 0 | بدون تأخير قبل تكرار الحرف |
| KeyboardSpeed | 31 | 31 | أقصى سرعة تكرار (القيمة القصوى) |

> 💡 **البديل بدون Registry:** Control Panel → Keyboard يتيح ضبط نفس القيم عبر واجهة رسومية.
> 📚 **مرجع:** [Microsoft - Keyboard Registry Settings](https://learn.microsoft.com/en-us/windows/win32/inputdev/about-keyboard-input)

#### 10.4. تحسين خوارزمية جدولة المعالج (Win32PrioritySeparation)

> 🟡 **مستوى الأمان:** متوسط.
> **الآلية:** يُحدد كيف يوزّع Windows وقت المعالج بين التطبيقات الأمامية (التي تتفاعل معها) والخدمات الخلفية.

```
المسار: HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\PriorityControl
```

| القيمة (Hex) | الوضع | الاستخدام الأمثل |
|-------------|-------|----------------|
| 26 | أفضل لسطح المكتب والألعاب | يُفضّل البرامج النشطة على الخدمات الخلفية |
| 24 | توازن | الافتراضي — مناسب للاستخدام العام |
| 28 | أفضل للخوادم | يُفضّل الخدمات الخلفية |

> ⚠️ **تحذير:** هذا التعديل يؤثر على استجابة النظام ككل. اختبره لمدة يومين قبل الحكم. إذا لاحظت بطئاً في الخدمات الخلفية (مثل التحميلات)، ارجع إلى 24.
> 📚 **مرجع:** [Microsoft - PriorityControl](https://learn.microsoft.com/en-us/windows/win32/procthread/scheduling-priorities)
#### 6.10. تسريع تفريغ الذاكرة عند الإغلاق

> 🟡 **مستوى الأمان:** متوسط.
> **الآلية:** عند إغلاق برنامج، Windows لا يُفرّغ ذاكرته فوراً بل ينتظر حتى يحتاج تلك الذاكرة لبرنامج آخر. هذا يسبب تراكماً خفياً.

```
المسار: HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Session Manager\Memory Management
```

أنشئ أو عدّل هذه القيم:

| القيمة | النوع | البيانات | التأثير |
|--------|------|----------|---------|
| ClearPageFileAtShutdown | DWORD | 1 | تنظيف ذاكرة الصفحة عند الإغلاق |
| DisablePagingExecutive | DWORD | 1 | إبقاء kernel في RAM دائماً |
| LargeSystemCache | DWORD | 0 | تحسين استجابة التطبيقات |

> ⚠️ **ملاحظة:** ClearPageFileAtShutdown يُطيل وقت الإغلاق قليلاً لكنه أكثر أماناً وأداءً عند الإقلاع التالي.

> 📏 **لقياس الأثر الكلي للجزء السادس:**
> قبل تطبيق تعديلات الريجستري، سجّل الأرقام التالية:
> ```cmd
> :: قياس وقت استجابة القوائم (قبل تعديل MenuShowDelay)
> :: لا يوجد أمر مباشر — استخدم مؤقتاً يدوياً أو أداة UI Latency Checker
>
> :: قياس وقت الإغلاق
> Measure-Command { Stop-Computer -Force } | Select-Object TotalSeconds
>
> :: قياس أداء الذاكرة (قبل/بعد تعديل Memory Management)
> Get-Counter "\Memory\Available MBytes"
> Get-Counter "\Memory\Pages/sec"
>
> :: مقارنة سرعة جدولة المعالج (Win32PrioritySeparation)
> Get-ItemProperty "HKLM:\SYSTEM\CurrentControlSet\Control\PriorityControl" -Name Win32PrioritySeparation
> ```
> قارن نفس الأرقام بعد التطبيق وإعادة التشغيل لتحديد التأثير الفعلي.

### الجزء الحادي عشر: إدارة التعريفات

> 🟡 **المستوى:** متقدم
> **متطلب سابق:** الجزء العاشر
> **تحذير ما قبل التنفيذ:** [ ] أخذت نسخة من التعريفات الحالية | [ ] لدي تعريفات احتياطية

#### 11.1. تجاوز Driver Signature Enforcement

> 🔴 **تحذير:** يفتح الباب للبرمجيات الخبيثة. استخدمه فقط للتعريفات الموثوقة.

**الطريقة المؤقتة (لجلسة واحدة):**
1. اضغط Shift أثناء Restart
2. Troubleshoot → Advanced options → Startup Settings → Restart
3. اضغط F7 (Disable driver signature enforcement)

**الطريقة الدائمة (Test Mode):**
```cmd
bcdedit /set testsigning on
bcdedit /set nointegritychecks on
```
> ⚠️ سيظهر علامة مائية على سطح المكتب.
> 📚 **مرجع:** [Microsoft - Driver Signing](https://learn.microsoft.com/en-us/windows-hardware/drivers/install/the-testsigning-boot-configuration-option)

#### 11.2. تعديل ملفات INF يدويًا

> 🟡 **للمتقدمين فقط**

**الخطوات:**
1. حمّل التعريف (ZIP وليس EXE) وافك الضغط
2. اذهب إلى Device Manager → [الجهاز] → Properties → Details → Hardware Ids
3. انسخ السطر الأول (مثال: `PCI\VEN_8086&DEV_5917`)
4. ابحث في ملف `.inf` عن قسم `[Intel.Mfg.NTamd64]`
5. أضف سطرًا جديدًا يحتوي على Hardware ID الخاص بك
6. ثبّت التعريف يدويًا عبر "Have Disk"

#### 11.3. نسخ التعريفات الحالية

```cmd
dism /online /export-driver /destination:"D:\MyDriversBackup"
```
> 💡 **استبدل** `D:\MyDriversBackup` بالمسار المناسب.
> 📚 **مرجع:** [Microsoft - DISM Export-Driver](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/export-or-add-drivers)


#### أوامر CLI إضافية مُدمجة من الموسوعة



##### pnputil — الأجهزة ذات المشاكل

> **الفئة:** Hardware & Driver Management · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يسرد الأجهزة التي بها خطأ ويصدّر حزم التعريفات.

**الأمر:**

```bat
pnputil /enum-devices /problem
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** تصدير: pnputil /export-driver * D:\Drivers
- **أمثلة أو أوامر مرتبطة:**
  - `pnputil /export-driver * D:\Drivers`
  - `pnputil /enum-drivers`
- **النتيجة:** قائمة أجهزة بكود المشكلة.
- **الفائدة:** نسخة احتياطية للتعريفات قبل إعادة تثبيت Windows.
- **التوافق:** Windows 10 2004+ (/enum-devices)
- **التراجع/الإزالة:** غير مطلوب للقراءة
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/pnputil>

##### Get-StorageReliabilityCounter — صحة الأقراص

> **الفئة:** Hardware & Driver Management · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يقرأ حرارة القرص وساعات التشغيل وأخطاء القراءة/الكتابة.

**الأمر:**

```powershell
Get-PhysicalDisk | Get-StorageReliabilityCounter | Select DeviceId,Temperature,Wear,PowerOnHours,ReadErrorsTotal
```

- **المتطلبات:** قرص يدعم التقارير
- **طريقة الاستخدام:** قيم قد تكون فارغة حسب المتحكم.
- **أمثلة أو أوامر مرتبطة:**
  - `Get-PhysicalDisk | Select FriendlyName,MediaType,HealthStatus`
- **النتيجة:** مؤشرات صحة الأقراص.
- **الفائدة:** توقّع فشل SSD/HDD.
- **التوافق:** Windows 8+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/storage/get-physicaldisk>

##### driverquery /si — تعريفات غير موقّعة

> **الفئة:** Hardware & Driver Management · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يعرض حالة توقيع كل تعريف؛ التعريف غير الموقّع سبب شائع لعدم الاستقرار أو اختراق.

**الأمر:**

```bat
driverquery /si /fo csv
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** ابحث عن FALSE في عمود IsSigned.
- **أمثلة أو أوامر مرتبطة:**
  - `driverquery /v /fo csv > drivers.csv`
- **النتيجة:** قائمة التعريفات وتوقيعها.
- **الفائدة:** فحص تعريفات مشبوهة بعد انهيار أو شاشة زرقاء.
- **التوافق:** Windows XP+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/driverquery>

##### DISM /Get-Drivers — تعريفات خارجية وتصديرها

> **الفئة:** Hardware & Driver Management · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يسرد تعريفات طرف ثالث المثبّتة ويصدّرها لمجلد.

**الأمر:**

```bat
DISM /Online /Get-Drivers /Format:Table
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** التصدير: DISM /Online /Export-Driver /Destination:D:\Drivers
- **أمثلة أو أوامر مرتبطة:**
  - `DISM /Online /Export-Driver /Destination:D:\Drivers`
- **النتيجة:** جدول بالتعريفات.
- **الفائدة:** حفظ التعريفات قبل إعادة تثبيت Windows.
- **التوافق:** Windows 8+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/windows-hardware/manufacture/desktop/dism-driver-servicing-command-line-options>

##### pnputil /disable-device — تعطيل جهاز من الطرفية

> **الفئة:** Hardware & Driver Management · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** Administrator

يعطّل جهازًا أو يفعّله بمعرّفه دون مدير الأجهزة.

**الأمر:**

```bat
pnputil /disable-device /instanceid "<InstanceId>"
```

- **المتطلبات:** InstanceId من Get-PnpDevice
- **طريقة الاستخدام:** التفعيل: pnputil /enable-device /instanceid "<InstanceId>"
- **أمثلة أو أوامر مرتبطة:**
  - `pnputil /restart-device /instanceid "<InstanceId>"`
- **النتيجة:** يتوقف الجهاز.
- **الفائدة:** إعادة تشغيل كرت شبكة أو USB في سكربت.
- **التوافق:** Windows 10 2004+
- **التراجع/الإزالة:** pnputil /enable-device /instanceid "<InstanceId>"
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/pnputil>

---

### الجزء السادس عشر: إدارة الأقراص المتقدمة

> 🟡 **المستوى:** متقدم
> **متطلب سابق:** الجزء الخامس عشر
> **تحذير ما قبل التنفيذ:** [ ] أخذت نسخة احتياطية كاملة | [ ] أعرف حجم ونوع أقراصي

#### 16.1. Diskpart — الأمر الشامل

> 🔴 **تحذير:** Diskpart لا يطلب تأكيداً على كثير من الأوامر. خطأ واحد قد يمحو قسماً بالكامل.

**فتح Diskpart:**
```cmd
diskpart
```

**أوامر أساسية:**
```
list disk          → عرض جميع الأقراص
select disk 1      → اختيار القرص رقم 1
list partition     → عرض أقسام القرص المختار
select partition 2 → اختيار القسم
detail disk        → تفاصيل القرص المختار
```

**تحويل قرص من MBR إلى GPT (بدون فقدان بيانات):**
```cmd
# من PowerShell (الطريقة الآمنة)
mbr2gpt /convert /disk:0 /allowfullos
```
> ⚠️ يشترط أن يكون القرص Windows Boot Drive وأن النظام يعمل بـ UEFI.

**تهيئة قرص جديد بالكامل:**
```
diskpart
list disk
select disk 1
clean
convert gpt
create partition primary
format fs=ntfs quick label="Data"
assign letter=D
exit
```

> 📚 **مرجع:** [Microsoft - Diskpart](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/diskpart)

#### 16.2. الفرق بين MBR و GPT

| الخاصية | MBR (القديم) | GPT (الحديث) |
|---------|-------------|-------------|
| الحجم الأقصى للقرص | 2 TB | 18 EB (عملياً لا حد) |
| عدد الأقسام | 4 أقسام أساسية | 128 قسماً |
| نظام الإقلاع | BIOS Legacy | UEFI |
| الحماية | لا توجد | CRC32 checksum |
| التوافق | جميع الأجهزة | أجهزة 2012+ |

> 💡 **القاعدة:** إذا كان جهازك يدعم UEFI (أي جهاز بعد 2012)، استخدم GPT دائماً.

#### 16.3. Storage Spaces (RAID بدون كروت إضافية)

**المسار:** Control Panel → Storage Spaces → Create a new pool and storage space

| النوع | الوصف | الحماية |
|-------|-------|---------|
| Simple | دمج الأقراص كقرص واحد (JBOD) | ❌ لا يوجد |
| Mirror (Two-way) | نسخة مطابقة على قرصين | ✅ قرص واحد |
| Mirror (Three-way) | نسخة مطابقة على 3 أقراص | ✅ قرصان |
| Parity | مزيج من الأداء والحماية | ✅ قرص واحد |

> 💡 **للنسخ الاحتياطي المنزلي:** Two-way Mirror يحمي بياناتك إذا مات أحد الأقراص.
> 📚 **مرجع:** [Microsoft - Storage Spaces](https://learn.microsoft.com/en-us/windows-server/storage/storage-spaces/overview)

#### 16.4. تحسين أداء SSD

**تعطيل Prefetch وSuperFetch (مع SSD فقط):**
```
الخدمة: SysMain → Disabled
```

**التحقق من تفعيل TRIM:**
```cmd
fsutil behavior query DisableDeleteNotify
```
> `0` = TRIM مفعّل (جيد) | `1` = TRIM معطّل (اضبطه: `fsutil behavior set DisableDeleteNotify 0`)

**التحقق من وضع AHCI (مهم للأداء):**
```
Device Manager → IDE ATA/ATAPI controllers
يجب أن يظهر: "Standard SATA AHCI Controller" وليس "IDE"
```

> 📚 **مرجع:** [Microsoft - SSD Optimization](https://learn.microsoft.com/en-us/windows-hardware/drivers/storage/nvme-features-supported-by-storNVMe)

#### 16.5. NTFSMemoryUsage الخفي

> 🟡 **مستوى الأمان:** متوسط.
> **الآلية:** يمنح NTFS ذاكرة أكبر للتخزين المؤقت، مما يُحسّن أداء نظام الملفات عند فتح وإغلاق ملفات متعددة.

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\FileSystem
```

| القيمة | النوع | البيانات | التأثير |
|--------|------|----------|---------|
| NtfsMemoryUsage | DWORD | 2 | يمنح NTFS ذاكرة أكبر للتخزين المؤقت |
| NtfsDisable8dot3NameCreation | DWORD | 1 | تعطيل أسماء DOS القصيرة |
| NtfsDisableLastAccessUpdate | DWORD | 1 | تعطيل تحديث وقت الوصول |

> ⚠️ **ملاحظة:** NtfsMemoryUsage=2 مفيد فقط إذا كان النظام يفتح ويغلق ملفات كثيرة في نفس المجموعة. [^23^]

#### 16.6. WriteCache Policy للـ SSD

> 🟡 **مستوى الأمان:** متوسط.
> **الآلية:** Windows يملك وضع كتابة محافظ للحماية من فقدان البيانات عند انقطاع الكهرباء، لكنه يُبطئ الكتابة على SSD.

**المسار:**

```
Device Manager ← Disk Drives ← انقر يمين على SSD ← Properties
← Policies ← Better Performance ← ✔ Enable write caching
```

> ⚠️ **تحذير:** إذا انقطعت الكهرباء فجأة قد تفقد بيانات غير محفوظة. على اللابتوب مع البطارية هذا أأمن منه على الكمبيوتر المكتبي.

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

#### 16.8. تعطيل 8.3 Filename

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** Windows يُنشئ اسم ملف قصير إضافي لكل ملف (موروث من DOS) لا يحتاجه أحد في 2026، لكنه يستهلك وقت المعالجة مع كل عملية قراءة/كتابة.

**التحقق من الحالة:**

```cmd
fsutil behavior query disable8dot3
```

- `0` = مفعّل (يُبطئ النظام)
- `1` = معطّل (أفضل)

**تعطيله:**

```cmd
fsutil behavior set disable8dot3 1
```

**تطبيقه على كل الأقراص:**

```cmd
fsutil behavior set disable8dot3 C: 1
fsutil behavior set disable8dot3 D: 1
```

> ✅ **آمن** - التراجع بتغيير 1 إلى 0.

#### 16.9. تعطيل Last Access Timestamp

> 🟢 **مستوى الأمان:** آمن جداً.
> **الآلية:** في كل مرة تفتح فيها ملفاً، Windows يُحدّث سمة "آخر وصول" في نظام الملفات، هذه الكتابة المستمرة تُبطئ الـ HDD وتُسرّع تآكل SSD مع مرور الوقت.

**تعطيله:**

```cmd
fsutil behavior set disablelastaccess 1
```

> ✅ **آمن جداً** - لا تأثير على الاستخدام اليومي.


#### أوامر CLI إضافية مُدمجة من الموسوعة



##### CHKDSK — فحص القرص أونلاين

> **الفئة:** Disk & Storage Management · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يفحص نظام الملفات NTFS دون إيقاف القرص باستخدام /scan.

**الأمر:**

```bat
chkdsk C: /scan
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** /scan فحص مباشر، /spotfix يصلح أثناء إعادة التشغيل القصيرة.
- **أمثلة أو أوامر مرتبطة:**
  - `chkdsk C: /scan /perf`
  - `chkdsk C: /spotfix`
- **النتيجة:** تقرير عن أخطاء نظام الملفات.
- **الفائدة:** فحص سريع بلا إعادة تشغيل طويلة.
- **التوافق:** Windows 8+ (NTFS)
- **التراجع/الإزالة:** غير مطلوب (تجنّب /r على SSD دون حاجة)
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/chkdsk>

##### fsutil volume diskfree

> **الفئة:** Disk & Storage Management · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يعرض المساحة الحرة والكلية بدقة البايت، وإعدادات TRIM.

**الأمر:**

```bat
fsutil volume diskfree C:
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** فحص TRIM: fsutil behavior query DisableDeleteNotify.
- **أمثلة أو أوامر مرتبطة:**
  - `fsutil behavior query DisableDeleteNotify`
  - `fsutil fsinfo ntfsinfo C:`
- **النتيجة:** قيم المساحة بالبايت.
- **الفائدة:** تدقيق سعة القرص وTRIM.
- **التوافق:** Windows XP+
- **التراجع/الإزالة:** غير مطلوب للاستعلام
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/fsutil-volume>

##### dust — تحليل استخدام المساحة

> **الفئة:** Open-Source CLI Utilities · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

شجرة نصية لأكبر المجلدات مساحةً.

**الأمر:**

```bat
dust -d 2 C:\Users
```

- **المتطلبات:** winget install bootandy.dust
- **طريقة الاستخدام:** -d عمق الشجرة، -n عدد العناصر.
- **أمثلة أو أوامر مرتبطة:**
  - `dust -n 15 D:\`
- **النتيجة:** مخطط أعمدة بالمساحة.
- **الفائدة:** إيجاد ما يملأ القرص دون برنامج رسومي.
- **التوافق:** Windows 10+
- **التراجع/الإزالة:** winget uninstall bootandy.dust
- **المرجع:** <https://github.com/bootandy/dust>

##### vssadmin — نسخ Volume Shadow

> **الفئة:** Disk & Storage Management · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** Administrator

يعرض نقاط الاستعادة ومساحتها ويضبط حدّها.

**الأمر:**

```bat
vssadmin list shadowstorage
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** تقليص: vssadmin resize shadowstorage /for=C: /on=C: /maxsize=10GB
- **أمثلة أو أوامر مرتبطة:**
  - `vssadmin list shadows`
  - `vssadmin resize shadowstorage /for=C: /on=C: /maxsize=10GB`
- **النتيجة:** المساحة المستخدمة للنسخ.
- **الفائدة:** استرجاع مساحة تأخذها نقاط الاستعادة.
- **التوافق:** Windows Vista+
- **التراجع/الإزالة:** أعد maxsize السابق. delete shadows لا رجعة فيه
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/vssadmin>

##### Win32_LogicalDisk — المساحة بالجيجابايت

> **الفئة:** Disk & Storage Management · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

ملخص المساحة الحرة والكلية لكل قرص.

**الأمر:**

```powershell
Get-CimInstance Win32_LogicalDisk -Filter "DriveType=3" | Select DeviceID,@{n='FreeGB';e={[math]::Round($_.FreeSpace/1GB,1)}},@{n='SizeGB';e={[math]::Round($_.Size/1GB,1)}}
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** بديل wmic logicaldisk.
- **أمثلة أو أوامر مرتبطة:**
  - `Get-Volume`
- **النتيجة:** جدول بالمساحات.
- **الفائدة:** مراقبة امتلاء الأقراص.
- **التوافق:** PowerShell 3+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/windows/win32/cimwin32prov/win32-logicaldisk>

##### أكبر 20 ملفًا في مجلد

> **الفئة:** Disk & Storage Management · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يجد أكبر الملفات تحت مجلد لمعرفة ما يأكل المساحة.

**الأمر:**

```powershell
Get-ChildItem $env:USERPROFILE -Recurse -File -ErrorAction SilentlyContinue | Sort Length -Descending | Select -First 20 FullName,@{n='MB';e={[int]($_.Length/1MB)}}
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** غيّر المسار لقرص أو مجلد آخر. قد يستغرق دقائق.
- **النتيجة:** جدول بأكبر الملفات.
- **الفائدة:** تحرير مساحة بدون برامج رسومية.
- **التوافق:** PowerShell 3+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-childitem>

##### diskpart /s — سكربت للقراءة فقط

> **الفئة:** Disk & Storage Management · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يشغّل diskpart من ملف أوامر لعرض الأقراص والمقاطع بلا تعديل.

**الأمر:**

```bat
(echo list disk& echo list volume) > %TEMP%\dp.txt & diskpart /s %TEMP%\dp.txt
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** احذر أمري clean وformat في diskpart: تمسحان القرص المحدد بلا رجعة. تأكد من رقم القرص قبل أي select.
- **النتيجة:** قائمة الأقراص والمقاطع.
- **الفائدة:** تحديد رقم القرص بدقة قبل أي إجراء.
- **التوافق:** Windows XP+
- **التراجع/الإزالة:** غير مطلوب للقراءة
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/diskpart>

##### Set-Disk — تشغيل قرص Offline

> **الفئة:** Disk & Storage Management · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** إصلاح · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** Administrator

يكشف الأقراص التي تم إقفالها (Offline) ويعيدها للعمل.

**الأمر:**

```powershell
Get-Disk | Where IsOffline | Select Number,FriendlyName,OfflineReason
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** للتشغيل: Set-Disk -Number 1 -IsOffline $false. قد ينشأ تعارض توقيع مع قرص مستنسخ.
- **أمثلة أو أوامر مرتبطة:**
  - `Set-Disk -Number 1 -IsReadOnly $false`
- **النتيجة:** القرص Online.
- **الفائدة:** قرص يختفي من المستكشف بعد استنساخ.
- **التوافق:** Windows 8+
- **التراجع/الإزالة:** Set-Disk -Number 1 -IsOffline $true
- **المرجع:** <https://learn.microsoft.com/powershell/module/storage/set-disk>

##### Get-StoragePool — مساحات التخزين

> **الفئة:** Disk & Storage Management · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يعرض مجمعات Storage Spaces والأقراص الافتراضية وصحتها.

**الأمر:**

```powershell
Get-StoragePool | Select FriendlyName,HealthStatus,OperationalStatus,Size
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** Get-VirtualDisk للقرص الافتراضي ونوع المراية.
- **أمثلة أو أوامر مرتبطة:**
  - `Get-VirtualDisk | Select FriendlyName,ResiliencySettingName,HealthStatus`
- **النتيجة:** حالة المجمعات.
- **الفائدة:** مراقبة RAID برمجي منزلي.
- **التوافق:** Windows 8+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/storage/get-storagepool>

##### fsutil dirty query — هل القرص متسخ؟

> **الفئة:** Disk & Storage Management · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يتحقق من علم «المتسخ» الذي يجبر Windows على فحص القرص عند الإقلاع.

**الأمر:**

```bat
fsutil dirty query C:
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** إن كان Dirty شغّل chkdsk /scan.
- **النتيجة:** Volume is dirty / NOT Dirty.
- **الفائدة:** فهم سبب فحص القرص عند كل إقلاع.
- **التوافق:** Windows XP+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/fsutil-dirty>

##### du — حجم كل مجلد (Sysinternals)

> **الفئة:** Disk & Storage Management · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يحسب مساحة كل مجلد فرعي بسرعة من الطرفية.

**الأمر:**

```bat
du64 -nobanner -l 1 C:\Users
```

- **المتطلبات:** تنزيل Sysinternals (مجاني، غير مفتوح المصدر)
- **طريقة الاستخدام:** -l مستوى العمق.
- **النتيجة:** حجم كل مجلد.
- **الفائدة:** بديل خفيف للمتصفحات الرسومية للمساحة.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/sysinternals/downloads/du>

---

### الجزء الثامن والعشرون: إدارة الحرارة والطاقة (Thermal & Power Management)

> 🟡 **المستوى:** متوسط → متقدم
> **متطلب سابق:** الجزء الخامس
> **تحذير ما قبل التنفيذ:** [ ] جهازي نظيف من الغبار | [ ] لدي معجون حراري احتياطي (إذا لزم)

> 💡 **لماذا الحرارة مهمة للأداء؟** عندما يسخن CPU/GPU فوق حد أمان، يُقلّل تردده تلقائياً (Thermal Throttling) لحماية نفسه. هذا يعني أداءً أقل رغم أن المواصفات جيدة. إدارة الحرارة هي **أهم** تحسين يُغفله معظم المستخدمين.

#### 28.1. مراقبة درجات الحرارة (HWiNFO64)

> 🟢 **مستوى الأمان:** آمن — مراقبة فقط، لا تعديل.
> **الأداة:** HWiNFO64 (مجانية) — الأشمل والأدق لمراقبة الحرارة.
> **الرابط:** https://www.hwinfo.com/download/

**درجات الأمان المرجعية:**

| المكون | مقبول | تحذير | خطر |
|--------|-------|-------|-----|
| CPU (تحت حمل) | < 80°C | 80-90°C | > 90°C |
| GPU (تحت حمل) | < 83°C | 83-90°C | > 90°C |
| SSD NVMe | < 55°C | 55-70°C | > 70°C |
| ذاكرة RAM | < 50°C | 50-60°C | > 60°C |

**كيفية الاستخدام:**
1. شغّل HWiNFO64 كمسؤول
2. اضغط **Sensors** لفتح نافذة المستشعرات
3. راقب: `CPU Package Temp` و`GPU Temperature` و`CPU Throttling`
4. إذا ظهر `CPU Throttling: Yes` — هذا تأكيد أن الحرارة تسرق أداءك

**مراقبة لحظية أثناء الألعاب عبر MSI Afterburner:**
```
MSI Afterburner → Settings → Monitoring
→ فعّل: CPU Temp, GPU Temp, CPU Usage, GPU Usage, FPS
→ On-screen Display: فعّله لرؤية المعلومات فوق الشاشة
```

#### 28.2. تنظيف المروحة وتجديد المعجون الحراري

> 🟡 **مستوى الأمان:** متوسط (يتطلب فتح الجهاز).
> **الآلية:** الغبار يعمل كطبقة عازلة للحرارة. المعجون الحراري يجفّ بعد 2-3 سنوات ويفقد كفاءته.

**علامات الحاجة للتنظيف:**
- درجة حرارة CPU أعلى من 90°C تحت حمل بسيط
- مروحة تعمل بأقصى سرعة باستمرار
- الجهاز أبطأ مما كان قبل سنة
- آخر تنظيف كان قبل أكثر من 12-18 شهراً

**خطوات التنظيف (للمبتدئين):**
```
1. أطفئ الجهاز وافصله من الكهرباء تماماً
2. استخدم هواء مضغوط (Compressed Air) من مسافة 15-20cm
3. وجّه الهواء من داخل الجهاز للخارج (نحو المروحة)
4. لا تُدر المروحة يدوياً أثناء التنظيف
5. نظّف كل 6-12 شهر
```

**استبدال المعجون الحراري (للمتوسطين):**
```
المعجون الموصى به 2026:
- Thermal Grizzly Kryonaut (الأفضل للأداء)
- Arctic MX-6 (جيد وبسعر معقول)
- Noctua NT-H2 (موثوق وطويل الأمد)

الكمية: حبة أرز صغيرة في منتصف CPU فقط
```

> ⚠️ **تحذير:** استبدال المعجون يتطلب فتح وحدة التبريد. إذا كان جهازك في ضمان، تحقق أولاً هل يُبطل الضمان.

#### 28.3. إعدادات Power Plan المتقدمة للأداء

> 🟡 **مستوى الأمان:** آمن (لكنه يزيد الحرارة والاستهلاك).
> **الآلية:** بعض الإعدادات المخفية في Power Plan تُؤثر على كيفية تعامل Windows مع الحرارة والأداء.

**الوصول للإعدادات المتقدمة:**
```
Control Panel → Power Options → Change plan settings
→ Change advanced power settings
```

**الإعدادات المهمة:**

| الفئة | الإعداد | القيمة المقترحة (High Performance) |
|-------|---------|-------------------------------------|
| PCI Express | Link State Power Management | Off |
| USB settings | USB selective suspend | Disabled |
| Processor | Minimum processor state | 100% |
| Processor | Maximum processor state | 100% |
| Processor | System cooling policy | Active |
| Display | Turn off display after | 15-30 min |
| Sleep | Allow hybrid sleep | Off |
| Hard disk | Turn off hard disk after | Never |

```powershell
# تطبيق إعدادات Power Plan المتقدمة عبر PowerShell
# تعطيل PCI Express Power Saving
powercfg -setacvalueindex SCHEME_CURRENT SUB_PCIEXPRESS ASPM 0
powercfg -setdcvalueindex SCHEME_CURRENT SUB_PCIEXPRESS ASPM 0

# تعطيل USB Selective Suspend
powercfg -setacvalueindex SCHEME_CURRENT 2a737441-1930-4402-8d77-b2bebba308a3 48e6b7a6-50f5-4782-a5d4-53bb8f07e226 0

# تطبيق التغييرات
powercfg -setactive SCHEME_CURRENT
Write-Host "✅ تم تطبيق إعدادات Power Plan المتقدمة"
```

#### 28.4. إعدادات خاصة باللابتوب

> 🟡 **مستوى الأمان:** آمن.
> **الآلية:** اللابتوب يتعامل مع الطاقة والحرارة بشكل مختلف عن الكمبيوتر المكتبي.

**Windows Power Slider:**
```
شريط المهام → أيقونة البطارية → اسحب شريط الأداء
```
| الوضع | الاستخدام |
|-------|-----------|
| Battery Saver | عند الحاجة لأطول وقت ممكن للبطارية |
| Balanced | للاستخدام اليومي |
| Better Performance | للألعاب الخفيفة |
| **Best Performance** | للألعاب الثقيلة (موصل بالكهرباء) |

**Cooling Pad للألعاب:**
- يُنصح بشدة لمن يلعب أكثر من ساعتين متواصلتين
- يُقلّل درجة حرارة GPU بمعدل 5-15°C
- الأفضل: منصة مع مروحتين على الأقل

**تحسينات BIOS (للمتقدمين):**
```
عند بدء التشغيل، اضغط F2/Del/F10 (يختلف حسب الجهاز)
→ ابحث عن: Thermal Configuration / Fan Control
→ فعّل: Performance Mode أو Custom Fan Curve
```


#### أوامر CLI إضافية مُدمجة من الموسوعة



##### powercfg /devicequery wake_armed

> **الفئة:** Windows Hidden Commands & Features · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يعرض الأجهزة المسموح لها بإيقاظ الجهاز من السكون، ومن أيقظه آخر مرة.

**الأمر:**

```bat
powercfg /devicequery wake_armed
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** powercfg /lastwake يحدد السبب الأخير.
- **أمثلة أو أوامر مرتبطة:**
  - `powercfg /lastwake`
  - `powercfg /devicedisablewake "اسم الجهاز"`
- **النتيجة:** قائمة بأجهزة الإيقاظ.
- **الفائدة:** لابتوب يصحو وحده في الحقيبة.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** powercfg /deviceenablewake "اسم الجهاز"
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/powercfg>

##### حرارة المعالج عبر ACPI

> **الفئة:** System Monitoring & Logging · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يقرأ حرارة منطقة ACPI الحرارية دون برامج؛ بعض الأجهزة لا تدعمه.

**الأمر:**

```powershell
Get-CimInstance -Namespace root/wmi -ClassName MSAcpi_ThermalZoneTemperature | Select InstanceName,@{n='C';e={[math]::Round($_.CurrentTemperature/10-273.15,1)}}
```

- **المتطلبات:** دعم ACPI من العتاد
- **طريقة الاستخدام:** قد لا يطابق حرارة النواة الفعلية؛ للدقة استخدم أداة العتاد.
- **النتيجة:** درجة بالمئوية أو لا نتيجة.
- **الفائدة:** فحص تسخين تقريبي بسكربت.
- **التوافق:** Windows 8+ (حسب العتاد)
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/cimcmdlets/get-ciminstance>

---

### الجزء الحادي والثلاثون: تحسينات الصوت (Audio Optimization)

> 🟢 **المستوى:** مبتدئ → متوسط
> **متطلب سابق:** لا يوجد
> **تحذير ما قبل التنفيذ:** [ ] لديك سماعات أو مكبرات صوت جيدة للاستفادة من التحسينات

#### 31.1. إعدادات الصوت الأساسية المُحسّنة

> 🟢 **مستوى الأمان:** آمن.

**الوصول لإعدادات الصوت المتقدمة:**
```
Control Panel → Sound → Playback
→ انقر مزدوجاً على جهاز الصوت الافتراضي → Properties
```

**تبويب Enhancements:**

| التحسين | متى تُفعّله | التأثير |
|---------|------------|---------|
| Loudness Equalization | عند مشاهدة محتوى بمستويات صوت متذبذبة | يُسوّي الفروق الحادة |
| Bass Boost | لمكبرات صوت صغيرة بدون باس | يُعزّز الترددات المنخفضة |
| Virtual Surround | للاستماع بسماعات Stereo عادية | محاكاة صوت Surround |
| **Mono Audio** | لضعاف السمع أو سماعة أذن واحدة | يدمج قناتين في واحدة |

**تفعيل Mono Audio بسرعة:**
```
Settings → Accessibility → Audio
→ Mono audio: On
```

#### 31.2. Spatial Sound (صوت مكاني)

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** تقنية تُحاكي صوتاً ثلاثي الأبعاد على سماعات Stereo عادية، مفيدة جداً في الألعاب وبعض أنواع الأفلام.

**أنواع Spatial Sound المتاحة في Windows 11:**

| النوع | التوفر | الجودة | الأنسب لـ |
|-------|--------|--------|-----------|
| **Windows Sonic** | مجاني مدمج | جيد | الألعاب والأفلام |
| **Dolby Atmos** | مدفوع (تطبيق) | ممتاز | الأفلام والموسيقى |
| **DTS Sound Unbound** | مدفوع (تطبيق) | ممتاز | الألعاب |

**تفعيل Windows Sonic (مجاناً):**
```
شريط المهام → أيقونة الصوت → انقر بزر الأيمن
→ Spatial sound → Windows Sonic for Headphones
```

**أو من الإعدادات:**
```
Settings → System → Sound → جهاز الصوت
→ Spatial audio: Windows Sonic for Headphones
```

> 💡 **نصيحة:** Windows Sonic مجاني وجيد للألعاب. إذا كنت تشاهد أفلام UHD كثيراً، فكّر في Dolby Atmos.

#### 31.3. تحسين جودة الصوت عبر إعدادات التعريف

> 🟡 **مستوى الأمان:** آمن.
> **الآلية:** تعريف Realtek الافتراضي يُقيّد جودة الصوت. إعداده بشكل صحيح يُحسّن الجودة بشكل ملحوظ.

**إعدادات Realtek HD Audio Manager:**
```
Control Panel → Realtek HD Audio Manager
→ Speakers: ضبط Configuration (Stereo/5.1/7.1)
→ Sound Effects: اضبط Equalizer حسب تفضيلك
→ Default Format: 24 bit, 48000 Hz (أو 96000 Hz للصوت المرجعي)
```

**تغيير جودة الصوت الافتراضية:**
```
Control Panel → Sound → Playback → Properties → Advanced
→ Default Format: 24 bit, 48000 Hz (Studio Quality)
→ ألغِ "Allow applications to take exclusive control": إذا كان الصوت يتقطع
```

#### 31.4. Bluetooth LE Audio [2026]

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** Bluetooth LE Audio (معيار جديد 2023+) يُقدّم جودة أصوات أفضل واستهلاكاً أقل للطاقة مقارنة بـ Bluetooth Classic.

**التحقق من الدعم:**
```powershell
# التحقق من دعم Bluetooth LE Audio في جهازك
Get-PnpDevice | Where-Object {$_.FriendlyName -like "*Bluetooth*"} | Select-Object FriendlyName, Status
```

**تفعيله في Windows 11 24H2+:**
```
Settings → Bluetooth & devices → Devices
→ Bluetooth device → Properties
→ Audio profile: تأكد من اختيار "LE Audio" إذا ظهر
```

> 💡 **ملاحظة:** يتطلب LE Audio كلاً من سماعات وبطاقة Bluetooth تدعمان المعيار. معظم الأجهزة المنتجة بعد 2023 تدعمه.

#### 31.5. إصلاح مشاكل الصوت الشائعة

| المشكلة | الحل السريع |
|---------|------------|
| لا صوت بعد تحديث Windows | `Device Manager → Sound → Uninstall → Scan for hardware changes` |
| صوت متقطع (Crackling) | زيادة Buffer: `Control Panel → Sound → Advanced → 512 samples` |
| صوت خافت جداً | فعّل Loudness Equalization في Enhancements |
| تأخر الصوت (Delay) | عطّل Audio Enhancements كلها مؤقتاً |
| Microphone صوته ضعيف | `Sound → Recording → Microphone → Levels → رفع إلى 100` |

```powershell
# إعادة تعيين خدمة الصوت
Stop-Service AudioSrv -Force
Stop-Service AudioEndpointBuilder -Force
Start-Service AudioEndpointBuilder
Start-Service AudioSrv
Write-Host "✅ تم إعادة تشغيل خدمات الصوت"
```

---

## المسار 4: الشبكات

> TCP/IP وDNS وتحسين اتصال الألعاب

### الجزء التاسع: تحسين الشبكات

> 🟡 **المستوى:** متقدم
> **متطلب سابق:** الجزء الثامن
> **تحذير ما قبل التنفيذ:** [ ] أخذت نسخة من إعدادات الشبكة الحالية | [ ] يمكنني الوصول للجهاز بدون شبكة إذا فشل التعديل

> 💡 **ملاحظة:** إعدادات DNS الأساسية وبرامج مشاركة الشبكة تم نقلها إلى الجزء 7. هذا الجزء يركز على التحسينات المتقدمة (TCP/IP، كرت الشبكة، Firewall).

#### 9.1. تحسين TCP/IP

> 🟡 **شغّل CMD كمسؤول**

**ضبط Window Auto-Tuning:**
```cmd
netsh int tcp set global autotuninglevel=normal
```
> 💡 للاتصالات السريعة (+1Gbps)، جرب `experimental` لكن قد يسبب عدم استقرار.

**تفعيل RSS (Receive Side Scaling):**
```cmd
netsh int tcp set global rss=enabled
```

**تعطيل RSC (للألعاب):**
```cmd
netsh int tcp set global rsc=disabled
```

**تغيير خوارزمية الازدحام:**
```cmd
# للألعاب (تقليل التأخير)
netsh int tcp set supplemental template=internet congestionprovider=ctcp

# للتحميلات الكبيرة
netsh int tcp set supplemental template=internet congestionprovider=cubic
```

> 📚 **مرجع:** [Microsoft - Netsh TCP](https://learn.microsoft.com/en-us/windows-server/networking/technologies/netsh/netsh-interface-tcp)

#### 9.2. إعدادات كرت الشبكة المتقدمة

**المسار:** Device Manager → Network Adapters → [كرتك] → Properties → Advanced

| الإعداد | القيمة | السبب |
|---------|--------|-------|
| Roaming Aggressiveness | Lowest (ثابت) أو Highest (متحرك) | حسب استخدامك |
| Transmit Power | Highest (100%) | أقصى قوة إرسال |
| Throughput Booster | Disable (للألعاب) | تقليل التأخير |
| Jumbo Packet | 9014 Bytes (إذا دعمت الشبكة) | تقليل ضغط المعالج |
| Wireless Mode | 802.11ax أو 802.11ac فقط | منع التراجع لبروتوكولات أبطأ |

#### 9.3. DNS المحسّن

**تعطيل Smart Multi-Homed Name Resolution:**
```
المسار: HKLM\Software\Policies\Microsoft\Windows NT\DNSClient
القيمة: DisableSmartNameResolution (DWORD) = 1
```

> 📚 **مرجع:** [Microsoft - DNS Client](https://learn.microsoft.com/en-us/windows-server/networking/dns/dns-client)

#### 7.1. تحسين إعدادات DNS

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** DNS هو "دليل الهاتف" للإنترنت — يترجم أسماء المواقع إلى عناوين IP. مزود الخدمة الافتراضي غالباً بطيء أو غير موثوق. استخدام DNS سريع يُقلل زمن الاستجابة ويُحسّن تجربة التصفح.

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
| **Google** | 8.8.8.8 | 8.8.4.4 | سرعة عالمية، موثوقية عالية |
| **Cloudflare** | 1.1.1.1 | 1.0.0.1 | الأسرع عالمياً، خصوصية محسّنة |
| **OpenDNS** | 208.67.222.222 | 208.67.220.220 | حماية من المواقع الضارة |

> 💡 **نصيحة:** جرب Cloudflare أولاً (1.1.1.1). إذا واجهت مشاكل، انتقل إلى Google (8.8.8.8).
> 📚 **مرجع:** [Cloudflare - 1.1.1.1](https://1.1.1.1/dns/) | [Google Public DNS](https://developers.google.com/speed/public-dns)

#### 7.2. تعطيل بروتوكولات مشاركة الشبكة غير المستخدمة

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
#### 9.6. Nagle Algorithm - سارق الأداء الصامت

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** خوارزمية تجمع حزم الشبكة الصغيرة معاً قبل إرسالها لتقليل الازدحام، لكنها تضيف تأخيراً (Latency) محسوساً في الألعاب والاتصالات الحية. [^16^]

**كيف تعطّله:**

أولاً، اعرف عنوان IP الخاص بك:

```cmd
ipconfig
```

ثم في Registry:

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters\Interfaces
```

ابحث عن المجلد الذي يحتوي على IP الخاص بك، وأنشئ فيه:

| القيمة | النوع | البيانات |
|--------|------|----------|
| TcpAckFrequency | DWORD | 1 |
| TCPNoDelay | DWORD | 1 |
| TcpDelAckTicks | DWORD | 0 |

> ✅ **آمن** - تحسن ملحوظ في ping الألعاب.

#### 9.7. تحسين Network Buffer الخفي

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** مجموعة من أوامر netsh المتقدمة لتحسين أداء TCP/IP بشكل شامل.

```cmd
:: افتح CMD كمسؤول وأدخل هذه الأوامر:

netsh int tcp set global autotuninglevel=normal
netsh int tcp set global chimney=enabled
netsh int tcp set global dca=enabled
netsh int tcp set global netdma=enabled
netsh int tcp set global ecncapability=enabled
netsh int tcp set heuristics disabled
netsh int tcp set global rss=enabled
netsh int tcp set global fastopen=enabled
```

**ما تفعله هذه الأوامر:**

| الأمر | التأثير |
|-------|---------|
| autotuninglevel=normal | تحسين نافذة استقبال TCP تلقائياً |
| chimney=enabled | نقل معالجة الشبكة للـ NIC مباشرة |
| rss=enabled | توزيع حزم الشبكة على النوى |
| fastopen=enabled | تسريع بدء الاتصالات |

> ✅ **آمن** - يمكن التراجع بـ `netsh int tcp reset`.

#### 9.8. DNS Cache المخفي

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** Windows يحفظ نتائج DNS مؤقتاً، لكن الإعداد الافتراضي محدود جداً.

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Dnscache\Parameters
```

أنشئ هذه القيم:

| القيمة | النوع | البيانات |
|--------|------|----------|
| CacheHashTableBucketSize | DWORD | 1 |
| CacheHashTableSize | DWORD | 384 |
| MaxCacheEntryTtlLimit | DWORD | 64000 |
| MaxSOACacheEntryTtlLimit | DWORD | 301 |

> ✅ **آمن** - يسرّع تحليل أسماء النطاقات.

> 📏 **لقياس الأثر الكلي للجزء التاسع:**
> قبل تطبيق تحسينات الشبكة، احفظ هذه القياسات:
> ```cmd
> :: قياس زمن استجابة الشبكة (Ping Latency)
> ping 8.8.8.8 -n 20 | findstr "Average"
>
> :: قياس سرعة تحليل DNS
> Measure-Command { Resolve-DnsName google.com } | Select-Object TotalMilliseconds
>
> :: فحص إعدادات TCP الحالية
> netsh int tcp show global
>
> :: قياس معدل نقل البيانات الشبكي
> Get-Counter "\Network Interface(*)\Bytes Total/sec" -SampleInterval 5 -MaxSamples 3
> ```
> أعد نفس القياسات بعد التطبيق وإعادة التشغيل. تحسّن الـ ping بمقدار 5-20ms يُعدّ نتيجة جيدة للألعاب.


#### أوامر CLI إضافية مُدمجة من الموسوعة



##### Get-NetTCPConnection مع العملية المالكة

> **الفئة:** Network & Internet Tools · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يربط اتصالات TCP النشطة باسم العملية صاحبتها.

**الأمر:**

```powershell
Get-NetTCPConnection -State Established | Select LocalPort,RemoteAddress,RemotePort,@{n='Proc';e={(Get-Process -Id $_.OwningProcess).Name}}
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** أضف -State Listen لرؤية المنافذ المفتوحة.
- **أمثلة أو أوامر مرتبطة:**
  - `Get-NetTCPConnection -State Listen | Sort LocalPort`
- **النتيجة:** جدول اتصالات مع أسماء العمليات.
- **الفائدة:** كشف اتصالات مريبة أو منافذ غير متوقعة.
- **التوافق:** Windows 8 / Server 2012+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/nettcpip/get-nettcpconnection>

##### Test-NetConnection — اختبار منفذ

> **الفئة:** Network & Internet Tools · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يختبر الوصول إلى مضيف ومنفذ ويعرض المسار.

**الأمر:**

```powershell
Test-NetConnection -ComputerName example.com -Port 443
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** -TraceRoute لتتبّع المسار.
- **أمثلة أو أوامر مرتبطة:**
  - `Test-NetConnection 8.8.8.8 -TraceRoute`
  - `Test-NetConnection -ComputerName example.com -CommonTCPPort HTTP`
- **النتيجة:** TcpTestSucceeded: True/False.
- **الفائدة:** بديل telnet لفحص المنافذ.
- **التوافق:** Windows 8.1+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/nettcpip/test-netconnection>

##### pathping — تتبّع مع إحصاء الفقد

> **الفئة:** Network & Internet Tools · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يجمع بين ping وtracert ويحسب نسبة فقد الحزم في كل قفزة.

**الأمر:**

```bat
pathping -q 50 -p 200 8.8.8.8
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** يستغرق دقائق؛ -q عدد الاستعلامات لكل قفزة.
- **أمثلة أو أوامر مرتبطة:**
  - `pathping -n example.com`
- **النتيجة:** جدول فقد الحزم لكل راوتر في المسار.
- **الفائدة:** تحديد القفزة المسببة لتقطّع الإنترنت.
- **التوافق:** Windows NT+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/pathping>

##### netsh wlan show wlanreport

> **الفئة:** Network & Internet Tools · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يولّد تقرير HTML بجلسات الواي فاي والأخطاء آخر 3 أيام.

**الأمر:**

```bat
netsh wlan show wlanreport
```

- **المتطلبات:** بطاقة Wi-Fi
- **طريقة الاستخدام:** يُحفظ التقرير في C:\ProgramData\Microsoft\Windows\WlanReport\.
- **أمثلة أو أوامر مرتبطة:**
  - `netsh wlan show interfaces`
  - `netsh wlan show drivers`
- **النتيجة:** ملف wlan-report-latest.html.
- **الفائدة:** تشخيص انقطاع الواي فاي المتكرر.
- **التوافق:** Windows 8+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/netsh-wlan>

##### netsh wlan show profile — كلمة سر الواي فاي

> **الفئة:** Security & Privacy · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** Administrator

يعرض كلمة سر شبكة Wi-Fi محفوظة بنص واضح.

**الأمر:**

```bat
netsh wlan show profile name="SSID" key=clear
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** ابحث عن Key Content. لا تشاركها ولا تحفظ المخرجات.
- **أمثلة أو أوامر مرتبطة:**
  - `netsh wlan show profiles`
- **النتيجة:** تفاصيل الملف الشخصي مع المفتاح.
- **الفائدة:** استرجاع كلمة سر شبكتك أنت.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** netsh wlan delete profile name="SSID" لحذف الشبكة
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/netsh-wlan>

##### pktmon — التقاط حزم مدمج

> **الفئة:** Network & Internet Tools · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** Administrator

التقاط وتحليل حزم الشبكة بأداة مدمجة دون Wireshark.

**الأمر:**

```bat
pktmon start --capture --comp nics -f %TEMP%\cap.etl
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** أوقفه بـ pktmon stop ثم حوّل: pktmon etl2txt.
- **أمثلة أو أوامر مرتبطة:**
  - `pktmon stop`
  - `pktmon etl2txt %TEMP%\cap.etl -o %TEMP%\cap.txt`
  - `pktmon filter add -p 443`
- **النتيجة:** ملف ETL بالحزم الملتقطة.
- **الفائدة:** تحليل مشاكل الشبكة بدون تثبيت أدوات.
- **التوافق:** Windows 10 1809+
- **التراجع/الإزالة:** pktmon filter remove
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/pktmon>

##### Resolve-DnsName — استعلام DNS

> **الفئة:** Network & Internet Tools · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

استعلام DNS متقدّم بأنواع سجلات وخادم محدد.

**الأمر:**

```powershell
Resolve-DnsName example.com -Type MX -Server 1.1.1.1
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** -DnsOnly لتجاهل hosts وLLMNR.
- **أمثلة أو أوامر مرتبطة:**
  - `Resolve-DnsName example.com -Type TXT`
  - `Clear-DnsClientCache`
- **النتيجة:** سجلات DNS المطلوبة.
- **الفائدة:** بديل nslookup بمخرجات كائنية.
- **التوافق:** Windows 8+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/dnsclient/resolve-dnsname>

##### gping — ping برسم بياني

> **الفئة:** Network & Internet Tools · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يرسم زمن الاستجابة لعدة مضيفات في الطرفية.

**الأمر:**

```bat
gping 8.8.8.8 1.1.1.1
```

- **المتطلبات:** winget install orf.gping
- **طريقة الاستخدام:** -s لتقليل الدقة، يقبل أكثر من مضيف.
- **أمثلة أو أوامر مرتبطة:**
  - `gping example.com`
- **النتيجة:** رسم حي لزمن الاستجابة.
- **الفائدة:** مقارنة جودة الاتصال بالمزودات.
- **التوافق:** Windows 10+
- **التراجع/الإزالة:** winget uninstall orf.gping
- **المرجع:** <https://github.com/orf/gping>

##### Get-SmbShare — المشاركات المفتوحة

> **الفئة:** Network & Internet Tools · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يعرض مجلدات مشاركة الشبكة والجلسات المتصلة.

**الأمر:**

```powershell
Get-SmbShare; Get-SmbSession
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** مشاركات تنتهي بـ $ إدارية افتراضية.
- **أمثلة أو أوامر مرتبطة:**
  - `net share`
- **النتيجة:** قائمة المشاركات.
- **الفائدة:** إغلاق مشاركات منسية.
- **التوافق:** Windows 8+
- **التراجع/الإزالة:** Remove-SmbShare -Name X
- **المرجع:** <https://learn.microsoft.com/powershell/module/smbshare/get-smbshare>

##### nmap — فحص منافذ جهازك

> **الفئة:** Network & Internet Tools · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** تشخيص · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** عادي (SYN scan يتطلب Administrator)

يفحص المنافذ المفتوحة. رخصته مصدر متاح (NPSL) وليست OSI.

**الأمر:**

```bat
nmap -sT -p 1-1024 127.0.0.1
```

- **المتطلبات:** winget install Insecure.Nmap (يثبّت Npcap)
- **طريقة الاستخدام:** افحص أجهزتك وشبكتك فقط. الفحص بدون إذن غير قانوني.
- **أمثلة أو أوامر مرتبطة:**
  - `nmap -sn 192.168.1.0/24`
- **النتيجة:** المنافذ المفتوحة والخدمات.
- **الفائدة:** التأكد مما يستمع على جهازك.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** winget uninstall Insecure.Nmap
- **المرجع:** <https://nmap.org/book/man.html>

##### curl.exe -w — توقيت اتصال HTTP

> **الفئة:** Network & Internet Tools · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يقيس زمن DNS والاتصال والاستجابة لطلب HTTP.

**الأمر:**

```bat
curl.exe -s -o NUL -w "dns:%{time_namelookup} connect:%{time_connect} total:%{time_total}" https://example.com
```

- **المتطلبات:** curl مدمج بـ Windows 10 1803+
- **طريقة الاستخدام:** في PowerShell اكتب curl.exe لتفادي الاسم المستعار.
- **أمثلة أو أوامر مرتبطة:**
  - `curl.exe -I https://example.com`
- **النتيجة:** أزمنة بالثواني.
- **الفائدة:** تحديد أين يتأخر الموقع.
- **التوافق:** Windows 10 1803+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://curl.se/docs/manpage.html>

##### arp -a — أجهزة الشبكة المحلية

> **الفئة:** Network & Internet Tools · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يعرض عناوين IP وMAC للأجهزة التي تواصل معها جهازك مؤخرًا.

**الأمر:**

```bat
arp -a
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** اعمل ping للشبكة أولًا لتظهر أجهزة أكثر.
- **أمثلة أو أوامر مرتبطة:**
  - `getmac /v /fo list`
- **النتيجة:** جدول IP ↔ MAC.
- **الفائدة:** كشف جهاز غريب على الشبكة المنزلية.
- **التوافق:** Windows XP+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/arp>

---

### الجزء السابع والعشرون: تحسين الشبكة للألعاب (Gaming Network Optimization)

> 🟡 **المستوى:** متقدم
> **متطلب سابق:** الجزء التاسع
> **تحذير ما قبل التنفيذ:** [ ] عملت نسخة احتياطية من إعدادات الريجستري | [ ] أعرف كيفية التراجع (الملحق ج)

> 💡 **الهدف:** توحيد جميع تحسينات الشبكة للألعاب في مكان واحد — Nagle Algorithm + DNS + Network Buffer + QoS + Wi-Fi 6/7

#### 27.1. تعطيل Nagle Algorithm (المُدمج والمحسّن)

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** خوارزمية Nagle تجمع حزم البيانات الصغيرة في حزمة أكبر قبل الإرسال لتوفير النطاق الترددي. هذا مفيد للتصفح العادي، لكنه يُضيف تأخيراً (latency) مميتاً في الألعاب التنافسية التي تحتاج إرسال بيانات صغيرة بسرعة فائقة.

**تعطيله عبر الريجستري:**

```powershell
# الحصول على IP الخاص بك
$interfaces = Get-NetIPAddress -AddressFamily IPv4 | Where-Object {$_.IPAddress -ne "127.0.0.1"}
$interfaces | Select-Object InterfaceAlias, IPAddress

# تعطيل Nagle Algorithm لكل واجهة شبكة
$regPath = "HKLM:\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters\Interfaces"
Get-ChildItem $regPath | ForEach-Object {
    $iface = $_
    $ip = (Get-ItemProperty $iface.PSPath -ErrorAction SilentlyContinue).DhcpIPAddress
    if ($ip) {
        Set-ItemProperty -Path $iface.PSPath -Name "TcpAckFrequency" -Value 1 -Type DWord
        Set-ItemProperty -Path $iface.PSPath -Name "TCPNoDelay" -Value 1 -Type DWord
        Write-Host "✅ تم تعطيل Nagle لـ: $ip"
    }
}
```

| المفتاح | القيمة | التأثير |
|---------|--------|---------|
| TcpAckFrequency | 1 | يُرسل كل حزمة فوراً دون تجميع |
| TCPNoDelay | 1 | يُعطّل خوارزمية Nagle بشكل كامل |

> ✅ **التراجع:** احذف المفتاحين أو اضبطهما على القيمة الافتراضية (2 للأول، 0 للثاني)

#### 27.2. تحسين Network Buffer وإعدادات TCP

> 🟡 **مستوى الأمان:** متوسط.
> **الآلية:** ضبط أحجام Buffer الإرسال والاستقبال لتحسين معدل نقل البيانات مع الحفاظ على انخفاض الـ latency.

```powershell
# زيادة Network Buffer للألعاب
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Services\AFD\Parameters" `
    -Name "DefaultReceiveWindow" -Value 64512 -Type DWord

Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Services\AFD\Parameters" `
    -Name "DefaultSendWindow" -Value 64512 -Type DWord

# تحسين TCP للألعاب (تقليل التأخير)
netsh int tcp set global autotuninglevel=normal
netsh int tcp set global congestionprovider=ctcp
netsh int tcp set global ecncapability=enabled
netsh int tcp set global timestamps=disabled
netsh int tcp set global rss=enabled
```

> ⚠️ **ملاحظة:** `congestionprovider=ctcp` يُحسّن الأداء في الألعاب لكن قد لا يتوفر في Windows 11. استخدم `netsh int tcp show global` للتحقق.

#### 27.3. تحسين DNS للألعاب

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** DNS بطيء يُضيف تأخيراً في بداية كل اتصال. تغييره لأسرع خادم عالمياً يُقلّل هذا التأخير.

**أسرع DNS لمنطقة الشرق الأوسط (2026):**

| المزود | الأساسي | الثانوي | متوسط زمن الاستجابة |
|--------|---------|---------|---------------------|
| Cloudflare | 1.1.1.1 | 1.0.0.1 | ~8ms |
| Google | 8.8.8.8 | 8.8.4.4 | ~12ms |
| OpenDNS | 208.67.222.222 | 208.67.220.220 | ~15ms |

```powershell
# تعيين Cloudflare DNS تلقائياً لكل المحولات
Get-NetAdapter | Where-Object {$_.Status -eq "Up"} | ForEach-Object {
    Set-DnsClientServerAddress -InterfaceIndex $_.InterfaceIndex -ServerAddresses "1.1.1.1","1.0.0.1"
    Write-Host "✅ تم تعيين DNS لـ: $($_.Name)"
}

# مسح DNS Cache القديم
Clear-DnsClientCache
Write-Host "✅ تم مسح DNS Cache"
```

#### 27.4. إعدادات QoS للراوتر (Gaming QoS)

> 🟡 **مستوى الأمان:** آمن.
> **الآلية:** Quality of Service يُعطي أولوية لحزم الألعاب على حساب التحميلات والبث، مما يُقلّل Ping بشكل ملموس.

**على مستوى Windows:**
```
Settings → Network & Internet → Advanced network settings
→ Network interface → IP settings → Edit
→ فعّل QoS Packet Scheduler
```

**على مستوى الراوتر (لمعظم أجهزة ASUS/TP-Link/Netgear):**
```
Admin Panel (192.168.1.1 أو 192.168.0.1)
→ QoS Settings → Gaming Mode: Enable
→ أضف عنوان MAC/IP جهازك في Priority List
```

**عبر PowerShell (Windows QoS Policy):**
```powershell
# إعطاء أولوية DSCP لتطبيقات الألعاب
New-NetQosPolicy -Name "Gaming-Priority" `
    -AppPathNameMatchCondition "*.exe" `
    -DSCPAction 46 `
    -NetworkProfile All
```

#### 27.5. تحسين Wi-Fi 6/7 للألعاب [2026]

> 🟡 **مستوى الأمان:** آمن.
> **الآلية:** Wi-Fi 6 (802.11ax) وWi-Fi 7 (802.11be) يدعمان ميزات جديدة تُقلّل التأخير بشكل كبير.

```powershell
# التحقق من دعم Wi-Fi 6/7
netsh wlan show drivers | findstr "Radio types"

# تعطيل Power Saving Mode لكرت Wi-Fi
$adapter = Get-NetAdapter | Where-Object {$_.Name -like "*Wi-Fi*"}
Set-NetAdapterAdvancedProperty -Name $adapter.Name -DisplayName "Power Saving Mode" -DisplayValue "Disabled"

# تفعيل 802.11ax (Wi-Fi 6) إذا دُعم
Set-NetAdapterAdvancedProperty -Name $adapter.Name -DisplayName "802.11ax" -DisplayValue "Enabled"
```

**إعدادات إضافية في Device Manager:**
```
Device Manager → Network Adapters → Wi-Fi Adapter → Properties → Advanced
→ Transmit Power: Highest
→ Roaming Aggressiveness: Lowest (لتجنب التبديل بين النقاط)
→ Band Preference: 5GHz أو 6GHz (Wi-Fi 6E/7)
→ MIMO Power Save Mode: No SMPS
```

> 💡 **نصيحة:** لأفضل أداء في الألعاب، استخدم كابل LAN (Ethernet) دائماً إذا أمكن. Wi-Fi حتى Wi-Fi 7 يُضيف تأخيراً غير متوقع (Jitter).

---

## المسار 5: الأمن والخصوصية

> Defender وBitLocker والجدار الناري وسجل الأحداث

### الجزء العاشر: الأمن المتقدم

> 🟡 **المستوى:** متقدم
> **متطلب سابق:** الجزء التاسع
> **تحذير ما قبل التنفيذ:** [ ] لدي فهم بـ Windows Security | [ ] لن أعطل الحماية بدون بديل

> 💡 **ملاحظة:** يتضمن هذا الجزء الآن تعديلات الريجستري المتقدمة (لوحة المفاتيح، جدولة المعالج) بالإضافة إلى إعدادات الأمن.

#### 10.1. تقوية Windows Defender

**تفعيل الحماية الشبكية:**
```powershell
Set-MpPreference -EnableNetworkProtection Enabled
```

**تفعيل Attack Surface Reduction (ASR):**
```powershell
# منع Office من إنشاء عمليات فرعية
Add-MpPreference -AttackSurfaceReductionRules_Ids D4F940AB-401B-4EFC-AADC-AD5F3C50688A -AttackSurfaceReductionRules_Actions Enabled

# منع السكربتات المشفرة
Add-MpPreference -AttackSurfaceReductionRules_Ids 5BEB7EFE-FD9A-4556-801D-275E5FFC04CC -AttackSurfaceReductionRules_Actions Enabled
```

> 📚 **مرجع:** [Microsoft - ASR Rules](https://learn.microsoft.com/en-us/microsoft-365/security/defender-endpoint/attack-surface-reduction-rules-reference)

#### 10.2. BitLocker بدون TPM

**المسار:** GPEdit → Administrative Templates → Windows Components → BitLocker Drive Encryption → Operating System Drives

**الإعداد:** Require additional authentication at startup → Enabled → Allow BitLocker without a compatible TPM

> 💡 **البديل:** استخدم كلمة مرور أو فلاش USB عند الإقلاع.
> 📚 **مرجع:** [Microsoft - BitLocker](https://learn.microsoft.com/en-us/windows/security/information-protection/bitlocker/bitlocker-overview)

#### 10.3. AppLocker (الحظر الافتراضي)

**المسار:** `secpol.msc` → Application Control Policies → AppLocker

**الإجراء:**
1. تحت **Executable Rules**، اختر **Create Default Rules**
2. شغّل خدمة **Application Identity (AppIDSvc)** واجعلها Automatic

> 💡 **الفائدة:** يمنع تشغيل أي برنامج من مجلدات Temp أو التنزيلات تلقائيًا.
> 📚 **مرجع:** [Microsoft - AppLocker](https://learn.microsoft.com/en-us/windows/security/threat-protection/windows-defender-application-control/applocker/applocker-overview)

#### 10.4. Credential Guard

**المتطلبات:**
- تفعيل Virtualization في BIOS
- Windows 10/11 Enterprise أو Education

**التفعيل عبر GPO:**
```
Computer Configuration → Administrative Templates → System → Device Guard
الإعداد: Turn On Virtualization Based Security
```

> 📚 **مرجع:** [Microsoft - Credential Guard](https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/credential-guard-how-it-works)

#### 10.5. تعطيل SMBv1 (القديم والغير آمن)

```powershell
Disable-WindowsOptionalFeature -Online -FeatureName SMB1Protocol
```

**تعطيل NetBIOS over TCP/IP:**
```powershell
Get-WmiObject -Class Win32_NetworkAdapterConfiguration | 
    Where { $_.IPEnabled -eq $true } | 
    ForEach-Object { $_.SetTcpipNetbios(2) }
```

> 📚 **مرجع:** [Microsoft - SMBv1](https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3)

#### 10.5. تعطيل Spectre/Meltdown Mitigations

> 🔴 **مستوى الأمان:** خطر أمني كبير.
> **الآلية:** هذه التخفيفات موجودة لحمايتك من ثغرات أمنية حقيقية. تعطيلها يُحسّن الأداء 5-15% لكنه يُعرّضك لخطر أمني.

> 🔴 **تحذير مهم:** لا تفعل هذا إلا على أجهزة معزولة عن الإنترنت أو بيئات الألعاب المخصصة.

```cmd
:: تعطيل التخفيفات (خطر أمني - اقرأ التحذير أعلاه)
bcdedit /set {current} kva shadowpages disable

:: إعادة التفعيل
bcdedit /set {current} kva shadowpages enable
```

> 📚 **مرجع:** [Microsoft - Spectre/Meltdown](https://learn.microsoft.com/en-us/windows/security/hardware-security/)

#### 10.6. Interrupt Affinity - توجيه المقاطعات

> 🔴 **مستوى الأمان:** متقدم.
> **الآلية:** يمكنك تحديد أي نواة معالج تعالج مقاطعات الشبكة أو الصوت، مما يمنع تعارضها مع الألعاب.

**الأداة المطلوبة:**
استخدم Microsoft Interrupt Affinity Policy Tool (من موقع Microsoft الرسمي)

> 🔴 **متقدم** - يتطلب فهماً لبنية المعالج لديك.

#### 10.7. تعطيل Power Throttling

> 🟡 **مستوى الأمان:** متوسط.
> **الآلية:** Windows يُقلّل أداء البرامج في الخلفية لتوفير الطاقة، لكنه أحياناً يُطبّق هذا على برامج لا ينبغي تقليصها. [^13^]

**تعطيله كلياً:**

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Power\PowerThrottling
```

أنشئ DWORD: `PowerThrottlingOff = 1`

**أو تعطيله لبرنامج محدد:**

```
Task Manager ← Details ← انقر يمين على البرنامج ← Energy Efficiency ← Uncapped
```

> ✅ **آمن نسبياً** - التراجع بحذف القيمة.

#### 10.8. AutoEndTasks - إغلاق البرامج المعلّقة فورياً

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** عند الإغلاق، Windows ينتظر 5000ms (5 ثوانٍ) لكل برنامج قبل إغلاقه قسراً.

**الحل:**

```
HKEY_CURRENT_USER\Control Panel\Desktop
```

| القيمة | النوع | البيانات |
|--------|------|----------|
| AutoEndTasks | String | 1 |
| HungAppTimeout | String | 1000 |
| WaitToKillAppTimeout | String | 2000 |
| LowLevelHooksTimeout | String | 1000 |

```
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control
```

| القيمة | النوع | البيانات |
|--------|------|----------|
| WaitToKillServiceTimeout | String | 2000 |

> ✅ **آمن** - يُسرّع وقت الإغلاق بشكل ملحوظ.

> 📏 **لقياس الأثر الكلي للجزء العاشر:**
> قبل تطبيق تعديلات الأمن والأداء، سجّل:
> ```cmd
> :: قياس تأثير Spectre/Meltdown على الأداء (قبل التعطيل)
> Get-SpeculationControlSettings
>
> :: قياس أداء الذاكرة المتأثرة بـ VBS/HVCI
> winsat mem
>
> :: قياس وقت الإغلاق (قبل تعديل AutoEndTasks)
> $start = Get-Date
> :: أغلق برامجك يدوياً وسجّل الوقت حتى ظهور شاشة الإغلاق
>
> :: قياس Power Throttling على تطبيق محدد
> Get-Process | Where-Object {$_.Name -eq "YOUR_APP"} | Select-Object Name, CPU, WorkingSet
>
> :: فحص حالة التخفيفات الأمنية الحالية
> Get-MpComputerStatus | Select-Object AMServiceEnabled, RealTimeProtectionEnabled
> ```
> قارن أداء المعالج في Benchmark بسيط (مثل Cinebench R23) قبل وبعد تعطيل Spectre Mitigations لقياس الكسب الفعلي.


#### أوامر CLI إضافية مُدمجة من الموسوعة



##### whoami /priv — صلاحيات الحساب

> **الفئة:** User & Permission Management · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يعرض الصلاحيات والمجموعات ومستوى النزاهة للحساب الحالي.

**الأمر:**

```bat
whoami /all
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** /groups أو /priv لجزء محدد.
- **أمثلة أو أوامر مرتبطة:**
  - `whoami /groups`
  - `whoami /priv`
- **النتيجة:** SID والمجموعات والصلاحيات.
- **الفائدة:** معرفة سبب فشل أمر يحتاج صلاحية.
- **التوافق:** Windows Vista+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/whoami>

##### Get-LocalUser — تدقيق الحسابات

> **الفئة:** User & Permission Management · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يعرض الحسابات المحلية وحالتها وآخر دخول وتاريخ كلمة السر.

**الأمر:**

```powershell
Get-LocalUser | Select Name,Enabled,LastLogon,PasswordLastSet,PasswordRequired
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** ابحث عن حسابات مفعّلة دون كلمة سر أو غير معروفة.
- **أمثلة أو أوامر مرتبطة:**
  - `Get-LocalUser Guest`
  - `net user`
- **النتيجة:** جدول بالحسابات.
- **الفائدة:** اكتشاف حسابات زائدة أو ضعيفة.
- **التوافق:** Windows 10+ / PowerShell 5.1
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.localaccounts/get-localuser>

##### Get-LocalGroupMember — أعضاء Administrators

> **الفئة:** User & Permission Management · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يسرد من يملك صلاحيات المدير على الجهاز.

**الأمر:**

```powershell
Get-LocalGroupMember -Group Administrators
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** أي اسم لا تعرفه يستحق التحقيق.
- **أمثلة أو أوامر مرتبطة:**
  - `net localgroup Administrators`
- **النتيجة:** قائمة الأعضاء ونوع المصدر.
- **الفائدة:** مراجعة الصلاحيات العالية.
- **التوافق:** Windows 10+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.localaccounts/get-localgroupmember>

##### Disable-LocalUser — تعطيل حساب

> **الفئة:** User & Permission Management · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** Administrator

يعطّل حسابًا محليًا دون حذفه.

**الأمر:**

```powershell
Disable-LocalUser -Name "Guest"
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** التعطيل أأمن من الحذف لأنه قابل للعكس.
- **أمثلة أو أوامر مرتبطة:**
  - `Enable-LocalUser -Name Guest`
- **النتيجة:** لا يمكن الدخول بالحساب.
- **الفائدة:** إغلاق حسابات غير مستخدمة.
- **التوافق:** Windows 10+
- **التراجع/الإزالة:** Enable-LocalUser -Name Guest
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.localaccounts/disable-localuser>

##### net accounts — سياسة كلمات السر

> **الفئة:** User & Permission Management · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** Administrator (للتعديل)

يعرض سياسة كلمات السر والقفل ويعدّلها محليًا.

**الأمر:**

```bat
net accounts
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** مثال تعديل: net accounts /lockoutthreshold:5
- **أمثلة أو أوامر مرتبطة:**
  - `net accounts /lockoutthreshold:5`
  - `net accounts /minpwlen:12`
- **النتيجة:** السياسة الحالية.
- **الفائدة:** تقوية الدخول ضد التخمين.
- **التوافق:** Windows XP+
- **التراجع/الإزالة:** أعد القيم السابقة (سجّلها أولًا)
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/net-accounts>

##### auditpol — سياسة التدقيق

> **الفئة:** Security & Privacy · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** Administrator

يعرض ويضبط ما يسجّله Windows في سجل Security.

**الأمر:**

```bat
auditpol /get /category:*
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** فعّل تدقيق تسجيل الدخول: auditpol /set /subcategory:"Logon" /success:enable /failure:enable
- **أمثلة أو أوامر مرتبطة:**
  - `auditpol /backup /file:D:\audit.csv`
  - `auditpol /restore /file:D:\audit.csv`
- **النتيجة:** جدول فئات التدقيق وحالتها.
- **الفائدة:** ضمان تسجيل محاولات الدخول الفاشلة.
- **التوافق:** Windows Vista+
- **التراجع/الإزالة:** auditpol /restore
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/auditpol>

##### secedit /export — تصدير السياسة الأمنية

> **الفئة:** Security & Privacy · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يصدّر إعدادات السياسة الأمنية المحلية لملف للمراجعة.

**الأمر:**

```bat
secedit /export /cfg %TEMP%\sec.cfg /areas SECURITYPOLICY
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** اقرأ الملف نصيًا. لا تستورد دون فهم.
- **أمثلة أو أوامر مرتبطة:**
  - `secedit /analyze /db %TEMP%\s.sdb /cfg %TEMP%\sec.cfg`
- **النتيجة:** ملف cfg بالإعدادات.
- **الفائدة:** تدقيق وتوثيق خط الأساس الأمني.
- **التوافق:** Windows XP+
- **التراجع/الإزالة:** غير مطلوب للتصدير
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/secedit>

##### Get-AuthenticodeSignature — توقيع الملفات

> **الفئة:** Security & Privacy · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يتحقق من التوقيع الرقمي لملف تنفيذي.

**الأمر:**

```powershell
Get-AuthenticodeSignature "C:\Path\app.exe" | Select Status,SignerCertificate
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** Valid تعني توقيعًا صالحًا، لا ضمان أمان.
- **أمثلة أو أوامر مرتبطة:**
  - `Get-ChildItem C:\Tools -Filter *.exe | Get-AuthenticodeSignature | Where Status -ne Valid`
- **النتيجة:** حالة التوقيع.
- **الفائدة:** فحص ملفات مشبوهة.
- **التوافق:** PowerShell 3+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.security/get-authenticodesignature>

##### cmdkey /list — الاعتمادات المخزّنة

> **الفئة:** Security & Privacy · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** عادي

يعرض الاعتمادات المحفوظة في Credential Manager.

**الأمر:**

```bat
cmdkey /list
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** حذف: cmdkey /delete:Target
- **أمثلة أو أوامر مرتبطة:**
  - `cmdkey /delete:TERMSRV/server`
- **النتيجة:** قائمة الأهداف المحفوظة.
- **الفائدة:** مراجعة كلمات سر محفوظة.
- **التوافق:** Windows XP+
- **التراجع/الإزالة:** أعد الإدخال يدويًا
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/cmdkey>

##### sigcheck — توقيعات وفحص VirusTotal (Sysinternals)

> **الفئة:** Security & Privacy · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يعرض الملفات غير الموقّعة داخل مجلد.

**الأمر:**

```bat
sigcheck64 -u -e C:\Windows\System32
```

- **المتطلبات:** تنزيل Sysinternals (مجاني، غير مفتوح المصدر)
- **طريقة الاستخدام:** -vt يرفع الهاش إلى VirusTotal بعد قبول الشروط.
- **أمثلة أو أوامر مرتبطة:**
  - `sigcheck64 -h file.exe`
- **النتيجة:** ملفات غير موقّعة.
- **الفائدة:** فحص سريع للملفات المشبوهة.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/sysinternals/downloads/sigcheck>

##### fltmc filters — مرشّحات نظام الملفات

> **الفئة:** Windows Hidden Commands & Features · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يعرض تعريفات مرشّحات نظام الملفات (مضاد فيروسات، نسخ احتياطي، تشفير) المرتبطة بالأقراص.

**الأمر:**

```bat
fltmc filters
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** fltmc volumes لربطها بالأقراص.
- **أمثلة أو أوامر مرتبطة:**
  - `fltmc volumes`
- **النتيجة:** قائمة مع Altitude لكل مرشّح.
- **الفائدة:** تشخيص بطء قرص سببه برنامج حماية أو نسخ احتياطي.
- **التوافق:** Windows Vista+
- **التراجع/الإزالة:** غير مطلوب (fltmc unload قد يعطّل الحماية)
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/fltmc>

##### محاولات تسجيل الدخول الفاشلة (4625)

> **الفئة:** Security & Privacy · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يعرض محاولات الدخول الفاشلة من سجل Security لكشف تخمين كلمات السر.

**الأمر:**

```powershell
Get-WinEvent -FilterHashtable @{LogName='Security';Id=4625} -MaxEvents 20 | Select TimeCreated,Message
```

- **المتطلبات:** تفعيل تدقيق الدخول (auditpol)
- **طريقة الاستخدام:** كثرة المحاولات من عنوان واحد علامة هجوم.
- **النتيجة:** أحداث الدخول الفاشل.
- **الفائدة:** كشف هجمات RDP وتخمين الحسابات.
- **التوافق:** Windows Vista+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.diagnostics/get-winevent>

##### exiftool — إزالة بيانات الصور الوصفية

> **الفئة:** Security & Privacy · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** تعديل · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** عادي

يمسح بيانات EXIF (الموقع، الجهاز، الوقت) من الصور قبل مشاركتها.

**الأمر:**

```bat
exiftool -all= photo.jpg
```

- **المتطلبات:** winget install OliverBetz.ExifTool
- **طريقة الاستخدام:** يحتفظ بنسخة photo.jpg_original؛ احذفها قبل المشاركة.
- **أمثلة أو أوامر مرتبطة:**
  - `exiftool photo.jpg`
- **النتيجة:** صورة بلا بيانات تتبّع.
- **الفائدة:** حماية الموقع عند نشر صورة.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** استعد من photo.jpg_original
- **المرجع:** <https://exiftool.org/>

##### Alternate Data Streams — بيانات مخفية داخل الملفات

> **الفئة:** Security & Privacy · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يكشف المجاري المخفية للملفات في NTFS مثل Zone.Identifier (علامة التنزيل من الإنترنت).

**الأمر:**

```powershell
Get-Item .\file.exe -Stream *
```

- **المتطلبات:** NTFS
- **طريقة الاستخدام:** في CMD: dir /r. المجاري الغريبة الكبيرة تستحق الفحص. Unblock-File يزيل علامة التنزيل فقط لملف تثق به.
- **أمثلة أو أوامر مرتبطة:**
  - `dir /r`
  - `Get-Content .\file.exe -Stream Zone.Identifier`
- **النتيجة:** قائمة المجاري وأحجامها.
- **الفائدة:** كشف خدعة تخفي بيانات في ملف عادي.
- **التوافق:** PowerShell 3+ / NTFS
- **التراجع/الإزالة:** غير مطلوب للقراءة
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-item>

##### WMI Event Subscriptions — البقاء الخفي بـ WMI

> **الفئة:** Security & Privacy · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يسرد اشتراكات WMI الدائمة؛ أسلوب معروف للبرمجيات الخبيثة للبقاء بعيدًا عن Run والمهام.

**الأمر:**

```powershell
Get-CimInstance -Namespace root/subscription -ClassName __EventConsumer | Select Name,@{n='Type';e={$_.CimClass.CimClassName}}
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** أضف -ClassName __EventFilter و__FilterToConsumerBinding للصورة الكاملة. قائمة فارغة طبيعية على أغلب الأجهزة.
- **أمثلة أو أوامر مرتبطة:**
  - `Get-CimInstance -Namespace root/subscription -ClassName __EventFilter`
- **النتيجة:** قائمة المستهلكين.
- **الفائدة:** فحص بقاء خفي بعد شكّ باختراق.
- **التوافق:** PowerShell 3+
- **التراجع/الإزالة:** غير مطلوب للقراءة (لا تحذف شيئًا دون فهمه)
- **المرجع:** <https://learn.microsoft.com/windows/win32/wmisdk/receiving-a-wmi-event>

##### Get-BitsTransfer -AllUsers — مهام BITS

> **الفئة:** Security & Privacy · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يسرد مهام النقل في الخلفية؛ يستعملها Windows وتسيء استخدامها برمجيات خبيثة.

**الأمر:**

```powershell
Get-BitsTransfer -AllUsers | Select DisplayName,JobState,OwnerAccount
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** مهام Windows Update طبيعية وتظهر أحيانًا.
- **النتيجة:** قائمة المهام.
- **الفائدة:** مراجعة تنزيلات غير معروفة.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** Remove-BitsTransfer (لمهمة معروفة فقط)
- **المرجع:** <https://learn.microsoft.com/powershell/module/bitstransfer/get-bitstransfer>

##### Get-ProcessMitigation — Exploit Protection

> **الفئة:** Security & Privacy · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يعرض حمايات الذاكرة المفعّلة (DEP، ASLR، CFG) للنظام أو برنامج معيّن.

**الأمر:**

```powershell
Get-ProcessMitigation -System
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** لبرنامج: Get-ProcessMitigation -Name chrome.exe
- **أمثلة أو أوامر مرتبطة:**
  - `Get-ProcessMitigation -Name chrome.exe`
- **النتيجة:** إعدادات التخفيف المفعّلة.
- **الفائدة:** تدقيق حماية الذاكرة بلا واجهة.
- **التوافق:** Windows 10 1709+
- **التراجع/الإزالة:** غير مطلوب للقراءة
- **المرجع:** <https://learn.microsoft.com/powershell/module/processmitigations/get-processmitigation>

##### accesschk — من يكتب في هذا المجلد؟ (Sysinternals)

> **الفئة:** User & Permission Management · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يبحث عن مسارات يستطيع مجموعة محددة الكتابة فيها.

**الأمر:**

```bat
accesschk64 -nobanner -w -u -s Users "C:\Program Files"
```

- **المتطلبات:** تنزيل Sysinternals (مجاني، غير مفتوح المصدر)
- **طريقة الاستخدام:** أي نتيجة داخل Program Files تستحق التدقيق (ثغرة رفع صلاحيات).
- **النتيجة:** مسارات قابلة للكتابة.
- **الفائدة:** تدقيق صلاحيات خاطئة على برامج مثبّتة.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/sysinternals/downloads/accesschk>

---

### الجزء الثامن عشر: Windows Firewall المتقدم

> 🟡 **المستوى:** متقدم
> **متطلب سابق:** الجزء السابع عشر
> **تحذير ما قبل التنفيذ:** [ ] أخذت نسخة من قواعد Firewall الحالية | [ ] يمكنني الوصول للجهاز بدون شبكة

#### 18.1. فتح وإغلاق المنافذ عبر PowerShell

**السماح لمنفذ (Inbound):**
```powershell
New-NetFirewallRule `
    -DisplayName "Allow HTTP 8080" `
    -Direction Inbound `
    -Protocol TCP `
    -LocalPort 8080 `
    -Action Allow
```

**حظر برنامج بالكامل:**
```powershell
New-NetFirewallRule `
    -DisplayName "Block Notepad Internet" `
    -Direction Outbound `
    -Program "C:\Windows\System32\notepad.exe" `
    -Action Block
```

**حذف قاعدة:**
```powershell
Remove-NetFirewallRule -DisplayName "Allow HTTP 8080"
```

> 📚 **مرجع:** [Microsoft - NetFirewallRule](https://learn.microsoft.com/en-us/powershell/module/netsecurity/new-netfirewallrule)

#### 18.2. حظر الاتصال الصادر الافتراضي (Whitelist Mode)

> 🔴 **تحذير:** هذا الوضع يحظر كل اتصال صادر ما لم تسمح به صراحةً. قد يؤثر على Windows Update.

```powershell
# تغيير السياسة الافتراضية للـ Outbound إلى Block
Set-NetFirewallProfile -Profile Domain,Public,Private -DefaultOutboundAction Block

# السماح لـ Windows Update
New-NetFirewallRule -DisplayName "Allow Windows Update" -Direction Outbound -RemoteAddress WindowsUpdate -Action Allow

# السماح لـ DNS
New-NetFirewallRule -DisplayName "Allow DNS" -Direction Outbound -Protocol UDP -RemotePort 53 -Action Allow

# العودة للوضع الافتراضي
Set-NetFirewallProfile -Profile Domain,Public,Private -DefaultOutboundAction Allow
```

#### 18.3. تحليل القواعد الحالية

```powershell
# عرض جميع قواعد الـ Inbound النشطة
Get-NetFirewallRule -Direction Inbound -Enabled True | 
    Select-Object DisplayName, Action, Profile

# البحث عن قواعد لبرنامج معين
Get-NetFirewallRule | Where-Object {$_.DisplayName -like "*Chrome*"}

# تصدير جميع القواعد
netsh advfirewall export "C:\firewall_backup.wfw"

# استيراد قواعد محفوظة
netsh advfirewall import "C:\firewall_backup.wfw"
```

### الجزء التاسع عشر: Event Viewer — كشف الاختراق والمشاكل

> 🟡 **المستوى:** متقدم
> **متطلب سابق:** الجزء الثامن عشر
> **تحذير ما قبل التنفيذ:** [ ] فهمت معنى Event IDs المهمة

#### 19.1. أهم قنوات السجل

| القناة | المسار | الاستخدام |
|--------|--------|-----------|
| System | Windows Logs → System | أخطاء النظام والخدمات |
| Security | Windows Logs → Security | تسجيل الدخول والصلاحيات |
| Application | Windows Logs → Application | أخطاء البرامج |
| PowerShell | Applications and Services → PowerShell | تتبع الأوامر المنفذة |

#### 19.2. Event IDs المهمة للأمن

| Event ID | المعنى | خطورة |
|----------|--------|-------|
| 4624 | تسجيل دخول ناجح | 🟢 طبيعي |
| 4625 | فشل محاولة دخول | 🟡 مراقبة |
| 4648 | تسجيل دخول بصلاحيات مختلفة | 🟡 مراقبة |
| 4698 | إنشاء Scheduled Task جديد | 🔴 خطر محتمل |
| 4720 | إنشاء حساب مستخدم جديد | 🔴 خطر محتمل |
| 4732 | إضافة مستخدم لمجموعة Administrators | 🔴 خطر عالٍ |
| 7045 | تثبيت خدمة جديدة | 🔴 خطر محتمل |

> 📚 **مرجع:** [Microsoft - Security Events](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/security-auditing-overview)

#### 19.3. البحث المتقدم في السجلات

**البحث عن محاولات دخول فاشلة:**
```powershell
Get-WinEvent -FilterHashtable @{
    LogName = 'Security'
    Id = 4625
    StartTime = (Get-Date).AddDays(-7)
} | Select-Object TimeCreated, Message | Format-List
```

**البحث عن Scheduled Tasks الجديدة:**
```powershell
Get-WinEvent -FilterHashtable @{
    LogName = 'Security'
    Id = 4698
} | Select-Object -First 20 TimeCreated, Message
```

**تصدير السجل للتحليل:**
```powershell
wevtutil epl Security "C:\Logs\Security_Export.evtx"
```

---


#### أوامر CLI إضافية مُدمجة من الموسوعة



##### Get-WinEvent — أخطاء آخر 24 ساعة

> **الفئة:** System Monitoring & Logging · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator (لسجل Security)

يسحب أحداث الأخطاء والحرجة من سجل النظام بتصفية سريعة.

**الأمر:**

```powershell
Get-WinEvent -FilterHashtable @{LogName='System';Level=1,2;StartTime=(Get-Date).AddDays(-1)} | Select TimeCreated,Id,ProviderName,Message -First 20
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** FilterHashtable أسرع بكثير من Where-Object.
- **أمثلة أو أوامر مرتبطة:**
  - `Get-WinEvent -ListLog * | Sort RecordCount -Desc | Select -First 5`
- **النتيجة:** قائمة أحداث الأخطاء.
- **الفائدة:** معرفة سبب الانهيارات وإعادة التشغيل.
- **التوافق:** PowerShell 2+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.diagnostics/get-winevent>

##### wevtutil — تصدير وتفريغ السجلات

> **الفئة:** System Monitoring & Logging · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

استعلام وتصدير ومسح سجلات الأحداث من CMD.

**الأمر:**

```bat
wevtutil qe System /c:10 /rd:true /f:text
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** epl لتصدير سجل كامل.
- **أمثلة أو أوامر مرتبطة:**
  - `wevtutil epl System %TEMP%\system.evtx`
  - `wevtutil el`
- **النتيجة:** آخر 10 أحداث نصيًا.
- **الفائدة:** أرشفة السجلات قبل الصيانة.
- **التوافق:** Windows Vista+
- **التراجع/الإزالة:** سجل cl لا يُتراجع عنه — صدّر أولًا
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/wevtutil>

---

## المسار 6: الإصلاح والصيانة

> إصلاح النظام والإقلاع وWindows Update وملفات ISO

### الجزء الثاني عشر: حل المشكلات الشائعة

> 🟡 **المستوى:** متوسط → متقدم
> **متطلب سابق:** الجزء الحادي عشر

#### 12.1. إصلاح ملفات النظام (Offline)

**الإعداد:**
1. أقلع من USB تثبيت Windows → Repair your computer → Troubleshoot → CMD
2. حدد حرف قرص Windows (استخدم `diskpart` ثم `list vol` للتأكد، لنفترض أنه D:)

**الأوامر:**
```cmd
# الفحص الأساسي
sfc /scannow /offbootdir=D:\ /offwindir=D:\Windows

# إذا فشل، استخدم DISM
DISM /Image:D:\ /Cleanup-Image /RestoreHealth /Source:E:\sources\install.wim
```
> 💡 **E:** هو حرف فلاشة التثبيت.
> 📚 **مرجع:** [Microsoft - SFC](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sfc)

#### 12.2. إعادة بناء Bootloader

**لحل "No Boot Device Found":**
```cmd
bootrec /fixmbr
bootrec /fixboot
bcdboot D:\Windows /s S: /f ALL
```
> 💡 **S:** هو حرف قسم EFI (استخدم `diskpart` لتحديده).
> 📚 **مرجع:** [Microsoft - Bootrec](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/bootsect-command-line-options)

#### 12.3. حل مشكلة 100% Disk Usage

**السبب الأول: تعريف AHCI قديم**
```
المسار: HKEY_LOCAL_MACHINE\System\CurrentControlSet\Enum\PCI\...\Device Parameters\Interrupt Management\MessageSignaledInterruptProperties
القيمة: MSISupported (DWORD) = 1
```

**السبب الثاني: فهرس البحث تالف**
1. احذف محتويات: `C:\ProgramData\Microsoft\Search\Data\Applications\Windows`
2. أعد تشغيل خدمة `WSearch`

#### 12.4. تحليل الشاشة الزرقاء (BSOD)

**الأدوات:** BlueScreenView أو WhoCrashed

| الملف المتسبب | المشكلة | الحل |
|--------------|---------|-------|
| `ntoskrnl.exe` | RAM أو حرارة | فحص الذاكرة، تنظيف المروحة |
| `nvlddmkm.sys` | تعريف NVIDIA | إزالة بالكامل عبر DDU في الوضع الآمن |
| `atikmpag.sys` | تعريف AMD | إزالة بالكامل عبر DDU في الوضع الآمن |
| `dxgmms2.sys` | DirectX/GPU | تحديث التعريفات |

> 📚 **مرجع:** [Microsoft - Bug Check Code Reference](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/bug-check-code-reference2)


#### أوامر CLI إضافية مُدمجة من الموسوعة



##### w32tm — فحص ومزامنة الوقت

> **الفئة:** Windows Troubleshooting & Repair · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator (للمزامنة)

يفحص مصدر الوقت ويزامن الساعة؛ خطأ الوقت يكسر شهادات HTTPS وتسجيل الدخول.

**الأمر:**

```bat
w32tm /query /status
```

- **المتطلبات:** خدمة Windows Time مفعّلة
- **طريقة الاستخدام:** للإصلاح: w32tm /resync
- **أمثلة أو أوامر مرتبطة:**
  - `w32tm /resync`
  - `w32tm /query /peers`
- **النتيجة:** مصدر الوقت وآخر مزامنة.
- **الفائدة:** أخطاء شهادة أمنية بسبب ساعة خاطئة.
- **التوافق:** Windows XP+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/w32tm>

##### أحداث الإطفاء المفاجئ والشاشة الزرقاء

> **الفئة:** Windows Troubleshooting & Repair · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يجلب Kernel-Power 41 (إطفاء غير نظيف) وBugCheck 1001 من سجل النظام.

**الأمر:**

```powershell
Get-WinEvent -FilterHashtable @{LogName='System';Id=41,1001} -MaxEvents 10 | Select TimeCreated,Id,Message
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** إن لم توجد أحداث يظهر خطأ «No events were found» وهذا طبيعي.
- **النتيجة:** أحدث الأحداث بتواريخها.
- **الفائدة:** معرفة متى وكيف انهار الجهاز.
- **التوافق:** Windows Vista+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.diagnostics/get-winevent>

##### Checkpoint-Computer — نقطة استعادة قبل أي تعديل

> **الفئة:** Windows Troubleshooting & Repair · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

ينشئ نقطة استعادة من الطرفية؛ الخطوة الأولى قبل أي أمر تعديل في الموسوعة.

**الأمر:**

```powershell
Checkpoint-Computer -Description "Before tweak" -RestorePointType MODIFY_SETTINGS
```

- **المتطلبات:** حماية النظام (System Protection) مفعّلة على C:
- **طريقة الاستخدام:** افتراضيًا نقطة واحدة كل 24 ساعة. العرض: Get-ComputerRestorePoint.
- **أمثلة أو أوامر مرتبطة:**
  - `Get-ComputerRestorePoint`
  - `Enable-ComputerRestore -Drive C:\`
- **النتيجة:** نقطة استعادة جديدة.
- **الفائدة:** شبكة أمان قبل تغيير السجل أو الخدمات.
- **التوافق:** Windows PowerShell 5.1 (غير متاح في PowerShell 7)
- **التراجع/الإزالة:** Restore-Computer -RestorePoint <رقم> (PowerShell 5.1)
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.management/checkpoint-computer>

##### reagentc /info — حالة بيئة الاسترداد

> **الفئة:** Windows Troubleshooting & Repair · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** Administrator

يفحص هل WinRE مفعّل وأين ملفه؛ ضروري لإصلاح الإقلاع ولـ shutdown /r /o.

**الأمر:**

```bat
reagentc /info
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** للتفعيل: reagentc /enable
- **أمثلة أو أوامر مرتبطة:**
  - `reagentc /enable`
  - `reagentc /disable`
- **النتيجة:** Windows RE status: Enabled/Disabled.
- **الفائدة:** تشخيص لماذا لا تعمل خيارات الاسترداد.
- **التوافق:** Windows Vista+
- **التراجع/الإزالة:** reagentc /disable
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/reagentc>

---

### الجزء العشرون: إصلاح مشاكل Windows Update

> 🟡 **المستوى:** متوسط → متقدم
> **متطلب سابق:** الجزء التاسع عشر
> **تحذير ما قبل التنفيذ:** [ ] أخذت نسخة من النظام | [ ] يمكنني العمل بدون تحديثات مؤقتاً

#### 20.1. أداة Windows Update Troubleshooter يدوياً

```powershell
# إيقاف خدمات Update
Stop-Service wuauserv, cryptSvc, bits, msiserver -Force

# مسح ذاكرة التخزين المؤقت للتحديثات
Remove-Item "C:\Windows\SoftwareDistribution" -Recurse -Force
Remove-Item "C:\Windows\System32\catroot2" -Recurse -Force

# إعادة تشغيل الخدمات
Start-Service wuauserv, cryptSvc, bits, msiserver
```

> 📚 **مرجع:** [Microsoft - Windows Update Troubleshooter](https://support.microsoft.com/en-us/windows/troubleshoot-problems-updating-windows-188c2b0f-10a7-72f6-7a74-0f8500033f9f)

#### 20.2. DISM المتقدم

```cmd
# فحص صحة الصورة
DISM /Online /Cleanup-Image /CheckHealth

# فحص شامل (أبطأ)
DISM /Online /Cleanup-Image /ScanHealth

# إصلاح من الإنترنت
DISM /Online /Cleanup-Image /RestoreHealth

# إصلاح من ملف ISO (بدون إنترنت)
DISM /Online /Cleanup-Image /RestoreHealth /Source:E:\sources\install.wim /LimitAccess
```

> 📚 **مرجع:** [Microsoft - DISM](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/repair-a-windows-image)

#### 20.3. إعادة تسجيل مكونات Windows Update

```cmd
regsvr32 wuapi.dll
regsvr32 wuaueng.dll
regsvr32 wuaueng1.dll
regsvr32 wucltui.dll
regsvr32 wups.dll
regsvr32 wups2.dll
regsvr32 wuweb.dll
```

#### 20.4. إصلاح تفعيل Windows

**فحص حالة التفعيل:**
```cmd
slmgr /xpr
```

**إعادة تفعيل بالمفتاح:**
```cmd
slmgr /ipk XXXXX-XXXXX-XXXXX-XXXXX-XXXXX
slmgr /ato
```

**إعادة تعيين حالة التفعيل (لإصلاح Digital License):**
```cmd
# عبر الإعدادات: Settings → System → Activation → Troubleshoot
```

> 📚 **مرجع:** [Microsoft - Activation](https://support.microsoft.com/en-us/windows/activate-windows-c39005d4-95ee-40d8-bf91-6b6c5579d7ed)


#### أوامر CLI إضافية مُدمجة من الموسوعة



##### DISM — تنظيف مخزن المكوّنات

> **الفئة:** System Optimization & Performance · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** Administrator

يحلّل WinSxS ويزيل نسخ التحديثات القديمة لتحرير مساحة.

**الأمر:**

```bat
DISM /Online /Cleanup-Image /AnalyzeComponentStore
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** إن أوصى التحليل: DISM /Online /Cleanup-Image /StartComponentCleanup
- **أمثلة أو أوامر مرتبطة:**
  - `DISM /Online /Cleanup-Image /StartComponentCleanup`
- **النتيجة:** تقرير بحجم المخزن وتوصية.
- **الفائدة:** تحرير جيجابايتات بأمان.
- **التوافق:** Windows 8.1+
- **التراجع/الإزالة:** لا رجوع لإزالة التحديثات القديمة
- **المرجع:** <https://learn.microsoft.com/windows-hardware/manufacture/desktop/clean-up-the-winsxs-folder>

##### هل ينتظر الجهاز إعادة تشغيل؟

> **الفئة:** Windows Troubleshooting & Repair · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يفحص مفاتيح السجل التي يضعها Windows Update والمثبّتات عند انتظار إعادة تشغيل.

**الأمر:**

```powershell
Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending'
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** True يعني مطلوب إعادة تشغيل. فحص إضافي أدناه.
- **أمثلة أو أوامر مرتبطة:**
  - `Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired'`
- **النتيجة:** True/False.
- **الفائدة:** لماذا فشل تحديث أو تثبيت برنامج قبل إعادة التشغيل.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** غير مطلوب
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.management/test-path>

##### Get-WindowsUpdateLog — سجل Windows Update قابل للقراءة

> **الفئة:** Windows Troubleshooting & Repair · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

يحوّل أثر ETL للتحديثات إلى ملف نصي.

**الأمر:**

```powershell
Get-WindowsUpdateLog -LogPath $env:USERPROFILE\WU.log
```

- **المتطلبات:** إنترنت (يحمّل رموز من Microsoft)
- **طريقة الاستخدام:** ابحث في الملف عن FATAL أو 0x8 لأكواد الخطأ.
- **النتيجة:** ملف WU.log.
- **الفائدة:** معرفة سبب فشل تحديث معيّن.
- **التوافق:** Windows 10+
- **التراجع/الإزالة:** احذف الملف
- **المرجع:** <https://learn.microsoft.com/powershell/module/windowsupdate/get-windowsupdatelog>

---

### الجزء الحادي والعشرون: بناء Windows Custom ISO

> 🔴 **المستوى:** متقدم
> **متطلب سابق:** الجزء العشرون
> **تحذير ما قبل التنفيذ:** [ ] لدي خبرة في تثبيت Windows | [ ] أستخدم بيئة اختبار (VM) أولاً

#### ⚠️ تحذيرات قانونية وتقنية مهمة — اقرأها قبل المتابعة

> 🔴 **الجانب القانوني:**
> - بناء Custom ISO للاستخدام **الشخصي فقط** على جهازك المرخص مقبول في معظم الحالات.
> - **توزيع** أي ISO مُعدَّل يحتوي على ملفات Windows — حتى بدون مفتاح تفعيل — ينتهك اتفاقية ترخيص Microsoft (EULA) ويُعرّضك للمسؤولية القانونية.
> - أجهزة **OEM** (التي تشتريها مع Windows مُثبتاً): الترخيص مرتبط بالجهاز. بناء ISO مُعدَّل وتثبيته على جهاز آخر انتهاك للترخيص حتى لو امتلكت المفتاح.

> 🔴 **الجانب التقني:**
> - إزالة مكونات بعينها (مثل Servicing Stack أو Update Components) قد تمنع **التحديثات الأمنية المستقبلية** من التثبيت، مما يُعرّض جهازك لثغرات غير مُصلحة.
> - بعض التحديثات التراكمية (Cumulative Updates) تفشل إذا كانت مكونات النظام الأساسية مُزالة، وقد يتطلب الأمر إعادة تثبيت كاملة.
> - ISO المُخصص لا يُعدّ بيئة مدعومة من Microsoft للدعم الفني.

> 💡 **البديل الأكثر أماناً:** استخدم الجزء 8 (تعطيل الخدمات) والجزء 7 (Group Policy) لتحقيق تجربة خالية من الانتفاخ دون المساس بملفات النظام الأساسية.

#### 21.1. الأدوات المطلوبة

- **NTLite** (للتخصيص)
- **Windows ADK** (للتقييم)
- **Rufus** (لإنشاء الفلاشة)

> 📚 **مرجع:** [NTLite Documentation](https://www.ntlite.com/)

#### 21.2. الخطوات

1. **الإزالة (Remove):** احذف Cortana، Telemetry، Xbox Apps، Mixed Reality
2. **الدمج (Integrate):** أضف التعريفات والبرامج الأساسية (Chrome، Office)
3. **التثبيت الصامت (Unattended):** املأ بيانات المستخدم مسبقًا لتجاوز أسئلة OOBE

> ⚠️ **تحذير:** إزالة مكونات أساسية قد يؤدي إلى عدم استقرار. اختبر في VM قبل التثبيت على الجهاز الرئيسي.

---

## المسار 7: الأنظمة الافتراضية

> WSL2 وHyper-V وWindows Sandbox

### الجزء الثالث عشر: WSL2 — Linux داخل Windows

> 🟢 **المستوى:** متقدم
> **متطلب سابق:** الجزء الثاني عشر
> **تحذير ما قبل التنفيذ:** [ ] تفعيل Virtualization في BIOS | [ ] Windows 10 2004+ أو Windows 11

> 🟢 **ما هو WSL2؟** نظام Linux حقيقي يعمل داخل Windows بدون برامج افتراضية ثقيلة، يشارك الملفات والشبكة مع Windows بسلاسة.

#### 13.1. التثبيت والإعداد الأساسي

**التثبيت بأمر واحد (Windows 10 2004+ / Windows 11):**
```powershell
# يثبت WSL2 + Ubuntu افتراضياً
wsl --install
```

**اختيار توزيعة معينة:**
```powershell
# عرض التوزيعات المتاحة
wsl --list --online

# تثبيت توزيعة محددة
wsl --install -d Debian
wsl --install -d kali-linux
```

**تحديد WSL2 كإصدار افتراضي:**
```powershell
wsl --set-default-version 2
```

**التحقق من الإصدار:**
```powershell
wsl --list --verbose
```
> 💡 يجب أن يظهر `VERSION 2` بجانب كل توزيعة.
> 📚 **مرجع:** [Microsoft - WSL](https://learn.microsoft.com/en-us/windows/wsl/)

#### 13.2. الوصول للملفات بين النظامين

**الوصول لملفات Windows من داخل Linux:**
```bash
# محركات Windows موجودة في /mnt/
ls /mnt/c/Users/اسم_المستخدم/Desktop
cd /mnt/d/Projects
```

**الوصول لملفات Linux من Windows:**
```
\\wsl$\Ubuntu\home\اسم_المستخدم\
```
> 💡 يمكنك فتح المجلد في Explorer مباشرةً. أو من داخل Linux: `explorer.exe .`

**فتح مجلد Linux في VS Code:**
```bash
# من داخل WSL terminal
code .
```

#### 13.3. ضبط أداء WSL2

**تحديد حد استخدام الموارد** — أنشئ ملف `.wslconfig` في مجلد المستخدم `C:\Users\اسم_المستخدم\`:
```ini
[wsl2]
# الحد الأقصى للذاكرة (افتراضياً: 50% من RAM)
memory=8GB

# عدد أنوية المعالج (افتراضياً: كل الأنوية)
processors=4

# مساحة الـ Swap
swap=2GB

# تعطيل Swap تماماً
# swap=0

# تفعيل دعم GPU (للذكاء الاصطناعي والمهام الثقيلة)
gpuSupport=true
```
> ⚠️ يتطلب إعادة تشغيل WSL بعد التعديل: `wsl --shutdown` ثم `wsl`
> 📚 **مرجع:** [Microsoft - WSL Config](https://learn.microsoft.com/en-us/windows/wsl/wsl-config)

#### 13.4. أوامر WSL المهمة

```powershell
# إيقاف تشغيل جميع توزيعات Linux
wsl --shutdown

# تصدير توزيعة كنسخة احتياطية
wsl --export Ubuntu "D:\Ubuntu_backup.tar"

# استيراد توزيعة من نسخة احتياطية
wsl --import Ubuntu "D:\WSL\Ubuntu" "D:\Ubuntu_backup.tar"

# حذف توزيعة
wsl --unregister Ubuntu

# تشغيل أمر Linux مباشرة من PowerShell
wsl ls -la /home
```

#### 13.5. تشغيل Docker داخل WSL2

```powershell
# تثبيت Docker Desktop مع تفعيل WSL2 Backend
# من إعدادات Docker Desktop: Settings → General → Use WSL 2 based engine ✅
```

**من داخل WSL terminal:**
```bash
# التحقق من عمل Docker
docker run hello-world

# تشغيل خادم ويب
docker run -d -p 8080:80 nginx
# ثم افتح المتصفح على: http://localhost:8080
```
> 💡 الشبكة مشتركة بين Windows وWSL2، أي خدمة على `localhost` داخل Linux متاحة من Windows أيضاً.

### الجزء الثالث عشر — ملحق: مشاكل WSL2 الشائعة وحلولها

> 💡 هذا القسم يُكمل الجزء 13 ويُركز على حل المشاكل العملية التي يواجهها المستخدمون.

#### م.13.1. مشاكل التثبيت والإقلاع

| المشكلة | السبب المحتمل | الحل |
|---------|--------------|------|
| `Error: 0x80370102` عند تشغيل WSL | Virtualization معطل في BIOS | فعّل Intel VT-x أو AMD-V في BIOS |
| `Error: 0x80004005` | نسخة Windows قديمة | حدّث إلى Windows 10 2004+ |
| `WslRegisterDistribution failed` | WSL2 kernel غير مُثبت | `wsl --update` ثم `wsl --shutdown` |
| التوزيعة لا تظهر في القائمة | تثبيت معطوب | `wsl --unregister Ubuntu` ثم أعد التثبيت |
| WSL يفتح ثم يُغلق فوراً | ملف `.wslconfig` تالف | احذف `.wslconfig` مؤقتاً واختبر |

#### م.13.2. مشاكل الأداء

**بطء القراءة/الكتابة مع ملفات Windows:**
```bash
# المشكلة: الوصول لـ /mnt/c/ بطيء جداً لأنه عبر 9P protocol
# الحل: ضع ملفات المشروع داخل نظام ملفات Linux نفسه
cd ~/projects    # داخل WSL — أداء أمثل
# وليس
cd /mnt/c/Users/username/projects  # بطيء للملفات الكثيرة
```

**WSL يستهلك RAM كبيراً:**
```ini
# أنشئ أو عدّل C:\Users\اسم_المستخدم\.wslconfig
[wsl2]
memory=4GB        # حدد الحد الأقصى
processors=2      # حدد عدد الأنوية
swap=0            # أوقف الـ swap إذا RAM كافٍ
```

**WSL لا يُحرر الذاكرة بعد العمل:**
```powershell
# أوقف WSL لتحرير الذاكرة فوراً
wsl --shutdown
```

#### م.13.3. مشاكل الشبكة

**WSL لا يصل للإنترنت:**
```bash
# داخل WSL، فحص DNS
cat /etc/resolv.conf
# إذا كانت nameserver خاطئة، أنشئ ملف resolv.conf يدوياً
echo "nameserver 8.8.8.8" | sudo tee /etc/resolv.conf
```

**الخدمات داخل WSL غير متاحة من Windows:**
```bash
# أوجد IP الحالي لـ WSL
hostname -I

# الخدمة على port 3000 داخل WSL متاحة من Windows على:
# http://localhost:3000 (يعمل تلقائياً في WSL2)
```

**مشكلة Firewall يحجب WSL:**
```powershell
# من PowerShell كمسؤول — السماح لـ WSL عبر الـ Firewall
New-NetFirewallRule -DisplayName "WSL2 Access" -Direction Inbound `
    -InterfaceAlias "vEthernet (WSL)" -Action Allow
```

#### م.13.4. مشاكل متنوعة

**تعارض ساعة الجهاز بعد إيقاف/تشغيل:**
```bash
# داخل WSL
sudo hwclock -s
```

**نسيت كلمة مرور root في WSL:**
```powershell
# من PowerShell
ubuntu config --default-user root
# الآن ادخل WSL وغيّر كلمة المرور
wsl
passwd اسم_المستخدم
# ثم أعد المستخدم الافتراضي
ubuntu config --default-user اسم_المستخدم
```

### الجزء الرابع عشر: Hyper-V وبيئات الاختبار

> 🟡 **المستوى:** متقدم
> **متطلب سابق:** الجزء الثالث عشر
> **تحذير ما قبل التنفيذ:** [ ] Windows Pro/Enterprise | [ ] تفعيل Virtualization في BIOS | [ ] 8GB+ RAM

> 🟡 **المتطلبات:** Windows 10/11 Pro أو Enterprise — غير متاح في Home.

#### 14.1. تفعيل Hyper-V

```powershell
# تفعيل Hyper-V من PowerShell (كمسؤول)
Enable-WindowsOptionalFeature -Online -FeatureName Microsoft-Hyper-V -All
```

أو عبر لوحة التحكم:
```
Control Panel → Programs → Turn Windows features on or off → Hyper-V ✅
```
> ⚠️ يتطلب إعادة تشغيل. تأكد من تفعيل Virtualization في BIOS أولاً.
> 📚 **مرجع:** [Microsoft - Hyper-V](https://learn.microsoft.com/en-us/virtualization/hyper-v-on-windows/)

#### 14.2. إنشاء جهاز افتراضي (VM)

**الطريقة السريعة عبر PowerShell:**
```powershell
# إنشاء VM جديد
New-VM -Name "TestVM" -MemoryStartupBytes 4GB -Generation 2 -SwitchName "Default Switch"

# إضافة قرص افتراضي
New-VHD -Path "D:\VMs\TestVM.vhdx" -SizeBytes 60GB -Dynamic
Add-VMHardDiskDrive -VMName "TestVM" -Path "D:\VMs\TestVM.vhdx"

# تشغيل الـ VM
Start-VM -Name "TestVM"
```

**نصائح الإعداد:**
| الإعداد | القيمة الموصى بها | السبب |
|---------|-----------------|-------|
| Generation | 2 (UEFI) | أحدث وأسرع |
| RAM | Dynamic (2-8GB) | توفير الموارد |
| CPU | 2-4 Cores | حسب الاستخدام |
| VHD | Dynamic VHDX | توسع تلقائي |

#### 14.3. Checkpoint (نقطة استعادة للـ VM)

```powershell
# إنشاء Checkpoint
Checkpoint-VM -Name "TestVM" -SnapshotName "قبل_التجربة"

# العودة لـ Checkpoint
Restore-VMCheckpoint -Name "قبل_التجربة" -VMName "TestVM"

# حذف Checkpoint
Remove-VMCheckpoint -VMName "TestVM" -Name "قبل_التجربة"
```
> 💡 **الاستخدام الأمثل:** أنشئ Checkpoint قبل تجربة أي برنامج مجهول أو تعديل خطير، فإذا حدثت مشكلة ترجع بنقرة واحدة.

#### 14.4. مشاركة الملفات مع الـ VM

```powershell
# مشاركة مجلد من Windows للـ VM
Set-VMEnhancedSessionTransportType -VMName "TestVM" -TransportType HvSocket

# من داخل الـ VM: خدمة RDP المحسّنة تتيح:
# - نسخ لصق الملفات مباشرة
# - مشاركة الكليبورد
# - تحويل الصوت
```

#### م.14.1. مشاكل Hyper-V الشائعة وحلولها

| المشكلة | السبب المحتمل | الحل |
|---------|--------------|------|
| `Hyper-V cannot be installed: Virtualization is disabled` | Virtualization معطل في BIOS | فعّل Intel VT-x أو AMD-V وSLAT في BIOS |
| الـ VM لا يبدأ بعد إنشائه | لا توجد صورة تثبيت (ISO) | أضف ISO عبر Settings → DVD Drive |
| بطء شديد في الـ VM | Dynamic Memory يأخذ RAM كثيراً | خصص RAM ثابت (Static) بدلاً من Dynamic |
| لا يظهر Hyper-V في Windows Features | نسخة Home | استخدم السكربت في القسم 7.1 أو انتقل لـ Windows Sandbox |
| `Boot failure: no boot device` في الـ VM | تسلسل إقلاع خاطئ | VM Settings → Firmware → Boot order → ضع DVD أولاً |
| الـ VM يستهلك قرص كبير جداً | VHD Checkpoints متراكمة | احذف الـ Checkpoints القديمة وادمج القرص |

### الجزء الخامس عشر: Windows Sandbox

> 🟢 **المستوى:** متوسط → متقدم
> **متطلب سابق:** الجزء الرابع عشر
> **تحذير ما قبل التنفيذ:** [ ] Windows Pro/Enterprise | [ ] تفعيل Virtualization في BIOS

> 🟢 **ما هو؟** Windows مصغّر يعمل في ثوانٍ، معزول تماماً. عند الإغلاق يُمحى كل شيء.

#### 15.1. التفعيل

```powershell
Enable-WindowsOptionalFeature -Online -FeatureName "Containers-DisposableClientVM"
```

أو: `Turn Windows features on or off → Windows Sandbox ✅`

> 🔴 **المتطلبات:** Windows 10/11 Pro أو Enterprise | تفعيل Virtualization في BIOS
> 📚 **مرجع:** [Microsoft - Windows Sandbox](https://learn.microsoft.com/en-us/windows/security/threat-protection/windows-sandbox/windows-sandbox-overview)

#### 15.2. تخصيص Sandbox بملف إعداد (.wsb)

أنشئ ملفاً باسم `sandbox.wsb`:
```xml
<Configuration>
  <!-- مشاركة مجلد من Windows -->
  <MappedFolders>
    <MappedFolder>
      <HostFolder>C:\Tools</HostFolder>
      <SandboxFolder>C:\SharedTools</SandboxFolder>
      <ReadOnly>true</ReadOnly>
    </MappedFolder>
  </MappedFolders>

  <!-- تشغيل أمر عند البدء -->
  <LogonCommand>
    <Command>C:\SharedTools\setup.bat</Command>
  </LogonCommand>

  <!-- إعدادات اختيارية -->
  <Networking>Default</Networking>
  <vGPU>Enable</vGPU>
  <MemoryInMB>4096</MemoryInMB>
</Configuration>
```

انقر نقراً مزدوجاً على الملف لتشغيل Sandbox بهذه الإعدادات.

#### 15.3. حالات الاستخدام المثالية

| الحالة | لماذا Sandbox؟ |
|--------|----------------|
| تجربة برنامج مجهول المصدر | يُمحى بعد الإغلاق، لا أثر على النظام |
| فتح ملف مشبوه | عزل تام، حتى لو كان فيروساً |
| اختبار سكربت PowerShell | لا خطر على النظام الحقيقي |
| تجربة إعدادات Windows | تجديد كامل في كل مرة |

---

## المسار 8: أسرار Windows 11

> VBS وRecall وViVeTool وميزات 24H2/25H2

### الجزء السادس والعشرون: أسرار Windows 11 الحصرية

> 🟡 **المستوى:** متقدم
> **متطلب سابق:** الجزء العاشر
> **تحذير ما قبل التنفيذ:** [ ] أفهم أن هذه التعديلات تقلل من الحماية | [ ] جهازي ليس في بيئة عمل/شركة

#### 26.1. تعطيل VBS/HVCI

> 🟡 **مستوى الأمان:** متوسط.
> **الآلية:** Virtualization Based Security - يُشغّل جزءاً من Windows في بيئة افتراضية معزولة للحماية، لكنه يسرق 5-15% من أداء المعالج والذاكرة. [^26^]

**التحقق:**

```cmd
msinfo32
```

ابحث عن "Virtualization-based security" - إذا كانت "Running" فهي تؤثر على الأداء.

**تعطيله:**

```
Settings ← Privacy & Security ← Windows Security 
← Device Security ← Core Isolation ← Memory Integrity ← Off
```

ثم أعد التشغيل.

> ⚠️ **متوسط** - يُقلّل الحماية قليلاً لكن تأثيره على الأداء كبير جداً خاصة في الألعاب.

#### 26.2. تعطيل Smart App Control

> 🟡 **مستوى الأمان:** متوسط.
> **الآلية:** ميزة Windows 11 تفحص كل تطبيق تشغّله عبر الإنترنت قبل السماح له، مما يُضيف تأخيراً.

```
Windows Security ← App & Browser Control ← Smart App Control ← Off
```

> ⚠️ **متوسط** - تأكد من ثقتك بالبرامج التي تستخدمها.

#### 26.3. تعطيل Recall (Windows 11 24H2)

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** ميزة تأخذ screenshots مستمرة لكل ما تفعله على جهازك، تستهلك موارد ضخمة.

```
Settings ← Privacy & Security ← Recall & snapshots ← Off
```

> ✅ **آمن وضروري** - عطّله فوراً.

#### 26.4. Windows Subsystem for Android (WSA) — التحكم المتقدم

> 🟡 **مستوى الأمان:** متوسط.
> **الآلية:** WSA يُشغّل بيئة Android كاملة داخل Windows 11 عبر طبقة Hyper-V خفيفة. يستهلك بشكل صامت ~1-2GB RAM حتى عند عدم الاستخدام، ويمكن تحسين أداءه وتقليل استهلاكه.

**إدارة WSA:**

```powershell
# فحص حالة WSA
Get-AppxPackage MicrosoftCorporationII.WindowsSubsystemForAndroid

# إيقاف WSA عند عدم الاستخدام (لتوفير RAM)
# من شريط المهام: Windows Subsystem for Android → Turn off

# تفعيل وضع المطور في WSA (ADB)
# WSA Settings → Developer → Developer Mode: On
adb connect 127.0.0.1:58526
adb devices
```

**تحسين أداء WSA:**

```
WSA Settings → Performance mode: Continuous (للاستخدام المكثف)
                               أو On demand (لتوفير الموارد)
```

| الإعداد | القيمة | التأثير |
|---------|--------|---------|
| Performance mode | Continuous | بدء تطبيقات Android فوري |
| Performance mode | On demand | توفير ~1.5GB RAM عند الخمول |
| Subsystem resources | Enabled only when needed | توفير موارد الخلفية |

> ⚠️ **ملاحظة:** WSA لم يعد مدعوماً رسمياً من Microsoft بعد مارس 2025 لكنه لا يزال يعمل على الأجهزة المُثبَّت عليها مسبقاً.
> 📚 **مرجع:** [Microsoft - Windows Subsystem for Android](https://learn.microsoft.com/en-us/windows/android/wsa/)

#### 26.5. إعدادات TPM 2.0 المتقدمة

> 🟡 **مستوى الأمان:** متوسط — لا تُغيّر إلا إذا فهمت التأثير.
> **الآلية:** TPM 2.0 (Trusted Platform Module) هو شريحة أمان تُخزّن مفاتيح التشفير وتضمن سلامة إقلاع النظام. يمكن إدارته والتحكم فيه بشكل متقدم لتحسين الأداء وحل مشاكل BitLocker.

**التحقق من حالة TPM:**

```cmd
:: فحص TPM عبر CMD
tpm.msc
```

```powershell
# أو عبر PowerShell
Get-Tpm | Select-Object TpmPresent, TpmReady, TpmEnabled, TpmActivated, TpmOwned, RestartPending
```

**مسح TPM (في حالات محددة):**

```powershell
# ⚠️ تحذير: هذا سيُلغي BitLocker إذا كان مُفعَّلاً!
# احفظ مفتاح الاسترداد أولاً:
manage-bde -protectors -get C:

# مسح TPM (يتطلب إعادة تشغيل)
Initialize-Tpm -AllowClear -AllowPhysicalPresence
```

**تشخيص مشاكل TPM في Windows 11:**

| المشكلة | الأمر التشخيصي | الحل |
|---------|----------------|------|
| TPM لا يظهر | `tpm.msc` | تفعيل fTPM/PTT في BIOS |
| خطأ "TPM is not ready" | `Get-Tpm` | تحديث firmware اللوحة الأم |
| TPM يُعيق الأداء | Event Viewer → System → TPM | تعطيل TPM attestation في GPO |

```
GPO: Computer Configuration → Windows Settings → Security Settings
     → Public Key Policies → Certificate Services Client - Auto-Enrollment
     → تعطيل Enroll certificates automatically
```

> 📚 **مرجع:** [Microsoft - TPM Fundamentals](https://learn.microsoft.com/en-us/windows/security/hardware-security/tpm/tpm-fundamentals)

#### 26.6. Task Manager الجديد (Windows 11 24H2) — الميزات المخفية

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** Task Manager في Windows 11 24H2 أُعيد بناؤه بالكامل بـ WinUI 3 مع إضافة ميزات تشخيصية عميقة غير موجودة في الإصدارات السابقة.

**الميزات الجديدة الحصرية في 24H2:**

```
Task Manager → Efficiency mode (وضع الكفاءة):
→ انقر يمين على أي عملية → Efficiency mode
→ يُخفّض الأولوية ويُحدّ استخدام الموارد دون إيقاف كامل
```

```
Task Manager → تبويب Processes → عمود "Energy impact":
→ يُظهر استهلاك الطاقة الفعلي لكل عملية
→ مفيد لتحديد استنزاف البطارية
```

**أوامر PowerShell المُحسّنة للـ Task Manager الجديد:**

```powershell
# عرض العمليات مع استهلاك الطاقة
Get-Process | Sort-Object CPU -Descending | Select-Object -First 10 Name, CPU, WorkingSet, Id

# تطبيق Efficiency Mode على عملية محددة يدوياً
$proc = Get-Process -Name "msedge"
$proc | ForEach-Object {
    $_.PriorityClass = "BelowNormal"
    Write-Host "✅ تم تطبيق Efficiency Mode يدوياً على: $($_.Name)"
}

# مراقبة العمليات التي تتجاوز 10% CPU
while ($true) {
    Get-Process | Where-Object {$_.CPU -gt 30} |
        Select-Object Name, CPU, Id | Format-Table -AutoSize
    Start-Sleep -Seconds 5
}
```

| الميزة الجديدة | الموقع | الفائدة |
|---------------|--------|---------|
| Efficiency Mode | يمين على العملية | تقليل استهلاك الموارد بدون إيقاف |
| Energy impact column | عمود في Processes | كشف مستنزفات البطارية |
| Settings persistence | Task Manager → Settings | يتذكر الفرز والأعمدة |
| Archive tab | تبويب جديد | تتبع التطبيقات المُنتهية حديثاً |

> 📚 **مرجع:** [Microsoft - Task Manager improvements 24H2](https://learn.microsoft.com/en-us/windows/whats-new/whats-new-windows-11-version-24h2)

#### 26.7. Auto HDR — الضبط الدقيق

> 🟡 **مستوى الأمان:** آمن.
> **الآلية:** Auto HDR يُحوّل محتوى SDR (الألعاب القديمة والتطبيقات) إلى HDR تلقائياً باستخدام خوارزميات ML. في Windows 11 24H2 أصبح التحكم فيه أدق مع إضافة calibration متقدم.

**متطلبات Auto HDR:**
- شاشة تدعم HDR10 أو DisplayHDR 600+
- Windows 11 مع تعريف GPU محدّث
- NVIDIA أو AMD (Intel Arc مدعوم جزئياً)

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

```powershell
# التحقق من دعم HDR
Get-WmiObject -Namespace root\wmi -Class WmiMonitorBasicDisplayParams |
    Select-Object @{N="Monitor";E={$_.InstanceName}},
                  @{N="MaxLuminance";E={$_.MaximumImageLuminance}} |
    Format-Table

# تفعيل HDR عبر Registry
Set-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\VideoSettings" `
    -Name "EnableHDRForPlayback" -Value 1 -Type DWord
```

| الإعداد | الموصى به للألعاب | الموصى به للإنتاجية |
|---------|------------------|---------------------|
| Auto HDR Intensity | 80-90% | 60-70% |
| SDR content brightness | 40-60 nits | 80-100 nits |
| HDR content brightness | حسب الشاشة | أقل للراحة البصرية |

> ⚠️ **ملاحظة:** بعض الألعاب تبدو "مشبّعة" أو "مغسولة" مع Auto HDR — عطّله لهذه الألعاب تحديداً من Xbox Game Bar.
> 📚 **مرجع:** [Microsoft - Auto HDR](https://learn.microsoft.com/en-us/windows/win32/direct3darticles/auto-hdr-intro)

#### 26.8. DirectStorage — إعدادات وتشخيص

> 🟡 **مستوى الأمان:** آمن.
> **الآلية:** DirectStorage (DS 1.2 في Windows 11 24H2) يسمح للألعاب بتحميل Assets مباشرة من NVMe SSD إلى VRAM متجاوزاً CPU وRAM. يُقلّل أوقات التحميل بنسبة تصل إلى 50% في الألعاب الداعمة.

**متطلبات DirectStorage:**
- Windows 11 (يعمل في 10 لكن بأداء أقل)
- NVMe SSD (يعمل مع SATA لكن بفائدة محدودة)
- GPU مع VRAM ≥ 4GB (NVIDIA RTX أو AMD RX 6000+)

**التحقق من تفعيل DirectStorage:**

```powershell
# فحص GPU وتعريفاته
Get-WmiObject -Class Win32_VideoController |
    Select-Object Name, DriverVersion, VideoModeDescription

# فحص نوع القرص (NVMe ضروري للاستفادة الكاملة)
Get-PhysicalDisk | Select-Object FriendlyName, MediaType, BusType, Size

# فحص إصدار DirectX
dxdiag /t dxdiag_output.txt; Start-Sleep 3
Get-Content dxdiag_output.txt | Select-String "DirectX Version"
```

**تحسين DirectStorage:**

```powershell
# تعطيل إدارة طاقة NVMe لتحسين DirectStorage latency
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\StorPort" `
    -Name "EnableIdlePowerManagement" -Value 0 -Type DWord
```

| المعيار | بدون DirectStorage | مع DirectStorage (NVMe) |
|---------|-------------------|------------------------|
| وقت تحميل المشاهد | 2-8 ثوانٍ | 0.5-2 ثانية |
| استخدام CPU أثناء التحميل | 60-90% | 10-20% |
| معدل نقل البيانات | محدود بـ DRAM bandwidth | يصل لـ 7GB/s (NVMe Gen4) |

> 💡 **الألعاب الداعمة حالياً:** Forspoken، Ratchet & Clank، Marvel's Spider-Man PC، وعناوين Xbox متعددة.
> 📚 **مرجع:** [Microsoft - DirectStorage API](https://learn.microsoft.com/en-us/gaming/gdk/_content/gc/system/overviews/directstorage/directstorage-overview)

### الجزء التاسع والعشرون: ميزات Windows 11 24H2/25H2 الجديدة [2026]

> 🟡 **المستوى:** متقدم
> **متطلب سابق:** الجزء السادس والعشرون
> **تحذير ما قبل التنفيذ:** [ ] إصدار Windows لديك 24H2 أو أحدث (تحقق بـ `winver`)

#### 29.1. ViVeTool — تفعيل الميزات المخفية (Feature Flags)

> 🟡 **مستوى الأمان:** متوسط — بعض الميزات غير مكتملة.
> **الآلية:** Microsoft تُخفي ميزات قيد التطوير خلف Feature Flags. ViVeTool يُتيح تفعيلها قبل إطلاقها رسمياً.

**التثبيت:**
```powershell
# تثبيت عبر winget
winget install --id MHNafis.ViVeTool

# أو تحميل مباشر من GitHub
# https://github.com/thebookisclosed/ViVe
```

**ميزات مفيدة يمكن تفعيلها (2026):**
```cmd
rem تشغيل ViVeTool كمسؤول

rem تحسين واجهة Task Manager
vivetool /enable /id:36390579

rem تفعيل نسخة جديدة من File Explorer
vivetool /enable /id:42843074

rem تحسين Quick Settings
vivetool /enable /id:38652916
```

> ⚠️ **تحذير:** Feature Flags تتغير مع كل تحديث. ما يعمل اليوم قد يختفي أو يتعطل بعد تحديث Windows. راجع مجتمع ViVeTool على GitHub للمتابعة.

#### 29.2. تخصيص Quick Settings وشريط المهام

> 🟢 **مستوى الأمان:** آمن.

**Quick Settings (الجديد في 24H2+):**
```
Win + A → انقر على أيقونة القلم (تعديل)
→ اسحب الأزرار لإعادة ترتيبها
→ أضف: Bluetooth, Night Light, Mobile Hotspot
→ احذف: ما لا تستخدمه
```

**Multiple Desktops (أكثر كفاءة في 24H2+):**
```
Win + Tab → New Desktop
→ انقر بزر الأيمن على Desktop → Rename
→ اسحب نوافذ بين Desktops
→ Win + Ctrl + ← / → للتنقل
```

**تحسين شريط المهام:**
```
Registry Editor:
HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced
→ TaskbarAl = 0 (تحريك الأيقونات لليسار)
→ TaskbarMn = 0 (إخفاء Copilot)
→ ShowTaskViewButton = 0 (إخفاء Task View إذا لا تستخدمه)
```

#### 29.3. إدارة Widgets وتعطيلها

> 🟢 **مستوى الأمان:** آمن.
> **الآلية:** Widgets تعمل في الخلفية وتستهلك موارد. تعطيلها يُحرر RAM وCPU.

**تعطيل Widgets بالكامل:**
```powershell
# تعطيل Widgets عبر Registry
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Dsh" `
    -Name "AllowNewsAndInterests" -Value 0 -Type DWord -Force

# تعطيل خدمة Widgets
Get-AppxPackage *WebExperienceHost* | Remove-AppxPackage
```

**أو من الإعدادات:**
```
Settings → Personalization → Taskbar
→ Widgets: Off
```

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

**Windows Backup App:**
```
Start → Windows Backup
→ Folders: اختر المجلدات المهمة
→ Sign in بـ Microsoft Account للنسخ للسحابة
→ أو استخدم قرصاً خارجياً مع File History
```

**Sudo في Windows [24H2+]:**
```powershell
# تفعيل Sudo (تشغيل أوامر كمسؤول من Terminal عادي)
# Settings → System → For Developers → Enable sudo: On

# الاستخدام:
sudo netsh wlan show profiles
```

---

## المسار 9: الأدلة العملية

> البرامج الموصى بها، المواقع، واختصارات لوحة المفاتيح

### الجزء 32: دليل البرامج الموصى بها (Windows Software Guide)

> 🟢 **مستوى:** مبتدئ إلى متقدم
> **الهدف:** قائمة شاملة ومنظمة بأفضل البرامج الخفيفة والموثوقة لنظامي Windows 10 و 11
> **المعايير:** خفيفة على الموارد، فائدة حقيقية، لا إعلانات مزعجة، لا سلوك مشبوه
> **تاريخ التحديث:** مايو 2026

##### 📌 ملاحظة مهمة قبل البداية

هذا الدليل يركز على البرامج **الموثوقة فقط** التي أثبتت كفاءتها عبر سنوات، مع تجنب أي برنامج يحتوي إعلانات مزعجة أو سلوك مشبوه. جميع البرامج هنا تم اختيارها بناءً على معايير صارمة: الخفة على الموارد، الفائدة العملية، وسمعة البرنامج في المجتمع التقني.

#### 🔷 الفئة 1: تحسين النظام وصيانته

##### 🧹 تنظيف النظام

| البرنامج | الوظيفة | الموارد | السعر | لماذا مميز؟ |
|---|---|---|---|---|
| **BleachBit** | تنظيف الملفات المؤقتة والسجلات | ⚡ خفيف جداً | مجاني مفتوح المصدر | بديل CCleaner بدون إعلانات ولا سلوك مشبوه |
| **Wise Disk Cleaner** | تنظيف عميق للأقراص | ⚡ خفيف | مجاني | تنظيف مجدول تلقائي وواجهة بسيطة |
| **DISM++** | تنظيف مكونات Windows الداخلية | ⚡ خفيف جداً | مجاني | portable لا يحتاج تثبيت، يزيل تحديثات قديمة ومكونات متراكمة |

> ⚠️ **تجنب CCleaner** — أصبح يحتوي سلوكيات غير مرغوبة بعد استحواذ Avast عليه

##### ⚙️ مراقبة أداء النظام

| البرنامج | الوظيفة | الموارد | السعر | لماذا مميز؟ |
|---|---|---|---|---|
| **HWiNFO64** | مراقبة شاملة لحرارة وأداء كل مكون | ⚡ خفيف | مجاني | الأدق في قراءة المستشعرات، معتمد من المحترفين |
| **MSI Afterburner** | مراقبة الأداء أثناء الألعاب + OSD | ⚡ خفيف | مجاني | يعرض FPS والحرارة والاستهلاك فوق الشاشة أثناء اللعب |
| **Process Hacker** | بديل متقدم لـ Task Manager | ⚡ خفيف | مجاني مفتوح المصدر | تفاصيل أعمق عن العمليات والخدمات والاتصالات |
| **TreeSize Free** | تحليل مساحة القرص بصرياً | ⚡ خفيف | مجاني | يكشف الملفات الكبيرة المخفية التي تستهلك المساحة |
| **Process Lasso** | إدارة أولويات المعالج | ⚡ خفيف | Freemium | يمنع البرامج من استهلاك كل موارد CPU |

##### 🔧 إدارة برامج بدء التشغيل والخدمات

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **Autoruns** (Microsoft Sysinternals) | عرض كل ما يعمل عند الإقلاع | ⚡ خفيف | مجاني |
| **Startup Delayer** | تأخير تشغيل البرامج عند الإقلاع | ⚡ خفيف | مجاني |

> 💡 **Autoruns** هو الأداة الأقوى على الإطلاق لمعرفة كل شيء يعمل تلقائياً في النظام

##### 🔄 تحديث التعريفات

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **Snappy Driver Installer Origin (SDIO)** | تحديث التعريفات offline | ⚡ خفيف | مجاني مفتوح المصدر |

> ⚠️ **تجنب** Driver Booster وIObit وأي برنامج تعريفات يعرض إعلانات، استخدم SDIO أو حدّث من موقع الشركة المصنعة مباشرة

#### 🔷 الفئة 2: الأمان والحماية

##### 🛡️ مكافحة الفيروسات

| البرنامج | الوظيفة | الموارد | السعر | لماذا مميز؟ |
|---|---|---|---|---|
| **Windows Defender** (المدمج) | حماية أساسية ممتازة | ⚡ خفيف (مدمج) | مجاني | تحسن كثيراً، يكفي معظم المستخدمين مع الإعدادات الصحيحة |
| **Kaspersky Free** | حماية إضافية قوية | 🔶 متوسط | مجاني | محرك كشف من الأفضل عالمياً |
| **Malwarebytes Free** | فحص عند الطلب للبرمجيات الخبيثة | ⚡ خفيف | Freemium | ممتاز كأداة فحص ثانوية بجانب الأساسي |

> 💡 **النصيحة الذهبية**: Windows Defender + Malwarebytes Free (فحص دوري) = حماية ممتازة بدون ثقل

##### 🔒 جدار الحماية المتقدم

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **Simplewall** | تحكم كامل في اتصالات البرامج | ⚡ خفيف جداً | مجاني مفتوح المصدر |
| **GlassWire** | مراقبة بصرية جميلة لنشاط الشبكة | 🔶 متوسط | Freemium |

##### 🔐 إدارة كلمات المرور

| البرنامج | الوظيفة | الموارد | السعر | لماذا مميز؟ |
|---|---|---|---|---|
| **Bitwarden** | مدير كلمات مرور سحابي | ⚡ خفيف | مجاني/مدفوع | مفتوح المصدر، مزامنة بين الأجهزة |
| **KeePassXC** | مدير كلمات مرور محلي | ⚡ خفيف جداً | مجاني مفتوح المصدر | قاعدة البيانات تبقى عندك فقط، أقصى خصوصية |

##### 🔏 التشفير والخصوصية

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **VeraCrypt** | تشفير أقراص وملفات | ⚡ خفيف | مجاني مفتوح المصدر |
| **O&O ShutUp10++** | تعطيل تتبع وتلصص Windows | ⚡ خفيف جداً | مجاني |
| **WPD** | أداة خصوصية Windows خفيفة | ⚡ خفيف جداً | مجاني |

> 💡 **O&O ShutUp10++** ضروري لكل مستخدم ويندوز يهتم بالخصوصية، يعطل عشرات إعدادات التتبع بنقرة

#### 🔷 الفئة 3: إدارة الملفات

##### 📂 مدير ملفات بديل

| البرنامج | الوظيفة | الموارد | السعر | لماذا مميز؟ |
|---|---|---|---|---|
| **Files App** | مدير ملفات عصري بتبويبات | ⚡ خفيف | مجاني مفتوح المصدر | واجهة حديثة تناسب Windows 11 مع تبويبات ومعاينة |
| **Total Commander** | مدير ملفات احترافي بلوحتين | ⚡ خفيف جداً | مدفوع (تجريبي مفتوح) | الأقوى للمحترفين، FTP مدمج، مقارنة ملفات |
| **Double Commander** | بديل مجاني لـ Total Commander | ⚡ خفيف | مجاني مفتوح المصدر | نفس الفلسفة مع مرونة كاملة |
| **OneCommander** | مدير ملفات عصري بديل | ⚡ خفيف | مجاني | واجهة جميلة، تبويبات، عمود مزدوج |

##### 🔍 البحث السريع في الملفات

| البرنامج | الوظيفة | الموارد | السعر | لماذا مميز؟ |
|---|---|---|---|---|
| **Everything** | بحث فوري في كل الملفات | ⚡ خفيف جداً (2MB RAM) | مجاني | **يجد أي ملف في أقل من ثانية**، أسرع من بحث Windows بمئات المرات |
| **Listary** | بحث سريع مع تكامل مع Explorer | ⚡ خفيف | Freemium | يظهر عند الكتابة في أي مكان، تكامل ذكي |
| **Flow Launcher** | مشغل تطبيقات سريع مثل Spotlight | ⚡ خفيف | مجاني مفتوح المصدر | اضغط Alt+Space واكتب أي شيء: برنامج، حساب، بحث ويب |

> 🌟 **Everything هو أول برنامج يجب تثبيته على أي Windows**، الفارق في السرعة مذهل

##### 📦 ضغط الملفات

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **7-Zip** | ضغط وفك ضغط كل الصيغ | ⚡ خفيف جداً | مجاني مفتوح المصدر |
| **NanaZip** | نسخة محدثة من 7-Zip بواجهة عصرية | ⚡ خفيف جداً | مجاني مفتوح المصدر |
| **PeaZip** | بديل بواجهة أسهل | ⚡ خفيف | مجاني مفتوح المصدر |

> ⚠️ **تجنب WinRAR** المقرصن، استخدم 7-Zip أو NanaZip فهما أفضل ومجانيان تماماً

##### 📋 إعادة تسمية دفعية

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **Bulk Rename Utility** | إعادة تسمية مئات الملفات دفعة واحدة | ⚡ خفيف | مجاني |
| **PowerRename** (PowerToys) | إعادة تسمية مدمجة في القائمة | ⚡ خفيف | مجاني |

##### 🖼️ معاينة الملفات السريعة

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **QuickLook** | معاينة ملفات بالمسافة (Space) | ⚡ خفيف | مجاني |
| **PowerToys Peek** | معاينة سريعة بـ Spacebar | ⚡ خفيف | مجاني |

#### 🔷 الفئة 4: الإنتاجية وتنظيم العمل

##### ✍️ معالجة النصوص والمستندات

| البرنامج | الوظيفة | الموارد | السعر | لماذا مميز؟ |
|---|---|---|---|---|
| **LibreOffice** | بديل كامل لـ Microsoft Office | 🔶 متوسط | مجاني مفتوح المصدر | يفتح كل صيغ Office، مناسب جداً للطلاب |
| **ONLYOFFICE** | بديل Office بتوافق أعلى | 🔶 متوسط | مجاني مفتوح المصدر | توافق أفضل مع ملفات docx/xlsx |
| **Notion** | تنظيم ملاحظات ومشاريع | ⚡ خفيف (ويب/تطبيق) | Freemium | مرونة خيالية في تنظيم المعلومات |
| **Obsidian** | ملاحظات مترابطة بالـ Markdown | ⚡ خفيف | مجاني للاستخدام الشخصي | ملفاتك محلية 100%، سريع جداً، إضافات لا نهائية |
| **Notepad++** | محرر نصوص متقدم خفيف | ⚡ خفيف جداً | مجاني مفتوح المصدر | يفتح ملفات ضخمة بسرعة، تلوين أكواد |
| **Simplenote** | تدوين سريع ومبسط | ⚡ خفيف جداً | مجاني | مزامنة فورية عبر الأجهزة، لا تشويش |

##### 📋 إدارة الحافظة (Clipboard)

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **Ditto** | حفظ تاريخ كل ما تنسخه | ⚡ خفيف جداً | مجاني مفتوح المصدر |
| **CopyQ** | مدير حافظة متقدم مع سكربتات | ⚡ خفيف | مجاني مفتوح المصدر |

> 💡 **Ditto** يغير طريقة عملك تماماً، تخيل الوصول لكل شيء نسخته خلال أسابيع

##### ⌨️ إدارة النوافذ وسطح المكتب

| البرنامج | الوظيفة | الموارد | السعر | لماذا مميز؟ |
|---|---|---|---|---|
| **Microsoft PowerToys** | مجموعة أدوات رسمية من Microsoft | ⚡ خفيف | مجاني | FancyZones لتقسيم الشاشة، Color Picker، وعشرات الأدوات |
| **AltSnap** | سحب وتحريك النوافذ بـ Alt+Click | ⚡ خفيف جداً | مجاني مفتوح المصدر | تجربة مثل Linux في تحريك النوافذ |
| **VirtuaWin** أو **Dexpot** | أسطح مكتب افتراضية متقدمة | ⚡ خفيف | مجاني | أقوى من الميزة المدمجة في Windows |

##### 🤖 الأتمتة وتسريع المهام

| البرنامج | الوظيفة | الموارد | السعر | لماذا مميز؟ |
|---|---|---|---|---|
| **AutoHotkey v2** | إنشاء اختصارات وسكربتات | ⚡ خفيف جداً | مجاني مفتوح المصدر | يمكنك أتمتة أي شيء حرفياً في Windows |
| **Espanso** | توسيع نصوص (Text Expander) | ⚡ خفيف جداً | مجاني مفتوح المصدر | اكتب اختصار يتحول لنص طويل تلقائياً |
| **Power Automate Desktop** | أتمتة بصرية بدون كود | 🔶 متوسط | مجاني | من Microsoft رسمياً، سحب وإفلات |

> 💡 **AutoHotkey** مثال: اكتب سكربت بسيط ليقوم بمهمة تأخذ منك 10 دقائق في ثانية واحدة

##### ⏰ إدارة الوقت والتركيز

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **Microsoft To Do** | إدارة المهام | ⚡ خفيف جداً | مجاني |
| **TickTick** | إدارة المهام المتقدمة | ⚡ خفيف | Freemium |
| **Stretchly** | تذكير بالاستراحات (Pomodoro) | ⚡ خفيف | مجاني مفتوح المصدر |
| **Cold Turkey Blocker** | حجب المواقع المشتتة | ⚡ خفيف | Freemium |

#### 🔷 الفئة 5: المتصفحات والإنترنت

##### 🌐 المتصفحات

| البرنامج | الوظيفة | الموارد | السعر | لماذا مميز؟ |
|---|---|---|---|---|
| **Firefox** | متصفح يحترم الخصوصية | 🔶 متوسط | مجاني مفتوح المصدر | أفضل خصوصية، إضافات قوية، مستقل عن Google |
| **Brave** | متصفح سريع مع حاجب إعلانات مدمج | 🔶 متوسط | مجاني مفتوح المصدر | سرعة Chromium مع حماية مدمجة |
| **Ungoogled Chromium** | Chrome بدون خدمات Google | 🔶 متوسط | مجاني مفتوح المصدر | لمن يريد أقصى خصوصية مع توافق Chrome |
| **Microsoft Edge** | المدمج المحسّن | 🔶 متوسط | مجاني | تحسّن كثيراً، استهلاك ذاكرة أقل من Chrome |
| **Helium Browser** | متصفح خصوصية مدمج uBlock Origin | 🔶 متوسط | مجاني مفتوح المصدر | جديد 2026، بديل خفيف للمتصفحات المنتفخة |

> ⚠️ **تجنب Google Chrome** إن أمكن بسبب استهلاك الذاكرة العالي والتتبع الكثيف

##### 🧩 إضافات المتصفح الأساسية

| الإضافة | الوظيفة |
|---|---|
| **uBlock Origin** | أفضل حاجب إعلانات على الإطلاق |
| **Bitwarden** | ملء كلمات المرور تلقائياً |
| **SponsorBlock** | تخطي الإعلانات داخل فيديوهات YouTube |
| **Dark Reader** | وضع ليلي لكل المواقع |
| **I don't care about cookies** | إزالة نوافذ الكوكيز المزعجة |

##### ⬇️ التحميل

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **JDownloader 2** | مدير تحميل متقدم | 🔶 متوسط | مجاني مفتوح المصدر |
| **Free Download Manager (FDM)** | مدير تحميل نظيف وسريع | ⚡ خفيف | مجاني |
| **qBittorrent** | تورنت نظيف بدون إعلانات | ⚡ خفيف | مجاني مفتوح المصدر |

> ⚠️ **تجنب µTorrent** أصبح مليئاً بالإعلانات والبرمجيات غير المرغوبة

#### 🔷 الفئة 6: الوسائط المتعددة

##### 🎬 مشغلات الفيديو

| البرنامج | الوظيفة | الموارد | السعر | لماذا مميز؟ |
|---|---|---|---|---|
| **mpv** | مشغل فيديو قوي وخفيف | ⚡ خفيف جداً | مجاني مفتوح المصدر | الأخف والأنقى، يدعم كل الصيغ، تخصيص لا نهائي |
| **VLC** | مشغل شامل لكل الصيغ | ⚡ خفيف | مجاني مفتوح المصدر | الأشهر والأسهل، يشغل أي شيء حرفياً |
| **MPC-HC (clsid2)** | مشغل كلاسيكي خفيف محدث | ⚡ خفيف جداً | مجاني مفتوح المصدر | نسخة محدثة من الكلاسيكي المحبوب |

##### 🎵 مشغلات الموسيقى

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **AIMP** | مشغل موسيقى جميل وخفيف | ⚡ خفيف | مجاني |
| **foobar2000** | مشغل موسيقى للمحترفين | ⚡ خفيف جداً | مجاني |
| **MusicBee** | مكتبة موسيقى منظمة | ⚡ خفيف | مجاني |

##### 🖼️ عرض الصور

| البرنامج | الوظيفة | الموارد | السعر | لماذا مميز؟ |
|---|---|---|---|---|
| **ImageGlass** | عارض صور حديث وسريع | ⚡ خفيف | مجاني مفتوح المصدر | يدعم 80+ صيغة، واجهة نظيفة |
| **nomacs** | عارض صور مع أدوات أساسية | ⚡ خفيف | مجاني مفتوح المصدر | خفيف جداً مع إمكانية التعديل البسيط |
| **IrfanView** | عارض كلاسيكي سريع جداً | ⚡ خفيف جداً | مجاني | سريع كالبرق، يعمل منذ عقود بكفاءة |

##### ✂️ تحرير الصور

| البرنامج | الوظيفة | الموارد | السعر | المستخدم المناسب |
|---|---|---|---|---|
| **GIMP** | تحرير صور احترافي | 🔶 متوسط | مجاني مفتوح المصدر | بديل Photoshop للمحترفين |
| **Paint.NET** | تحرير صور متوسط سهل | ⚡ خفيف | مجاني | المستخدم العادي والطلاب |
| **Photopea** | Photoshop في المتصفح | ⚡ لا يحتاج تثبيت | مجاني | حل سريع بدون تثبيت |
| **ShareX** | لقطات شاشة مع محرر مدمج | ⚡ خفيف | مجاني مفتوح المصدر | **الأفضل على الإطلاق للقطات الشاشة** |
| **Flameshot** | لقطات شاشة مع تعديل فوري | ⚡ خفيف | مجاني مفتوح المصدر | بديل جميل لـ ShareX |

##### 🎧 تحرير الصوت

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **Audacity** | تسجيل وتحرير صوت | ⚡ خفيف | مجاني مفتوح المصدر |
| **Ocenaudio** | تحرير صوت أسهل من Audacity | ⚡ خفيف | مجاني |

#### 🔷 الفئة 7: تسجيل الشاشة وصناعة المحتوى

##### 📹 تسجيل الشاشة والبث

| البرنامج | الوظيفة | الموارد | السعر | لماذا مميز؟ |
|---|---|---|---|---|
| **OBS Studio** | تسجيل وبث احترافي | 🔶 متوسط | مجاني مفتوح المصدر | المعيار العالمي للبث والتسجيل |
| **ShareX** | تسجيل سريع + لقطات + GIF | ⚡ خفيف | مجاني مفتوح المصدر | أداة شاملة: لقطة، تسجيل، رفع، تعديل |
| **ScreenToGif** | تسجيل GIF متحركة | ⚡ خفيف جداً | مجاني مفتوح المصدر | مثالي لتوضيح خطوات سريعة |
| **Snipaste** | لقطات شاشة سريعة مع تثبيت | ⚡ خفيف جداً | مجاني | تثبيت اللقطات على الشاشة كملصقات |
| **Xbox Game Bar** (مدمج) | تسجيل سريع بـ Win+G | ⚡ خفيف (مدمج) | مجاني | موجود أصلاً، يكفي للتسجيلات السريعة |

##### 🎬 تحرير الفيديو

| البرنامج | الوظيفة | الموارد | السعر | المستخدم المناسب |
|---|---|---|---|---|
| **DaVinci Resolve** (Free) | تحرير فيديو احترافي | 🔴 ثقيل | مجاني | صانعي المحتوى المحترفين (بديل Premiere) |
| **Shotcut** | تحرير فيديو متوسط | 🔶 متوسط | مجاني مفتوح المصدر | الطلاب والاستخدام العادي |
| **Kdenlive** | تحرير فيديو مفتوح المصدر | 🔶 متوسط | مجاني مفتوح المصدر | بديل ممتاز بواجهة مألوفة |
| **HandBrake** | تحويل صيغ الفيديو | 🔶 متوسط أثناء التحويل | مجاني مفتوح المصدر | الأفضل لتحويل وضغط الفيديو |

#### 🔷 الفئة 8: البرمجة والتطوير

##### 💻 محررات الأكواد

| البرنامج | الوظيفة | الموارد | السعر | لماذا مميز؟ |
|---|---|---|---|---|
| **VS Code** | محرر أكواد شامل | 🔶 متوسط | مجاني | إضافات لكل لغة، الأشهر عالمياً |
| **VSCodium** | VS Code بدون تتبع Microsoft | 🔶 متوسط | مجاني مفتوح المصدر | نفس VS Code لكن بخصوصية أعلى |
| **Sublime Text** | محرر سريع جداً | ⚡ خفيف جداً | مدفوع (تجريبي مفتوح) | يفتح ملفات ضخمة بدون أي بطء |
| **Notepad++** | محرر نصوص للمبتدئين | ⚡ خفيف جداً | مجاني | بسيط وسريع ومثالي للتعديلات السريعة |
| **Neovim** | محرر نصوص للمتقدمين | ⚡ خفيف جداً | مجاني مفتوح المصدر | سرعة خارقة بالكامل من الكيبورد |

##### 🐙 أدوات التطوير

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **Git** | إدارة الإصدارات | ⚡ خفيف | مجاني مفتوح المصدر |
| **GitHub Desktop** | واجهة رسومية لـ Git | ⚡ خفيف | مجاني |
| **Windows Terminal** | ترمينال حديث بتبويبات | ⚡ خفيف | مجاني |
| **WSL 2** | Linux داخل Windows | 🔶 متوسط | مجاني |
| **Docker Desktop** | حاويات للتطبيقات | 🔴 ثقيل | مجاني للاستخدام الشخصي |
| **Postman** | اختبار APIs | 🔶 متوسط | Freemium |
| **HeidiSQL** | إدارة قواعد البيانات | ⚡ خفيف | مجاني مفتوح المصدر |
| **WinSCP** | نقل ملفات SFTP/FTP | ⚡ خفيف | مجاني مفتوح المصدر |
| **PuTTY** | اتصال SSH | ⚡ خفيف جداً | مجاني مفتوح المصدر |
| **Scoop** | مدير حزم portable | ⚡ خفيف | مجاني مفتوح المصدر |

#### 🔷 الفئة 9: التخصيص وتجميل Windows

| البرنامج | الوظيفة | الموارد | السعر | لماذا مميز؟ |
|---|---|---|---|---|
| **TranslucentTB** | شريط مهام شفاف | ⚡ خفيف جداً | مجاني مفتوح المصدر | يجعل Windows 11 أجمل بكثير |
| **Lively Wallpaper** | خلفيات متحركة وفيديو | ⚡ خفيف - 🔶 متوسط | مجاني مفتوح المصدر | بديل Wallpaper Engine مجاني |
| **EarTrumpet** | تحكم صوت منفصل لكل تطبيق | ⚡ خفيف جداً | مجاني مفتوح المصدر | أفضل بكثير من مازج الصوت المدمج |
| **ModernFlyouts** | إشعارات صوت/سطوع عصرية | ⚡ خفيف جداً | مجاني مفتوح المصدر | يستبدل النوافذ المنبثقة القديمة |
| **Rainmeter** | ويدجات سطح مكتب مخصصة | ⚡ خفيف | مجاني مفتوح المصدر | ساعات، أحوال الطقس، مراقب النظام على سطح المكتب |
| **ExplorerPatcher** | استعادة شريط مهام Windows 10 في 11 | ⚡ خفيف | مجاني مفتوح المصدر | لمن لا يحب تغييرات Windows 11 |
| **StartAllBack** | تخصيص قائمة Start وشريط المهام | ⚡ خفيف | مدفوع (رخيص) | أفضل أداة لتخصيص واجهة Windows 11 |
| **TaskbarX** / **TaskbarXI** | توسيط أيقونات شريط المهام | ⚡ خفيف جداً | مجاني/مدفوع | لمسة جمالية بسيطة |
| **WinAero Tweaker** | فتح إعدادات Windows المخفية | ⚡ خفيف | مجاني | يستعيد قائمة النقر الأيمن الكلاسيكية ويُعطل Copilot |
| **Twinkle Tray** | تحكم بسطوع شاشات متعددة | ⚡ خفيف جداً | مجاني مفتوح المصدر | تحكم بسطوع الشاشة من النظام |

#### 🔷 الفئة 10: أدوات النظام المتقدمة

##### 🔧 أدوات Microsoft Sysinternals (كلها مجانية)

| الأداة | الوظيفة |
|---|---|
| **Process Explorer** | Task Manager متقدم جداً |
| **Autoruns** | كل ما يعمل عند الإقلاع |
| **TCPView** | مراقبة اتصالات الشبكة الحية |
| **Disk2vhd** | نسخ القرص كـ Virtual Machine |
| **BGInfo** | عرض معلومات النظام على سطح المكتب |

> 💡 أدوات Sysinternals هي **أدوات المحترفين الرسمية من Microsoft**، كلها portable وخفيفة

##### 💾 النسخ الاحتياطي واستعادة البيانات

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **Macrium Reflect Free** | نسخ صورة كاملة للنظام | 🔶 متوسط | مجاني |
| **Veeam Agent Free** | نسخ احتياطي احترافي | 🔶 متوسط | مجاني |
| **SyncThing** | مزامنة ملفات بين أجهزة بدون سحابة | ⚡ خفيف | مجاني مفتوح المصدر |
| **Recuva** | استعادة ملفات محذوفة | ⚡ خفيف | مجاني |
| **TestDisk + PhotoRec** | استعادة بيانات متقدمة | ⚡ خفيف | مجاني مفتوح المصدر |

##### 🔌 إدارة البرامج والتثبيت

| البرنامج | الوظيفة | الموارد | السعر | لماذا مميز؟ |
|---|---|---|---|---|
| **winget** (مدمج) | مدير حزم سطر أوامر | ⚡ خفيف جداً | مجاني | `winget install firefox` ويتثبت تلقائياً |
| **Scoop** | مدير حزم portable | ⚡ خفيف | مجاني مفتوح المصدر | يثبت البرامج بدون صلاحيات Admin |
| **UniGetUI** (WingetUI سابقاً) | واجهة رسومية لـ winget وscoop وchoco | ⚡ خفيف | مجاني مفتوح المصدر | تحديث كل برامجك بنقرة واحدة |
| **BCUninstaller** | إزالة برامج كاملة بلا بقايا | ⚡ خفيف | مجاني مفتوح المصدر | يكشف البقايا ويمسحها نهائياً |
| **Revo Uninstaller** | إزالة شاملة مع تنظيف الريجستري | ⚡ خفيف | Freemium | يزيل البرامج العنيدة التي لا تحذف |

##### 📀 أدوات أقراص USB

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **Rufus** | حرق ملفات ISO على USB | ⚡ خفيف جداً (portable) | مجاني مفتوح المصدر |
| **Ventoy** | تشغيل عدة ISO من USB واحد | ⚡ خفيف | مجاني مفتوح المصدر |

> 💡 **Ventoy** ثوري: ضع 10 ملفات ISO على فلاشة واحدة واختر أيها تشغل عند الإقلاع

#### 🔷 الفئة 11: الاتصالات والتواصل

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **Discord** | تواصل صوتي ونصي | 🔶 متوسط | مجاني |
| **Telegram Desktop** | رسائل سريعة مع ميزات قوية | ⚡ خفيف | مجاني |
| **Thunderbird** | بريد إلكتروني + تقويم | 🔶 متوسط | مجاني مفتوح المصدر |
| **Signal Desktop** | رسائل مشفرة بالكامل | ⚡ خفيف | مجاني مفتوح المصدر |

#### 🔷 الفئة 12: أدوات الشبكة و VPN

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **ProtonVPN** | VPN محترم للخصوصية | ⚡ خفيف | Freemium (باقة مجانية حقيقية) |
| **WireGuard** | بروتوكول VPN سريع وخفيف | ⚡ خفيف جداً | مجاني مفتوح المصدر |
| **Angry IP Scanner** | فحص الشبكة المحلية | ⚡ خفيف | مجاني مفتوح المصدر |
| **Wireshark** | تحليل حزم الشبكة | 🔶 متوسط | مجاني مفتوح المصدر |

#### 🔷 الفئة 13: أدوات PDF

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **Sumatra PDF** | قارئ PDF خفيف للغاية | ⚡ خفيف جداً | مجاني مفتوح المصدر |
| **Okular** | قارئ PDF مع تعليقات | ⚡ خفيف | مجاني مفتوح المصدر |
| **PDF-XChange Editor** | تحرير PDF متقدم | ⚡ خفيف | Freemium |
| **PDFgear** | محرر PDF مع AI Chat | ⚡ خفيف | مجاني | OCR، تعليق، توقيع، محادثة AI مع PDF |
| **Stirling PDF** | أدوات PDF في المتصفح (self-hosted) | ⚡ خفيف | مجاني مفتوح المصدر |

> ⚠️ **تجنب Adobe Acrobat Reader** ثقيل ومليء بالإعلانات، Sumatra PDF يفتح PDF أسرع بعشر مرات

#### 🔷 الفئة 14: الـ Gaming

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **MSI Afterburner** | مراقبة أداء + كسر سرعة GPU | ⚡ خفيف | مجاني |
| **RTSS** (RivaTuner) | عرض FPS على الشاشة | ⚡ خفيف جداً | مجاني |
| **NVIDIA Profile Inspector** | إعدادات NVIDIA متقدمة | ⚡ خفيف | مجاني |
| **SpecialK** | تحسين أداء الألعاب وإضافة HDR | ⚡ خفيف | مجاني |
| **Lossless Scaling** | رفع FPS بتقنية Frame Generation | ⚡ خفيف | مدفوع (رخيص) |
| **Playnite** | مكتبة موحدة لكل الألعاب | ⚡ خفيف | مجاني مفتوح المصدر |
| **DDU (Display Driver Uninstaller)** | مسح تعريفات الشاشة بأمان | ⚡ خفيف | مجاني |

#### 🔷 الفئة 15: أدوات ذكية إضافية

| البرنامج | الوظيفة | الموارد | السعر |
|---|---|---|---|
| **PowerToys Awake** | منع النظام من النوم مؤقتاً | ⚡ خفيف جداً | مجاني |
| **LocalSend** | نقل ملفات بين أجهزة بدون إنترنت | ⚡ خفيف | مجاني مفتوح المصدر |
| **Barrier** | ماوس وكيبورد واحد لعدة أجهزة | ⚡ خفيف | مجاني مفتوح المصدر |
| **Greenshot** | لقطات شاشة مع تعديل فوري | ⚡ خفيف | مجاني |
| **ClickMonitorDDC** | تحكم بسطوع الشاشة بديل أخف من Twinkle Tray | ⚡ خفيف جداً | مجاني |

> 🌟 **LocalSend** بديل AirDrop لـ Windows، يعمل بين Windows وAndroid وiOS وLinux

#### 👤 حسب نوع المستخدم: ماذا تثبت؟

##### 🟢 المستخدم العادي (الأساسيات)

```
Everything → بحث فوري
7-Zip أو NanaZip → ضغط ملفات
VLC → تشغيل فيديو
Sumatra PDF → قراءة PDF
Bitwarden → كلمات مرور
ShareX → لقطات شاشة
Ditto → حافظة متقدمة
O&O ShutUp10++ → خصوصية
BCUninstaller → إزالة برامج
Firefox أو Brave → متصفح
EarTrumpet → تحكم بالصوت
PowerToys → أدوات Microsoft المجانية
```

##### 🎓 الطالب

```
كل ما سبق +
LibreOffice أو ONLYOFFICE → بديل Office
Obsidian أو Notion → تنظيم ملاحظات
Paint.NET → تعديل صور بسيط
HandBrake → تحويل فيديو
Flow Launcher → وصول سريع لكل شيء
Cold Turkey → حجب المشتتات
OBS Studio → تسجيل محاضرات
TickTick → إدارة المهام
```

##### 🎥 صانع المحتوى

```
كل ما للطالب +
OBS Studio → تسجيل وبث
DaVinci Resolve → مونتاج احترافي
GIMP → تحرير صور
Audacity → تحرير صوت
ShareX + ScreenToGif → محتوى سريع
HandBrake → ضغط وتحويل
ImageGlass → معاينة صور سريعة
Snipaste → لقطات سريعة مع تثبيت
```

##### 👨‍💻 المبرمج

```
كل ما للمستخدم العادي +
VS Code أو VSCodium → محرر أكواد
Windows Terminal → ترمينال حديث
Git + GitHub Desktop → إدارة أكواد
WSL 2 → بيئة Linux
Notepad++ → تعديلات سريعة
WinSCP + PuTTY → اتصال بالسيرفرات
AutoHotkey → أتمتة
Postman → اختبار APIs
HeidiSQL → قواعد بيانات
Scoop → مدير حزم
Docker Desktop → حاويات (إذا احتجت)
```

##### 🎮 الـ Gamer

```
كل ما للمستخدم العادي +
MSI Afterburner + RTSS → مراقبة أداء
HWiNFO64 → مراقبة حرارة
Playnite → مكتبة ألعاب موحدة
Lossless Scaling → رفع FPS
SpecialK → تحسين ألعاب
Discord → تواصل
Simplewall → منع برامج من الإنترنت أثناء اللعب
DDU → مسح تعريفات الشاشة عند التبديل
```

#### ⚡ أوامر تثبيت سريعة بـ winget

يمكنك تثبيت معظم البرامج المذكورة بأمر واحد في PowerShell:

```powershell
# الأساسيات لأي مستخدم
winget install -e voidtools.Everything
winget install -e 7zip.7zip
winget install -e VideoLAN.VLC
winget install -e SumatraPDF.SumatraPDF
winget install -e Bitwarden.Bitwarden
winget install -e ShareX.ShareX
winget install -e ditto-cp.Ditto
winget install -e Mozilla.Firefox
winget install -e Notepad++.Notepad++
winget install -e Microsoft.PowerToys

# للمبرمجين
winget install -e Microsoft.VisualStudioCode
winget install -e Git.Git
winget install -e Microsoft.WindowsTerminal

# لصناع المحتوى
winget install -e OBSProject.OBSStudio
winget install -e Audacity.Audacity
winget install -e HandBrake.HandBrake
```

#### 🚫 برامج يجب تجنبها

| البرنامج | السبب |
|---|---|
| **CCleaner** | سلوكيات مشبوهة بعد استحواذ Avast |
| **µTorrent** | إعلانات كثيفة وبرمجيات مضمنة |
| **WinRAR المقرصن** | غير ضروري مع وجود 7-Zip المجاني |
| **IObit (أي منتج)** | إعلانات عدوانية وسلوك مريب |
| **Driver Booster** | غير ضروري وقد يسبب مشاكل |
| **Adobe Acrobat Reader** | ثقيل ومليء بالإعلانات |
| **Avast/AVG** | استهلاك عالي وجمع بيانات |
| **Any "PC Optimizer"** | معظمها خدع أو ضارة |
| **Google Chrome** | استهلاك ذاكرة عالي + تتبع |

> 💡 **قاعدة اختيار البرامج**: فضّل الأداة التي تؤدي وظيفتها بأقل استهلاك ممكن، من دون إعلانات أو سلوك مريب؛ الأقل غالباً أفضل.

*تم دمج وتنظيم هذا الدليل من مصادر متعددة موثوقة لضمان الشمولية والدقة.*

*استخدمه بحكمة وعلى مسؤوليتك الخاصة.*


#### أوامر CLI إضافية مُدمجة من الموسوعة

> نُقلت هذه البطاقات من الملف المرفق. تاريخ التحقق المذكور في المصدر: 2026-12-07، مراجعة توثيقية فقط؛ لم تُنفّذ الأوامر على جهاز. راجع درجة الخطورة والتراجع والتوافق قبل الاستخدام. الأوامر التي تكرر شرحها مع أبواب الكتاب لم تُكرر هنا.

##### ripgrep (rg) — بحث سريع في النصوص

> **الفئة:** Open-Source CLI Utilities · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

بحث ريجكس فائق السرعة داخل الملفات يحترم .gitignore.

**الأمر:**

```bat
rg -n "TODO" -g "*.py" .
```

- **المتطلبات:** winget install BurntSushi.ripgrep.MSVC
- **طريقة الاستخدام:** -i تجاهل حالة الأحرف، -l أسماء الملفات فقط.
- **أمثلة أو أوامر مرتبطة:**
  - `rg -il password C:\Projects`
  - `rg --files -g "*.md"`
- **النتيجة:** أسطر مطابقة مع أرقامها.
- **الفائدة:** بديل findstr أسرع بكثير.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** winget uninstall BurntSushi.ripgrep.MSVC
- **المرجع:** <https://github.com/BurntSushi/ripgrep>

##### fd — بحث أسماء الملفات

> **الفئة:** Open-Source CLI Utilities · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

بديل حديث لـ dir /s وfind بصيغة بسيطة وسريعة.

**الأمر:**

```bat
fd -e log -S +10m
```

- **المتطلبات:** winget install sharkdp.fd
- **طريقة الاستخدام:** -e امتداد، -S حجم، -x لتنفيذ أمر على النتائج.
- **أمثلة أو أوامر مرتبطة:**
  - `fd -e tmp -x echo {}`
  - `fd report C:\Docs`
- **النتيجة:** قائمة ملفات مطابقة.
- **الفائدة:** إيجاد الملفات الكبيرة أو القديمة بسرعة.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** winget uninstall sharkdp.fd
- **المرجع:** <https://github.com/sharkdp/fd>

##### restic — نسخ احتياطي مشفّر

> **الفئة:** Open-Source CLI Utilities · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** تعديل · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** عادي

نسخ احتياطي تزايدي مشفّر مع إزالة التكرار.

**الأمر:**

```bat
restic -r D:\repo init
```

- **المتطلبات:** winget install restic.restic
- **طريقة الاستخدام:** ثم restic -r D:\repo backup C:\Users\Me\Documents
- **أمثلة أو أوامر مرتبطة:**
  - `restic -r D:\repo snapshots`
  - `restic -r D:\repo restore latest --target D:\out`
- **النتيجة:** مستودع مشفّر وسنابشوتات.
- **الفائدة:** نسخ احتياطي موثوق بأمر واحد.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** احذف المستودع يدويًا. احفظ كلمة المرور!
- **المرجع:** <https://github.com/restic/restic>

##### rclone — مزامنة التخزين السحابي

> **الفئة:** Open-Source CLI Utilities · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** تعديل · **الخطورة حسب المصدر:** مرتفعة · **الصلاحيات:** عادي

نسخ ومزامنة الملفات مع عشرات خدمات التخزين السحابي.

**الأمر:**

```bat
rclone sync D:\Photos remote:Photos --dry-run -P
```

- **المتطلبات:** winget install Rclone.Rclone ثم rclone config
- **طريقة الاستخدام:** احذف --dry-run للتنفيذ؛ sync قد يحذف من الوجهة.
- **أمثلة أو أوامر مرتبطة:**
  - `rclone ls remote:`
  - `rclone copy D:\Docs remote:Docs`
- **النتيجة:** عرض ما سيُنقل.
- **الفائدة:** أتمتة النسخ الاحتياطي السحابي.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** لا رجوع بعد sync الفعلي — جرّب --dry-run
- **المرجع:** <https://github.com/rclone/rclone>

##### gitleaks — كشف الأسرار في الكود

> **الفئة:** Open-Source CLI Utilities · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يفحص مجلدات ومستودعات Git بحثًا عن مفاتيح وكلمات سر مسرّبة.

**الأمر:**

```bat
gitleaks detect --no-git --source . -v
```

- **المتطلبات:** winget install Gitleaks.Gitleaks
- **طريقة الاستخدام:** احذف --no-git لفحص تاريخ Git.
- **أمثلة أو أوامر مرتبطة:**
  - `gitleaks detect --source .`
- **النتيجة:** قائمة اكتشافات.
- **الفائدة:** قبل رفع مشروع على GitHub.
- **التوافق:** Windows 10+
- **التراجع/الإزالة:** winget uninstall Gitleaks.Gitleaks
- **المرجع:** <https://github.com/gitleaks/gitleaks>

##### age — تشفير ملفات بسيط

> **الفئة:** Security & Privacy · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** تعديل · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** عادي

أداة تشفير ملفات صغيرة وحديثة بكلمة سر أو مفاتيح.

**الأمر:**

```bat
age -p -o secret.txt.age secret.txt
```

- **المتطلبات:** winget install FiloSottile.age
- **طريقة الاستخدام:** فك التشفير: age -d -o secret.txt secret.txt.age
- **أمثلة أو أوامر مرتبطة:**
  - `age -d -o out.txt secret.txt.age`
- **النتيجة:** ملف age مشفّر.
- **الفائدة:** تشفير سريع دون إعداد معقد.
- **التوافق:** Windows 10+
- **التراجع/الإزالة:** فكّ التشفير. فقدان كلمة السر = فقدان الملف
- **المرجع:** <https://github.com/FiloSottile/age>

##### 7z — أرشيف مشفّر

> **الفئة:** Security & Privacy · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** تعديل · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** عادي

ينشئ أرشيف 7z مشفّر AES-256 مع إخفاء أسماء الملفات.

**الأمر:**

```bat
7z a -p -mhe=on secure.7z C:\Docs
```

- **المتطلبات:** winget install 7zip.7zip (أضف مجلده إلى PATH)
- **طريقة الاستخدام:** سيطلب كلمة سر. تأكد من حفظها.
- **أمثلة أو أوامر مرتبطة:**
  - `7z x secure.7z`
- **النتيجة:** ملف secure.7z مشفّر.
- **الفائدة:** نقل بيانات حساسة.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** 7z x لفك الأرشيف
- **المرجع:** <https://www.7-zip.org/>

##### hyperfine — قياس أداء الأوامر

> **الفئة:** Open-Source CLI Utilities · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يقارن زمن تنفيذ أوامر متعددة إحصائيًا بعدة تشغيلات.

**الأمر:**

```bat
hyperfine "dir C:\Windows /s" --warmup 1
```

- **المتطلبات:** winget install sharkdp.hyperfine
- **طريقة الاستخدام:** مرّر أكثر من أمر للمقارنة.
- **النتيجة:** متوسط الزمن والانحراف.
- **الفائدة:** مقارنة أدوات (rg مقابل findstr).
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** winget uninstall sharkdp.hyperfine
- **المرجع:** <https://github.com/sharkdp/hyperfine>

##### jq — معالجة JSON

> **الفئة:** Open-Source CLI Utilities · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

أداة لتصفية JSON وتحويله من سطر الأوامر.

**الأمر:**

```bat
jq ".items[].name" file.json
```

- **المتطلبات:** winget install jqlang.jq
- **طريقة الاستخدام:** الأشهر: jq ".items[].name" file.json
- **أمثلة أو أوامر مرتبطة:**
  - `jq ".[] | .name" file.json`
- **النتيجة:** JSON منسّق أو مقتطع.
- **الفائدة:** قراءة مخرجات APIs وملفات الإعداد.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** winget uninstall jqlang.jq
- **المرجع:** <https://github.com/jqlang/jq>

##### scoop — مدير حزم بلا صلاحيات إدارية

> **الفئة:** Open-Source CLI Utilities · **البيئة:** PowerShell · **المصدر:** أداة خارجية · **النوع:** تعديل · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** عادي

يثبّت أدوات CLI في مجلد المستخدم دون UAC، ويسهل تحديثها وإزالتها.

**الأمر:**

```powershell
scoop install ripgrep fd jq
```

- **المتطلبات:** التثبيت: irm get.scoop.sh | iex (اقرأ السكربت أولًا)
- **طريقة الاستخدام:** scoop update * للتحديث، scoop search للبحث.
- **أمثلة أو أوامر مرتبطة:**
  - `scoop list`
  - `scoop uninstall jq`
- **النتيجة:** أدوات في ~\scoop.
- **الفائدة:** أدوات بلا صلاحيات إدارية.
- **التوافق:** PowerShell 5.1+
- **التراجع/الإزالة:** scoop uninstall <app>
- **المرجع:** <https://github.com/ScoopInstaller/Scoop>

##### fzf — بحث تفاعلي ضبابي

> **الفئة:** Productivity & Time-Saving Commands · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يصفّي أي قائمة أسطر أثناء الكتابة؛ واجهة نصية داخل الطرفية.

**الأمر:**

```bat
dir /b /s | fzf
```

- **المتطلبات:** winget install junegunn.fzf
- **طريقة الاستخدام:** مرّر أي مخرجات إليه. Ctrl+C للإلغاء.
- **النتيجة:** السطر المختار.
- **الفائدة:** إيجاد ملف بسرعة بين آلاف.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** winget uninstall junegunn.fzf
- **المرجع:** <https://github.com/junegunn/fzf>

##### croc — نقل ملفات بين جهازين

> **الفئة:** Open-Source CLI Utilities · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** تعديل · **الخطورة حسب المصدر:** متوسطة · **الصلاحيات:** عادي

يرسل ملفات مشفّرة بين جهازين بكلمة قصيرة بلا إعداد أو خادم.

**الأمر:**

```bat
croc send file.zip
```

- **المتطلبات:** winget install schollz.croc
- **طريقة الاستخدام:** على الجهاز الآخر: croc <الكود الظاهر>
- **النتيجة:** كود للاستلام.
- **الفائدة:** نقل سريع بين أجهزة بدون سحابة.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** أوقف العملية بـ Ctrl+C
- **المرجع:** <https://github.com/schollz/croc>

##### ffmpeg — قص وتحويل الوسائط

> **الفئة:** Open-Source CLI Utilities · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** تعديل · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

يقص ويحوّل الفيديو والصوت بلا إعادة ترميز عند استخدام -c copy.

**الأمر:**

```bat
ffmpeg -ss 00:01:00 -i in.mp4 -t 30 -c copy clip.mp4
```

- **المتطلبات:** winget install Gyan.FFmpeg
- **طريقة الاستخدام:** -c copy سريع لكن القص عند أقرب إطار رئيسي.
- **أمثلة أو أوامر مرتبطة:**
  - `ffmpeg -i in.mkv -c copy out.mp4`
- **النتيجة:** ملف جديد دون المساس بالأصل.
- **الفائدة:** قص ودمج بسرعة.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** احذف الناتج
- **المرجع:** <https://ffmpeg.org/ffmpeg.html>

##### bat — عرض ملفات بألوان وأرقام أسطر

> **الفئة:** Open-Source CLI Utilities · **البيئة:** CMD · **المصدر:** أداة خارجية · **النوع:** معلومات · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** عادي

بديل type يلوّن الصيغة ويعرض أرقام الأسطر.

**الأمر:**

```bat
bat -n --line-range 1:50 app.log
```

- **المتطلبات:** winget install sharkdp.bat
- **طريقة الاستخدام:** --paging=never لتعطيل الصفحات.
- **أمثلة أو أوامر مرتبطة:**
  - `bat --paging=never config.json`
- **النتيجة:** مخرجات ملوّنة.
- **الفائدة:** قراءة السجلات والكود بسهولة.
- **التوافق:** Windows 7+
- **التراجع/الإزالة:** winget uninstall sharkdp.bat
- **المرجع:** <https://github.com/sharkdp/bat>

---

### الجزء الثالث والثلاثون: دليل المواقع والأدوات الأونلاين — الإنتاجية والتصميم والذكاء الاصطناعي والبرمجة

> 🟢 **المستوى:** مبتدئ إلى متقدم
> **الهدف:** قائمة شاملة ومنظمة بأفضل المواقع والأدوات المجانية على الإنترنت لمستخدمي Windows
> **المعايير:** خفيفة على الموارد، فائدة حقيقية، لا إعلانات مزعجة، لا سلوك مشبوه
> **تاريخ التحديث:** مايو 2026

> 📌 **ملاحظة مهمة قبل البدء**
> | الرمز | المعنى |
> |:---:|:---|
> | 🟢 | بدون تسجيل حساب |
> | 🟡 | تسجيل اختياري (للمزايا الإضافية) |
> | 🔵 | يتطلب تسجيل حساب مجاني |
> | ⚠️ | يتطلب تحذير أو توضيح إضافي |
> **ملاحظة قانونية:** بعض المواقع المذكورة في هذا الدليل (مثل Z-Library وSci-Hub) تعمل في منطقة قانونية رمادية في معظم الدول. استخدامها قد ينطوي على مخالفات قانونية تتعلق بحقوق النشر. ننصح بالتحقق من القوانين المحلية قبل استخدامها.

#### 📂 القسم الأول: الإنتاجية وتنظيم العمل

##### 1. إدارة المهام والمشاريع

###### ▸ Notion
```
🔗 notion.so
📝 أداة شاملة لتنظيم الملاحظات والمهام وقواعد البيانات والويكي
✅ نسخة مجانية سخية للاستخدام الشخصي (ملفات حتى 5MB، 10 ضيوف)
🔵 يتطلب حساب
👤 مناسب لـ: الجميع — طلاب، مبرمجين، صناع محتوى
⭐ لماذا مميز: يجمع بين الملاحظات + إدارة المشاريع + قواعد البيانات في مكان واحد
```

**البدائل:**

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **Obsidian** | obsidian.md | ملاحظات مترابطة تعمل محلياً مع مزامنة اختيارية | 🟡 |
| **Anytype** | anytype.io | بديل مفتوح المصدر لـ Notion | 🔵 |
| **AppFlowy** | appflowy.io | بديل مفتوح المصدر بالكامل | 🟡 |
| **Logseq** | logseq.com | ملاحظات مبنية على الرسم البياني (Outliner) | 🟢 |

###### ▸ Todoist
```
🔗 todoist.com
📝 أفضل تطبيق لإدارة المهام اليومية بواجهة نظيفة وبسيطة
✅ النسخة المجانية تكفي لـ 5 مشاريع و80 مهمة نشطة
🔵 يتطلب حساب
👤 مناسب لـ: أي شخص يريد تنظيم يومه
```

**البدائل:**

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **TickTick** | ticktick.com | يدمج مع بومودورو وتقويم | 🔵 |
| **Microsoft To Do** | to-do.live.com | مدمج مع Windows مجاناً بالكامل | 🔵 |
| **Habitica** | habitica.com | إدارة مهام بأسلوب ألعاب RPG | 🔵 |

###### ▸ Trello
```
🔗 trello.com
📝 لوحات Kanban لإدارة المشاريع بصرياً
✅ مجاني حتى 10 لوحات لكل مساحة عمل + 10 أعضاء
🔵 يتطلب حساب
👤 مناسب لـ: فرق العمل والمشاريع الجماعية
```

**البدائل:**

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **Wekan** | wekan.github.io | بديل مفتوح المصدر بالكامل | 🟢 |
| **Taiga** | taiga.io | لإدارة المشاريع بمنهجية Agile | 🔵 |
| **Planka** | planka.app | خفيف ومفتوح المصدر | 🟢 |

##### 2. إدارة الوقت والتركيز

###### ▸ Pomofocus
```
🔗 pomofocus.io
📝 مؤقت بومودورو أنيق وبسيط لتحسين التركيز
✅ مجاني بالكامل
🟢 بدون تسجيل — يعمل فوراً
👤 مناسب لـ: الطلاب وأي شخص يعاني من التشتت
⭐ لماذا مميز: لا إعلانات، واجهة نظيفة، قابل للتخصيص
```

**البدائل:**

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **Toggl Track** | toggl.com/track | تتبع الوقت باحترافية | 🔵 |
| **Forest** | forestapp.cc | يزرع شجرة افتراضية أثناء تركيزك | 🔵 |
| **Clockify** | clockify.me | تتبع وقت مجاني بالكامل بلا حدود | 🔵 |
| **Marinara Timer** | marinaratimer.com | مؤقت بومودورو مشترك للفرق | 🟢 |

###### ▸ Focusmate
```
🔗 focusmate.com
📝 جلسات تركيز مع شخص حقيقي عبر الفيديو — محاسبة متبادلة
✅ 3 جلسات مجانية أسبوعياً (25/50/75 دقيقة)
🔵 يتطلب حساب
⭐ موقع فعال جداً لمن يعاني من المماطلة
```

##### 3. الأتمتة وتوفير الوقت

###### ▸ IFTTT
```
🔗 ifttt.com
📝 ربط التطبيقات والخدمات ببعضها تلقائياً
   مثال: حفظ مرفقات Gmail تلقائياً في Google Drive
✅ مجاني لـ 2 Applets فقط (تنفيذ واحد لكل applet)
🔵 يتطلب حساب
👤 مناسب لـ: المستخدمين المتقدمين
```

> **⚠️ تنبيه:** الخطة المجانية محدودة جداً (2 applet فقط). للاستخدام الفعلي يُنصح بالترقية إلى Pro ($2.99/شهر) أو استخدام البدائل.

**البدائل:**

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **Zapier** | zapier.com | أقوى وأشمل (100 مهمة/شهر مجاناً — محدود جداً) | 🔵 |
| **Make (Integromat)** | make.com | أكثر مرونة بصرياً (1000 عملية/شهر مجاناً) | 🔵 |
| **n8n** | n8n.io | مفتوح المصدر وقوي جداً (يمكن استضافته محلياً) | 🔵 |
| **Pipedream** | pipedream.com | مجاني بسخاء للمبرمجين (10K event/شهر) | 🔵 |

> **⚠️ تنبيه:** Zapier خفضت حدودها المجانية بشكل كبير إلى 100 مهمة/شهر فقط مع خطوات منفردة (Single-step)، مما يجعلها غير عملية للاستخدام الحقيقي.

#### 🎨 القسم الثاني: التصميم والإبداع

##### 1. التصميم الجرافيكي

###### ▸ Canva
```
🔗 canva.com
📝 أقوى أداة تصميم مجانية على الإنترنت
   منشورات سوشيال ميديا، عروض تقديمية، بوسترات، CVs
✅ النسخة المجانية غنية جداً (1.6+ مليون قالب، 5GB تخزين)
🔵 يتطلب حساب
👤 مناسب لـ: الجميع — خاصة صناع المحتوى
⭐ لماذا مميز: لا تحتاج أي خبرة في التصميم
```

**البدائل:**

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **Figma** | figma.com | تصميم UI/UX احترافي (3 ملفات مجانية) | 🔵 |
| **Photopea** | photopea.com | فوتوشوب مجاني في المتصفح (يدعم PSD, XCF, Sketch) | 🟢 |
| **Polotno Studio** | studio.polotno.com | بديل Canva بدون حساب | 🟢 |
| **Penpot** | penpot.app | بديل Figma مفتوح المصدر | 🔵 |
| **Pixlr** | pixlr.com | تعديل صور سريع | 🟡 |

###### ▸ Photopea ⭐ أداة احترافية مخفية
```
🔗 photopea.com
📝 نسخة شبه مطابقة لـ Adobe Photoshop تعمل في المتصفح مباشرة
   يدعم ملفات PSD, XCF, Sketch, XD, CDR
✅ مجاني بالكامل
🟢 بدون تسجيل — يعمل فوراً
👤 مناسب لـ: المصممين وأي شخص يحتاج تعديل صور احترافي
⭐ لماذا مميز: يغنيك عن تثبيت فوتوشوب نهائياً
```

###### ▸ Figma
```
🔗 figma.com
📝 أقوى أداة لتصميم واجهات المستخدم UI/UX والتعاون المباشر
✅ مجاني لـ 3 ملفات تصميم + ملفات FigJam غير محدودة
🔵 يتطلب حساب
👤 مناسب لـ: المصممين والمبرمجين وفرق التطوير
```

##### 2. إزالة الخلفيات وتحسين الصور

###### ▸ remove.bg
```
🔗 remove.bg
📝 إزالة خلفية الصور بالذكاء الاصطناعي بنقرة واحدة
✅ 50 credit مجانية عند التسجيل (صورة واحدة = credit واحد)
   الجودة العالية تتطلب دفعاً
🔵 يتطلب حساب للحصول على الرصيد
👤 مناسب لـ: صناع المحتوى والمصممين
```

> **⚠️ تنبيه:** الخدمة ليست مجانية بالكامل. تقدم preview بجودة منخفضة (0.25 MP) بدون حساب، و50 credit عند التسجيل.

**البدائل والأدوات المكملة:**

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **Cleanup.pictures** | cleanup.pictures | إزالة عناصر غير مرغوبة من الصور | 🟢 |
| **Upscayl** | upscayl.org | تكبير الصور بالذكاء الاصطناعي (برنامج مفتوح المصدر) | 🟢 |
| **Bigjpg** | bigjpg.com | تكبير الصور بدون فقدان الجودة | 🟢 |
| **LetsEnhance** | letsenhance.io | تحسين جودة الصور | 🔵 |
| **PhotoRoom** | photoroom.com | إزالة خلفية + تصميم صور منتجات | 🔵 |
| **Erase.bg** | erase.bg | بديل remove.bg | 🟢 |

##### 3. الأيقونات والرسوميات والخطوط

###### ▸ أيقونات مجانية

| الموقع | الرابط | المحتوى | الحساب |
|---|---|---|---|
| **Flaticon** | flaticon.com | أكبر مكتبة أيقونات | 🔵 |
| **Heroicons** | heroicons.com | أيقونات SVG جميلة | 🟢 |
| **Lucide** | lucide.dev | أيقونات مفتوحة المصدر | 🟢 |
| **Phosphor Icons** | phosphoricons.com | أيقونات مرنة وقابلة للتخصيص | 🟢 |
| **Tabler Icons** | tabler.io/icons | +4000 أيقونة مجانية | 🟢 |
| **Font Awesome** | fontawesome.com | الأشهر في عالم الويب | 🟡 |

###### ▸ صور ورسوميات مجانية

| الموقع | الرابط | المحتوى | الحساب |
|---|---|---|---|
| **Unsplash** | unsplash.com | صور فوتوغرافية عالية الجودة | 🟢 |
| **Pexels** | pexels.com | صور وفيديوهات مجانية | 🟢 |
| **Undraw** | undraw.co | رسوميات توضيحية SVG | 🟢 |
| **Storyset** | storyset.com | رسوميات متحركة قابلة للتخصيص | 🟢 |
| **Humaaans** | humaaans.com | رسوميات أشخاص قابلة للتعديل | 🟢 |
| **Open Doodles** | opendoodles.com | رسوميات يدوية حرة | 🟢 |

###### ▸ خطوط مجانية

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **Google Fonts** | fonts.google.com | أكبر مكتبة خطوط مجانية | 🟢 |
| **Font Squirrel** | fontsquirrel.com | خطوط مرخصة تجارياً | 🟢 |
| **DaFont** | dafont.com | خطوط إبداعية متنوعة | 🟢 |
| **Arabic Fonts (AraFonts)** | arafonts.com | خطوط عربية مجانية | 🟢 |

##### 4. تعديل الفيديو

###### ▸ Clipchamp
```
🔗 clipchamp.com
📝 محرر فيديو من Microsoft مدمج في Windows 11
   واجهة سهلة، قوالب جاهزة، تصدير بجودة 1080p مجاناً
✅ مجاني بالكامل لأغلب الوظائف
🔵 يتطلب حساب Microsoft
👤 مناسب لـ: صناع المحتوى المبتدئين والمتوسطين
```

**البدائل:**

| الموقع/البرنامج | الرابط | الميزة | الحساب |
|---|---|---|---|
| **DaVinci Resolve** | blackmagicdesign.com | محرر احترافي مجاني بالكامل (برنامج) | 🔵 |
| **Kdenlive** | kdenlive.org | محرر مفتوح المصدر قوي | 🟢 |
| **Shotcut** | shotcut.org | محرر مفتوح المصدر خفيف | 🟢 |
| **CapCut Web** | capcut.com | محرر فيديو أونلاين بمؤثرات ذكية | 🔵 |
| **Kapwing** | kapwing.com | تعديل فيديو أونلاين (مع علامة مائية في المجانية) | 🔵 |

##### 5. تعديل الصوت

###### ▸ Audacity (برنامج)
```
🔗 audacityteam.org
📝 أقوى محرر صوت مجاني مفتوح المصدر
✅ مجاني بالكامل
🟢 بدون حساب
```

**مواقع تعديل الصوت أونلاين:**

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **TwistedWave** | twistedwave.com/online | تعديل صوت في المتصفح | 🟢 |
| **AudioMass** | audiomass.co | محرر صوت مجاني بالكامل أونلاين | 🟢 |
| **Vocaroo** | vocaroo.com | تسجيل صوت سريع ومشاركته | 🟢 |
| **Adobe Podcast** | podcast.adobe.com | تحسين جودة الصوت بالذكاء الاصطناعي | 🔵 |

#### 🤖 القسم الثالث: الذكاء الاصطناعي

##### 1. محادثة وكتابة بالذكاء الاصطناعي

###### ▸ ChatGPT
```
🔗 chat.openai.com
📝 أقوى نموذج محادثة ذكي — كتابة، برمجة، ترجمة، تحليل، شرح
✅ النسخة المجانية (GPT-4o mini + GPT-4o محدود) قوية جداً
🔵 يتطلب حساب
👤 مناسب لـ: الجميع بلا استثناء
```

**البدائل:**

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **Claude** | claude.ai | أفضل في الكتابة الطويلة والتحليل العميق | 🔵 |
| **Gemini** | gemini.google.com | مدمج مع خدمات Google | 🔵 |
| **Perplexity** | perplexity.ai | محرك بحث ذكي بالمصادر والمراجع | 🟡 |
| **HuggingChat** | huggingface.co/chat | مفتوح المصدر بالكامل | 🔵 |
| **Copilot** | copilot.microsoft.com | مدمج مع Windows وEdge | 🟡 |
| **Poe** | poe.com | يجمع عدة نماذج AI في مكان واحد | 🔵 |
| **You.com** | you.com | محرك بحث + AI | 🟡 |

##### 2. توليد الصور بالذكاء الاصطناعي

###### ▸ Microsoft Designer (Bing Image Creator)
```
🔗 designer.microsoft.com/image-creator
📝 توليد صور بالذكاء الاصطناعي باستخدام DALL-E 3 مجاناً
✅ مجاني مع رصيد يومي (Boosts)
🔵 يتطلب حساب Microsoft
⭐ أفضل أداة مجانية لتوليد الصور حالياً
```

**البدائل:**

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **Leonardo AI** | leonardo.ai | 150 صورة يومياً مجاناً | 🔵 |
| **Ideogram** | ideogram.ai | ممتاز في كتابة النصوص على الصور | 🔵 |
| **Playground AI** | playground.com | 500 صورة يومياً | 🔵 |
| **Craiyon** | craiyon.com | بدون حساب، غير محدود | 🟢 |
| **Stable Diffusion Online** | stablediffusionweb.com | مفتوح المصدر | 🟢 |

##### 3. أدوات ذكاء اصطناعي متخصصة

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **Gamma** | gamma.app | إنشاء عروض تقديمية بالـ AI | 🔵 |
| **Suno AI** | suno.com | توليد موسيقى بالـ AI | 🔵 |
| **ElevenLabs** | elevenlabs.io | تحويل نص إلى صوت واقعي | 🔵 |
| **Runway** | runwayml.com | تعديل فيديو بالـ AI | 🔵 |
| **Consensus** | consensus.app | بحث أكاديمي بالـ AI | 🔵 |
| **SciSpace** | typeset.io | فهم الأوراق العلمية بالـ AI | 🔵 |
| **Tome** | tome.app | عروض تقديمية ذكية | 🔵 |
| **Bolt.new** | bolt.new | بناء تطبيقات ويب بالـ AI | 🔵 |
| **v0.dev** | v0.dev | توليد واجهات ويب بالـ AI | 🔵 |

#### 📚 القسم الرابع: التعلم والدراسة

##### 1. منصات تعليمية مجانية

###### ▸ Khan Academy
```
🔗 khanacademy.org
📝 منصة تعليمية مجانية بالكامل — رياضيات، علوم، اقتصاد، برمجة
✅ مجاني 100% بدون أي قيود
🔵 يتطلب حساب لحفظ التقدم
👤 مناسب لـ: الطلاب من جميع المراحل
⭐ أفضل منصة تعليمية مجانية في العالم
```

**منصات تعليمية إضافية:**

| الموقع | الرابط | التخصص | الحساب |
|---|---|---|---|
| **Coursera** | coursera.org | دورات من جامعات عالمية (مراجعة مجانية) | 🔵 |
| **edX** | edx.org | MIT, Harvard مجاناً (بدون شهادة) | 🔵 |
| **MIT OpenCourseWare** | ocw.mit.edu | مناهج MIT كاملة مجاناً | 🟢 |
| **freeCodeCamp** | freecodecamp.org | برمجة مجانية بالكامل | 🔵 |
| **The Odin Project** | theodinproject.com | تطوير ويب مجاني شامل | 🔵 |
| **Class Central** | classcentral.com | محرك بحث للدورات المجانية | 🟢 |
| **OpenLearn** | open.edu/openlearn | جامعة مفتوحة بريطانية | 🟡 |
| **إدراك** | edraak.org | دورات عربية مجانية | 🔵 |
| **رواق** | rwaq.org | دورات عربية أكاديمية | 🔵 |

##### 2. أدوات الدراسة والمذاكرة

###### ▸ Anki
```
🔗 apps.ankiweb.net
📝 أقوى أداة للحفظ باستخدام البطاقات التعليمية والتكرار المتباعد
✅ مجاني على الكمبيوتر والأندرويد
🔵 يتطلب حساب للمزامنة
👤 مناسب لـ: طلاب الطب، تعلم اللغات، أي مادة تحتاج حفظ
⭐ ثبت علمياً أنه أفضل طريقة للحفظ طويل المدى
```

**البدائل والأدوات المكملة:**

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **Quizlet** | quizlet.com | بطاقات تعليمية مع أوضاع دراسة متعددة | 🔵 |
| **RemNote** | remnote.com | ملاحظات + بطاقات تعليمية | 🔵 |
| **Brainscape** | brainscape.com | بطاقات تعليمية ذكية | 🔵 |

##### 3. تعلم اللغات

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **Duolingo** | duolingo.com | أشهر تطبيق لتعلم اللغات مجاناً | 🔵 |
| **Busuu** | busuu.com | دورات منظمة مع تصحيح من ناطقين أصليين | 🔵 |
| **Clozemaster** | clozemaster.com | تعلم مفردات في سياقها | 🔵 |
| **Youglish** | youglish.com | نطق الكلمات من فيديوهات YouTube حقيقية | 🟢 |
| **Forvo** | forvo.com | نطق كلمات بأصوات ناطقين أصليين | 🟢 |
| **Language Reactor** | languagereactor.com | تعلم من Netflix وYouTube | 🟢 |
| **Readlang** | readlang.com | قراءة نصوص بلغات أجنبية مع ترجمة فورية | 🔵 |

##### 4. القراءة والكتب المجانية

| الموقع | الرابط | المحتوى | الحساب |
|---|---|---|---|
| **Project Gutenberg** | gutenberg.org | +70,000 كتاب مجاني (كلاسيكيات عامة الملكية) | 🟢 |
| **Open Library** | openlibrary.org | استعارة كتب رقمية مجاناً | 🔵 |
| **LibriVox** | librivox.org | كتب صوتية مجانية | 🟢 |
| **Standard Ebooks** | standardebooks.org | كتب كلاسيكية بتنسيق جميل | 🟢 |
| **Hindawi** | hindawi.org | كتب ومجلات علمية عربية مجانية | 🟢 |

###### ⚠️ محتوى ذو وضع قانوني خاص — اقرأ قبل الاستخدام

> هذه المواقع لا تُوصى بها بشكل مطلق، لكنها مُدرجة للتوعية لأن المستخدمين يسألون عنها. استخدامها قد ينطوي على مخالفات قانونية في بلدك.

| الموقع | الرابط | الوضع القانوني |
|---|---|---|
| **Z-Library** | z-lib.id | ⚠️ منطقة قانونية رمادية — انظر التنبيه أدناه |

> **⚠️ تنبيه قانوني مفصّل:** Z-Library تواجه مشاكل قانونية مستمرة. النطاقات الأصلية صادرتها السلطات الأمريكية في 2022، لكن قاعدة البيانات لا تزال متاحة عبر مرايا وروبوت Telegram. الاستخدام قد ينطوي على مخالفات قانونية لحقوق النشر في معظم الدول. **المحرر لا يتحمل أي مسؤولية قانونية عن الاستخدام.**

#### 💻 القسم الخامس: البرمجة والتطوير

##### 1. كتابة وتشغيل الأكواد أونلاين

###### ▸ GitHub
```
🔗 github.com
📝 أكبر منصة لاستضافة الأكواد والمشاريع البرمجية
✅ مجاني بالكامل للمشاريع العامة والخاصة (مع بعض القيود)
🔵 يتطلب حساب
👤 أساسي لأي مبرمج
```

**أدوات برمجة أونلاين:**

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **Replit** | replit.com | بيئة تطوير متكاملة في المتصفح | 🔵 |
| **CodePen** | codepen.io | تجربة HTML/CSS/JS مباشرة | 🟡 |
| **JSFiddle** | jsfiddle.net | تجربة كود ويب سريعة | 🟢 |
| **StackBlitz** | stackblitz.com | بيئة تطوير ويب كاملة في المتصفح | 🟡 |
| **CodeSandbox** | codesandbox.io | بيئة تطوير React/Vue/Angular | 🔵 |
| **OnlineGDB** | onlinegdb.com | تشغيل C++/Python/Java وأكثر | 🟢 |
| **Compiler Explorer** | godbolt.org | رؤية Assembly الناتج من الكود | 🟢 |
| **Programiz** | programiz.com/compiler | مترجم أكواد متعدد اللغات | 🟢 |

##### 2. تعلم البرمجة تفاعلياً

| الموقع | الرابط | التخصص | الحساب |
|---|---|---|---|
| **freeCodeCamp** | freecodecamp.org | Full Stack Development مجاناً | 🔵 |
| **The Odin Project** | theodinproject.com | مسار متكامل لتطوير الويب | 🔵 |
| **Codecademy** | codecademy.com | دورات تفاعلية (المجاني محدود لكن مفيد) | 🔵 |
| **CS50** | cs50.harvard.edu | أفضل مقدمة لعلوم الحاسب من Harvard | 🟢 |
| **Exercism** | exercism.org | تمارين برمجة بـ 67 لغة مع mentoring | 🔵 |
| **LeetCode** | leetcode.com | تدريب على مسائل المقابلات | 🔵 |
| **HackerRank** | hackerrank.com | تحديات برمجة + شهادات | 🔵 |
| **Frontend Mentor** | frontendmentor.io | مشاريع واقعية لتعلم Frontend | 🔵 |
| **FullStackOpen** | fullstackopen.com | React + Node.js من جامعة Helsinki | 🟢 |

##### 3. توثيق ومراجع برمجية

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **MDN Web Docs** | developer.mozilla.org | أفضل مرجع لـ HTML/CSS/JS | 🟢 |
| **DevDocs** | devdocs.io | توثيق كل لغات البرمجة في مكان واحد | 🟢 |
| **Stack Overflow** | stackoverflow.com | أكبر مجتمع أسئلة وأجوبة للمبرمجين | 🟡 |
| **W3Schools** | w3schools.com | تعلم تطوير الويب مع أمثلة تفاعلية | 🟢 |
| **Can I Use** | caniuse.com | توافق CSS/JS مع المتصفحات | 🟢 |
| **Regex101** | regex101.com | اختبار وشرح التعبيرات النمطية | 🟢 |

##### 4. أدوات مطورين متخصصة

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **Vercel** | vercel.com | استضافة مجانية لمشاريع الويب | 🔵 |
| **Netlify** | netlify.com | استضافة مجانية مع CI/CD | 🔵 |
| **Supabase** | supabase.com | بديل Firebase مفتوح المصدر | 🔵 |
| **Railway** | railway.app | استضافة Backend مجانية | 🔵 |
| **JSON Formatter** | jsonformatter.curiousconcept.com | تنسيق وفحص JSON | 🟢 |
| **Readme.so** | readme.so | إنشاء ملفات README احترافية | 🟢 |
| **Ray.so** | ray.so | تحويل الكود لصور جميلة للمشاركة | 🟢 |
| **Carbon** | carbon.now.sh | صور كود أنيقة للمشاركة | 🟢 |
| **Excalidraw** | excalidraw.com | رسم مخططات يدوية | 🟢 |
| **DB Diagram** | dbdiagram.io | تصميم قواعد بيانات بصرياً | 🟡 |

#### 🔒 القسم السادس: الأمان والخصوصية

##### 1. إدارة كلمات المرور

###### ▸ Bitwarden
```
🔗 bitwarden.com
📝 أفضل مدير كلمات مرور مجاني ومفتوح المصدر
   حفظ كلمات المرور، توليد كلمات قوية، مزامنة بين الأجهزة
✅ النسخة المجانية كافية تماماً (كلمات مرور غير محدودة)
🔵 يتطلب حساب
👤 أساسي لكل مستخدم كمبيوتر
⭐ لماذا مميز: مفتوح المصدر = ثقة + النسخة المجانية أقوى من المنافسين المدفوعين
```

**البدائل:**

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **KeePassXC** | keepassxc.org | يعمل محلياً بدون سحابة — أقصى أمان | 🟢 |
| **Proton Pass** | proton.me/pass | من فريق ProtonMail — خصوصية عالية | 🔵 |

##### 2. الخصوصية وVPN

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **ProtonVPN** | protonvpn.com | أفضل VPN مجاني بلا حدود بيانات (10 سيرفرات) | 🔵 |
| **ProtonMail** | proton.me | بريد إلكتروني مشفر | 🔵 |
| **Tuta (Tutanota)** | tuta.com | بديل بريد مشفر | 🔵 |
| **SimpleLogin** | simplelogin.io | إنشاء alias للبريد (إخفاء بريدك الحقيقي) | 🔵 |
| **Have I Been Pwned** | haveibeenpwned.com | فحص إذا تسربت بياناتك | 🟢 |
| **PrivacyTools** | privacyguides.org | دليل شامل لأدوات الخصوصية | 🟢 |

> **ملاحظة:** ProtonVPN المجاني لا يفرض حدوداً على البيانات، لكنه محدود بـ 10 سيرفرات في 3 دول ولا يدعم السرعات القصوى.

##### 3. فحص الملفات والروابط

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **VirusTotal** | virustotal.com | فحص ملفات وروابط بـ 70+ محرك مضاد فيروسات | 🟢 |
| **URLVoid** | urlvoid.com | فحص سمعة المواقع | 🟢 |
| **Hybrid Analysis** | hybrid-analysis.com | تحليل ملفات مشبوهة متقدم | 🟡 |
| **ANY.RUN** | any.run | تحليل malware تفاعلي | 🔵 |

##### 4. بريد مؤقت (للتسجيل في مواقع بدون كشف بريدك)

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **Temp Mail** | temp-mail.org | بريد مؤقت سريع | 🟢 |
| **Guerrilla Mail** | guerrillamail.com | بريد مؤقت مع إمكانية الإرسال | 🟢 |
| **10 Minute Mail** | 10minutemail.com | بريد يختفي بعد 10 دقائق | 🟢 |

#### 📁 القسم السابع: إدارة الملفات والتحويل

##### 1. تحويل صيغ الملفات

###### ▸ CloudConvert
```
🔗 cloudconvert.com
📝 أقوى محول ملفات أونلاين — يدعم +200 صيغة
   PDF, DOCX, MP4, PNG, SVG, EPUB... كل شيء
✅ 25 تحويل مجاني يومياً
🟢 بدون تسجيل
⭐ لماذا مميز: جودة عالية + لا يضيف علامة مائية
```

**البدائل:**

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **Convertio** | convertio.co | سهل وسريع (100MB لكل ملف) | 🟢 |
| **Zamzar** | zamzar.com | قديم وموثوق | 🟢 |
| **Online-Convert** | online-convert.com | خيارات تخصيص متقدمة | 🟢 |
| **FFmpeg Online** | ffmpeg-online.com | قوة FFmpeg في المتصفح | 🟢 |
| **HandBrake** | handbrake.fr | أفضل محول فيديو مجاني (برنامج) | 🟢 |

##### 2. أدوات PDF

###### ▸ Smallpdf
```
🔗 smallpdf.com
📝 أدوات PDF شاملة — ضغط، دمج، تقسيم، تحويل، توقيع
✅ 2 مهمة مجانية يومياً
🟡 حساب اختياري
```

**البدائل:**

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **ILovePDF** | ilovepdf.com | أدوات PDF شاملة ومجانية بسخاء | 🟢 |
| **PDF24** | tools.pdf24.org | أدوات PDF مجانية بالكامل بلا حدود | 🟢 |
| **Sejda** | sejda.com | تعديل PDF أونلاين (3 مهام/ساعة) | 🟢 |
| **DocHub** | dochub.com | تعديل وتوقيع PDF | 🔵 |
| **Stirling PDF** | stirlingpdf.io | أداة PDF مفتوحة المصدر ذاتية الاستضافة | 🟢 |

##### 3. مشاركة الملفات والنقل السريع

###### ▸ WeTransfer
```
🔗 wetransfer.com
📝 إرسال ملفات حتى 2GB بدون تسجيل
✅ مجاني لملفات حتى 2GB
🟢 بدون تسجيل
```

**البدائل:**

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **Send Anywhere** | send-anywhere.com | نقل ملفات P2P سريع بكود من 6 أرقام | 🟢 |
| **Wormhole** | wormhole.app | نقل مشفر حتى 10GB | 🟢 |
| **Snapdrop** | snapdrop.net | مثل AirDrop لكن في المتصفح | 🟢 |
| **Pairdrop** | pairdrop.net | بديل Snapdrop محسن ومفتوح المصدر | 🟢 |
| **FilePizza** | file.pizza | نقل P2P مباشر بدون سيرفر | 🟢 |
| **ToffeeShare** | toffeeshare.com | نقل ملفات P2P مشفر بلا حدود حجم | 🟢 |
| **Catbox** | catbox.moe | رفع ملفات حتى 200MB بدون حساب | 🟢 |

##### 4. التخزين السحابي

| الخدمة | الرابط | المساحة المجانية | ملاحظات |
|---|---|---|---|
| **Google Drive** | drive.google.com | 15 GB | الأشمل تكاملاً |
| **OneDrive** | onedrive.live.com | 5 GB | مدمج مع Windows |
| **Proton Drive** | proton.me/drive | 1 GB (قابلة للزيادة إلى 5GB) | مشفر وآمن |
| **Mega** | mega.nz | 20 GB | أكبر مساحة مجانية |
| **pCloud** | pcloud.com | 10 GB | سريع وموثوق |
| **Filen** | filen.io | 10 GB | مشفر من طرف لطرف |
| **Internxt** | internxt.com | 10 GB | مشفر ومفتوح المصدر |

#### ✍️ القسم الثامن: الكتابة والتحرير

##### 1. معالجة النصوص والمستندات

###### ▸ Google Docs
```
🔗 docs.google.com
📝 بديل مجاني ممتاز لـ Microsoft Word يعمل في المتصفح
✅ مجاني بالكامل
🔵 يتطلب حساب Google
👤 مناسب لـ: الجميع
```

**البدائل:**

| الموقع/البرنامج | الرابط | الميزة | الحساب |
|---|---|---|---|
| **LibreOffice** | libreoffice.org | حزمة أوفيس كاملة مجانية (برنامج) | 🟢 |
| **OnlyOffice** | onlyoffice.com | بديل أوفيس مع توافق ممتاز مع Microsoft | 🟡 |
| **Cryptpad** | cryptpad.fr | مستندات تعاونية مشفرة | 🟡 |
| **Etherpad** | etherpad.org | تحرير تعاوني فوري | 🟢 |

##### 2. التدقيق اللغوي والكتابة

###### ▸ Grammarly
```
🔗 grammarly.com
📝 أفضل أداة تدقيق لغوي إنجليزي — قواعد، إملاء، أسلوب
✅ النسخة المجانية ممتازة للتدقيق الأساسي
🔵 يتطلب حساب
👤 أساسي لأي شخص يكتب بالإنجليزية
```

**البدائل:**

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **LanguageTool** | languagetool.org | يدعم العربية + 30 لغة أخرى | 🟡 |
| **Hemingway Editor** | hemingwayapp.com | يبسط الكتابة ويجعلها أوضح | 🟢 |
| **QuillBot** | quillbot.com | إعادة صياغة النصوص | 🟡 |
| **Ludwig** | ludwig.guru | إيجاد جمل إنجليزية صحيحة في سياقها | 🟡 |
| **Reverso** | reverso.net | ترجمة + تصحيح + سياقات | 🟡 |
| **DeepL Write** | deepl.com/write | تحسين الكتابة بالإنجليزية والألمانية | 🟢 |

##### 3. الترجمة

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **DeepL** | deepl.com | أفضل ترجمة آلية — أدق من Google | 🟢 |
| **Google Translate** | translate.google.com | يدعم أكثر لغات | 🟢 |
| **Reverso Context** | context.reverso.net | ترجمة في السياق مع أمثلة | 🟢 |
| **Linguee** | linguee.com | ترجمة مع أمثلة من نصوص حقيقية | 🟢 |

##### 4. كتابة الملاحظات

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **Notion** | notion.so | شامل ومتكامل | 🔵 |
| **Obsidian** | obsidian.md | ملاحظات Markdown محلية مترابطة | 🟡 |
| **Standard Notes** | standardnotes.com | ملاحظات مشفرة بالكامل | 🔵 |
| **Simplenote** | simplenote.com | أبسط تطبيق ملاحظات ممكن | 🔵 |
| **Joplin** | joplinapp.org | بديل Evernote مفتوح المصدر | 🟡 |
| **HedgeDoc** | hedgedoc.org | ملاحظات Markdown تعاونية | 🟢 |

#### 🔍 القسم التاسع: محركات البحث والأدوات اليومية

##### 1. محركات بحث بديلة

| الموقع | الرابط | الميزة | الحساب |
|---|---|---|---|
| **DuckDuckGo** | duckduckgo.com | خصوصية — لا تتبع | 🟢 |
| **Brave Search** | search.brave.com | مستقل ولا يعتمد على Google | 🟢 |
| **Startpage** | startpage.com | نتائج Google بدون تتبع | 🟢 |
| **Perplexity** | perplexity.ai | بحث بالذكاء الاصطناعي مع مصادر | 🟡 |
| **Marginalia** | search.marginalia.nu | بحث يركز على المواقع الصغيرة والمفيدة | 🟢 |
| **Kagi** | kagi.com | محرك بحث بلا إعلانات (300 بحث مجاناً/شهر) | 🔵 |
| **Wolfram Alpha** | wolframalpha.com | محرك بحث حسابي ورياضي | 🟢 |

##### 2. أدوات يومية سريعة

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **Speedtest** | speedtest.net | قياس سرعة الإنترنت | 🟢 |
| **Fast.com** | fast.com | قياس سرعة من Netflix (أبسط) | 🟢 |
| **WhatIsMyIP** | whatismyipaddress.com | معرفة IP العام | 🟢 |
| **Down Detector** | downdetector.com | هل الموقع/الخدمة معطلة؟ | 🟢 |
| **Archive.org** | web.archive.org | الوصول لنسخ قديمة من أي موقع | 🟢 |
| **12ft.io** | 12ft.io | ⚠️ لم يعد يعمل — تجاوز جدار الدفع (معطل حالياً) | 🟢 |
| **PrintFriendly** | printfriendly.com | طباعة صفحات ويب نظيفة بدون إعلانات | 🟢 |
| **TimeAndDate** | timeanddate.com | توقيت عالمي + حسابات تاريخ | 🟢 |
| **WolframAlpha** | wolframalpha.com | آلة حاسبة ذكية شاملة | 🟢 |
| **Mathway** | mathway.com | حل مسائل رياضيات | 🟡 |

> **⚠️ تحديث مهم:** خدمة 12ft.io (لتجاوز جدران الدفع) توقفت عن العمل اعتباراً من 2026. يمكن استخدام Archive.org أو وضع القارئ في المتصفح كبدائل.

##### 3. اختصارات الروابط وأدوات الويب

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **Bitly** | bitly.com | اختصار روابط مع إحصائيات | 🔵 |
| **Dub.co** | dub.co | اختصار روابط مفتوح المصدر | 🔵 |
| **TinyURL** | tinyurl.com | اختصار روابط بسيط وسريع | 🟢 |
| **QR Code Generator** | qr-code-generator.com | إنشاء QR Code مجاناً | 🟢 |

#### 🎮 القسم العاشر: أدوات مخصصة حسب الفئة

##### 🎓 للطلاب

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **Notion** | notion.so | تنظيم الدراسة والملاحظات | 🔵 |
| **Zotero** | zotero.org | إدارة المراجع والأبحاث الأكاديمية | 🔵 |
| **Google Scholar** | scholar.google.com | بحث أكاديمي | 🟢 |
| **Sci-Hub** | sci-hub.se | وصول مجاني للأوراق العلمية (⚠️ منطقة قانونية رمادية) | 🟢 |
| **Connected Papers** | connectedpapers.com | رسم بياني للأوراق المرتبطة | 🟢 |
| **Desmos** | desmos.com | آلة حاسبة رسومية متقدمة | 🟢 |
| **GeoGebra** | geogebra.org | أدوات رياضيات تفاعلية | 🟢 |
| **Overleaf** | overleaf.com | كتابة LaTeX أونلاين (للأبحاث) | 🔵 |
| **MyBib** | mybib.com | إنشاء مراجع أكاديمية تلقائياً | 🟢 |
| **Cite This For Me** | citethisforme.com | توثيق المصادر | 🟢 |
| **Anki** | apps.ankiweb.net | بطاقات تعليمية للحفظ | 🔵 |
| **Scholarcy** | scholarcy.com | تلخيص الأوراق العلمية بالـ AI | 🔵 |

> **⚠️ تنبيه:** Sci-Hub يواجه حظراً مستمراً في معظم الدول. الروابط المذكورة قد تتغير. استخدامه قد يعرضك لمساءلة قانونية.

##### 🎬 لصناع المحتوى

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **Canva** | canva.com | تصميم ثامبنيل وبوستات | 🔵 |
| **CapCut** | capcut.com | تعديل فيديو بمؤثرات AI | 🔵 |
| **Descript** | descript.com | تحرير فيديو بتعديل النص | 🔵 |
| **TubeBuddy** | tubebuddy.com | أدوات YouTube SEO | 🔵 |
| **VidIQ** | vidiq.com | تحليل وأفكار YouTube | 🔵 |
| **Opus Clip** | opus.pro | تقطيع فيديو طويل لمقاطع قصيرة بالـ AI | 🔵 |
| **Pixabay** | pixabay.com | صور وفيديوهات وموسيقى مجانية | 🟢 |
| **Epidemic Sound** | epidemicsound.com | موسيقى بدون حقوق (تجربة مجانية) | 🔵 |
| **Uppbeat** | uppbeat.io | موسيقى مجانية لليوتيوب | 🔵 |
| **StreamYard** | streamyard.com | بث مباشر احترافي | 🔵 |
| **OBS Studio** | obsproject.com | أفضل برنامج بث وتسجيل مجاني | 🟢 |

##### 👨‍💻 للمبرمجين

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **GitHub** | github.com | استضافة الأكواد | 🔵 |
| **VS Code (Web)** | vscode.dev | محرر أكواد في المتصفح | 🟢 |
| **GitPod** | gitpod.io | بيئة تطوير سحابية | 🔵 |
| **Vercel** | vercel.com | نشر مشاريع الويب | 🔵 |
| **DevDocs** | devdocs.io | كل التوثيق في مكان واحد | 🟢 |
| **Roadmap.sh** | roadmap.sh | خرائط طريق تعلم البرمجة | 🟢 |
| **GitHub Student Pack** | education.github.com | أدوات مجانية للطلاب بقيمة آلاف الدولارات | 🔵 |
| **Crontab Guru** | crontab.guru | فهم وكتابة Cron jobs | 🟢 |
| **Hoppscotch** | hoppscotch.io | بديل Postman مفتوح المصدر | 🟢 |
| **Swagger Editor** | editor.swagger.io | تصميم API | 🟢 |

##### 🎮 للاعبين (Gamers)

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **IsThereAnyDeal** | isthereanydeal.com | مقارنة أسعار الألعاب وتتبع التخفيضات | 🟡 |
| **GG.deals** | gg.deals | أفضل عروض الألعاب | 🟢 |
| **SteamDB** | steamdb.info | إحصائيات Steam وتتبع الأسعار | 🟢 |
| **ProtonDB** | protondb.com | توافق ألعاب Steam مع Linux | 🟢 |
| **PCGamingWiki** | pcgamingwiki.com | حلول مشاكل الألعاب على PC | 🟢 |
| **Can You Run It** | systemrequirementslab.com | هل جهازك يشغل اللعبة؟ | 🟢 |
| **UserBenchmark** | userbenchmark.com | مقارنة وقياس أداء القطع | 🟢 |
| **Epic Games Store** | store.epicgames.com | ألعاب مجانية كل أسبوع | 🔵 |
| **GOG** | gog.com | ألعاب بدون DRM + مجانيات | 🔵 |
| **Humble Bundle** | humblebundle.com | حزم ألعاب بأسعار رمزية | 🔵 |

##### 🎨 للمصممين

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **Figma** | figma.com | تصميم واجهات | 🔵 |
| **Coolors** | coolors.co | توليد لوحات ألوان متناسقة | 🟢 |
| **Realtime Colors** | realtimecolors.com | تجربة الألوان على موقع حقيقي | 🟢 |
| **Color Hunt** | colorhunt.co | لوحات ألوان جاهزة من المجتمع | 🟢 |
| **Contrast Checker** | webaim.org/resources/contrastchecker | فحص تباين الألوان | 🟢 |
| **Dribbble** | dribbble.com | إلهام تصميمي | 🔵 |
| **Behance** | behance.net | عرض أعمال تصميمية | 🔵 |
| **Mobbin** | mobbin.com | إلهام تصميم تطبيقات | 🔵 |
| **Blush** | blush.design | رسوميات قابلة للتخصيص | 🟡 |
| **CSS Gradient** | cssgradient.io | توليد تدرجات ألوان CSS | 🟢 |
| **Neumorphism.io** | neumorphism.io | توليد ظلال Neumorphism | 🟢 |
| **Haikei** | haikei.app | توليد خلفيات SVG | 🟢 |
| **Shape Divider** | shapedivider.app | فواصل أقسام لمواقع الويب | 🟢 |

#### ⚙️ القسم الحادي عشر: أدوات Windows 10/11 خاصة

##### 1. أدوات تحسين النظام

| الموقع/الأداة | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **Ninite** | ninite.com | تثبيت عدة برامج دفعة واحدة | 🟢 |
| **WinGet** | (مدمج في Windows) | مدير حزم من Microsoft عبر CMD/PowerShell | 🟢 |
| **Chris Titus Tech Tool** | christitus.com/windows-tool | أداة شاملة لتحسين Windows | 🟢 |
| **O&O ShutUp10++** | oo-software.com/shutup10 | إيقاف تتبع Microsoft والتيليمتري | 🟢 |
| **Bulk Crap Uninstaller** | bcuninstaller.com | إزالة البرامج بشكل كامل | 🟢 |
| **WizTree** | diskanalyzer.com | تحليل مساحة القرص بسرعة خارقة | 🟢 |
| **Everything** | voidtools.com | بحث فوري في كل ملفات الجهاز | 🟢 |
| **PowerToys** | microsoft.com/powertoys | أدوات Microsoft لمستخدمي Windows المتقدمين | 🟢 |

##### 2. أدوات مفيدة للتثبيت

###### ▸ Ninite ⭐ أداة ضرورية
```
🔗 ninite.com
📝 اختر كل البرامج التي تريدها → ملف واحد يثبتها كلها تلقائياً
   بدون إعلانات، بدون Toolbars، بدون Next Next Next
✅ مجاني بالكامل
🟢 بدون تسجيل
⭐ أول موقع يجب زيارته بعد تثبيت Windows جديد
```

##### 3. أدوات متقدمة لـ Windows

| الأداة | الرابط | الوظيفة |
|---|---|---|
| **PowerToys** | github.com/microsoft/PowerToys | أدوات احترافية من Microsoft — Color Picker, FancyZones, File Rename, Text Extractor, Peek |
| **AutoHotkey** | autohotkey.com | أتمتة المهام وإنشاء اختصارات مخصصة |
| **ShareX** | getsharex.com | أفضل أداة لقطة شاشة + تسجيل + رفع |
| **Ditto** | ditto-cp.sourceforge.io | مدير حافظة متقدم (Clipboard Manager) |
| **QuickLook** | pooi.moe/QuickLook | معاينة الملفات بمفتاح Space (مثل Mac) |
| **Files** | files.community | بديل حديث وجميل لـ File Explorer |
| **EarTrumpet** | eartrumpet.app | تحكم بصوت كل تطبيق على حدة |
| **TranslucentTB** | github.com/TranslucentTB | جعل شريط المهام شفاف |

#### 🌐 القسم الثاني عشر: مواقع "مخفية" قوية

##### مواقع لا يعرفها الكثيرون لكنها مفيدة جداً

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **Tango** | tango.us | إنشاء شروحات خطوة بخطوة تلقائياً | 🔵 |
| **Excalidraw** | excalidraw.com | رسم مخططات يدوية تعاونية | 🟢 |
| **tldraw** | tldraw.com | لوحة رسم تعاونية بسيطة | 🟢 |
| **Shots.so** | shots.so | تجميل لقطات الشاشة بإطارات | 🟢 |
| **Nomad List** | nomadlist.com | أفضل المدن للعمل عن بعد | 🟢 |
| **Futureme** | futureme.org | أرسل رسالة لنفسك في المستقبل | 🟢 |
| **TinyWow** | tinywow.com | أدوات متنوعة مجانية بلا حدود | 🟢 |
| **Untools** | untools.co | أدوات تفكير وحل مشاكل | 🟢 |
| **Privacy Badger** | privacybadger.org | إضافة متصفح لمنع التتبع | 🟢 |
| **uBlock Origin** | ublockorigin.com | أفضل مانع إعلانات | 🟢 |
| **Kill the Newsletter** | kill-the-newsletter.com | تحويل النشرات البريدية لـ RSS | 🟢 |
| **Monkeytype** | monkeytype.com | تحسين سرعة الكتابة على لوحة المفاتيح | 🟡 |
| **Keybr** | keybr.com | تعلم الكتابة السريعة بطريقة ذكية | 🟢 |
| **This Person Does Not Exist** | thispersondoesnotexist.com | وجوه مولدة بالـ AI | 🟢 |
| **Calendly** | calendly.com | جدولة مواعيد بدون تراسل | 🔵 |
| **Cal.com** | cal.com | بديل Calendly مفتوح المصدر | 🔵 |
| **Temp.sh** | temp.sh | رفع ملفات مؤقتة من Terminal | 🟢 |
| **ArchiveBox** | archivebox.io | أرشفة صفحات الويب محلياً | 🟢 |
| **Raindrop.io** | raindrop.io | حفظ وتنظيم الروابط المفضلة | 🔵 |
| **Wakelet** | wakelet.com | تنظيم ومشاركة المحتوى | 🔵 |
| **Tactiq** | tactiq.io | تفريغ اجتماعات Zoom/Meet | 🔵 |

#### 📊 القسم الثالث عشر: عروض تقديمية وتعاون

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **Google Slides** | slides.google.com | عروض تقديمية مجانية | 🔵 |
| **Pitch** | pitch.com | عروض تقديمية أنيقة تعاونية | 🔵 |
| **SlidesGo** | slidesgo.com | قوالب عروض مجانية | 🟢 |
| **Beautiful.ai** | beautiful.ai | عروض تصمم نفسها بالـ AI | 🔵 |
| **Gamma** | gamma.app | عروض بالـ AI | 🔵 |
| **Miro** | miro.com | لوحة بيضاء تعاونية ضخمة | 🔵 |
| **Whimsical** | whimsical.com | مخططات ذهنية + Wireframes | 🔵 |
| **Mermaid Live** | mermaid.live | رسم مخططات من كود | 🟢 |
| **Prezi** | prezi.com | عروض تقديمية متحركة | 🔵 |

#### 📧 القسم الرابع عشر: التواصل والاجتماعات

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **Google Meet** | meet.google.com | اجتماعات فيديو (60 دقيقة مجاناً) | 🔵 |
| **Zoom** | zoom.us | الأشهر (40 دقيقة مجاناً للمجموعات) | 🔵 |
| **Jitsi Meet** | meet.jit.si | اجتماعات فيديو مفتوحة المصدر بلا حدود | 🟢 |
| **Discord** | discord.com | تواصل صوتي ونصي للمجتمعات | 🔵 |
| **Element** | element.io | بديل Discord مفتوح المصدر (Matrix) | 🔵 |
| **Slack** | slack.com | تواصل فرق العمل | 🔵 |

#### 🧮 القسم الخامس عشر: أدوات رياضية وعلمية

| الموقع | الرابط | الوظيفة | الحساب |
|---|---|---|---|
| **Desmos** | desmos.com | آلة حاسبة رسومية تفاعلية | 🟢 |
| **GeoGebra** | geogebra.org | هندسة + جبر + إحصاء تفاعلي | 🟢 |
| **Wolfram Alpha** | wolframalpha.com | محرك حسابي ذكي | 🟢 |
| **Symbolab** | symbolab.com | حل معادلات رياضية خطوة بخطوة | 🟡 |
| **Mathway** | mathway.com | حل مسائل رياضية | 🟡 |
| **PhET Simulations** | phet.colorado.edu | محاكاة علوم تفاعلية | 🟢 |
| **Falstad Circuit Simulator** | falstad.com/circuit | محاكي دوائر إلكترونية | 🟢 |

#### دليل المواقع حسب الفئة

للعثور على الأدوات، استخدم القوائم المصنفة حسب الاستخدام أعلاه؛ لا حاجة إلى إعادة سرد المواقع في قائمة ختامية.

#### ✅ نصائح ختامية

> **1.** ثبت **uBlock Origin** في متصفحك أولاً — ستختفي الإعلانات من كل المواقع
> **2.** استخدم **Bitwarden** لحفظ كل كلمات مرورك — لا تكررها أبداً
> **3.** احفظ هذا الدليل في **Notion** أو **Raindrop.io** للرجوع إليه
> **4.** جرب **PowerToys** فوراً — ستتساءل كيف كنت تستخدم Windows بدونها
> **5.** استخدم **بريد مؤقت** عند التسجيل في مواقع لا تثق بها
> **6.** افحص أي ملف مشبوه على **VirusTotal** قبل فتحه
> **7.** ابدأ بالمواقع التي لا تتطلب تسجيل 🟢 — وسجل حساباً فقط عند الحاجة
> **8.** تجنب استخدام نفس كلمة المرور في أكثر من موقع
> **9.** راجع حدود الخطط المجانية بانتظام — قد تتغير مع التحديثات

> **هذا الدليل يُغطي +250 موقع وأداة** منظمة في 15 قسم. جميع المعلومات تم التحقق منها حسب آخر التحديثات المتاحة لعام 2026. إن احتجت تفصيلاً أكثر في أي فئة معينة أو توصيات لحالة استخدام محددة فأخبرني! 🚀

### الجزء الرابع والثلاثون: دليل شامل لاختصارات لوحة المفاتيح (Windows 10 & 11)

> 🟢 **مستوى:** مبتدئ إلى متقدم
> **الهدف:** مرجع احترافي شامل لجميع اختصارات لوحة المفاتيح الأساسية والمتقدمة، مع التركيز على الاختصارات العملية والجديدة في Windows 11
> **متطلب سابق:** لا يوجد

#### 33.1 الاختصارات التي يجب حفظها فوراً (الأهم)

هذه الاختصارات توفر الوقت بشكل يومي، وتعتبر الأساس لأي مستخدم محترف:

| الاختصار | الوظيفة |
|---|---|
| `Win + D` | إظهار/إخفاء سطح المكتب (تصغير كل النوافذ) |
| `Win + E` | فتح File Explorer فوراً |
| `Win + L` | قفل الجهاز |
| `Alt + Tab` | التبديل بين النوافذ المفتوحة |
| `Win + V` | فتح سجل الحافظة (Clipboard History) |
| `Win + Shift + S` | أخذ لقطة شاشة جزئية (Snipping Tool) |
| `Ctrl + Shift + Esc` | فتح Task Manager مباشرة |
| `Win + I` | فتح الإعدادات (Settings) |
| `Win + X` | فتح قائمة الوصول السريع (Power User Menu) |
| `Win + Z` | فتح تخطيطات Snap (جديد في Windows 11) |

#### 33.2 إدارة النوافذ والشاشات

##### التصغير والتكبير والإغلاق

| الاختصار | الوظيفة | ملاحظات |
|---|---|---|
| `Win + D` | إظهار/إخفاء سطح المكتب | الضغطة الثانية تعيد النوافذ كما كانت |
| `Win + M` | تصغير كل النوافذ | لا يمكن إعادتها بضغطة ثانية |
| `Win + Shift + M` | إعادة النوافذ المصغرة | يعكس `Win + M` |
| `Alt + F4` | إغلاق النافذة النشطة | إذا لم تكن هناك نافذة، يظهر خيار إيقاف التشغيل |
| `Win + Down` | تصغير النافذة | إذا كانت مكبرة، يصغرها؛ إذا كانت عادية، يطويها |
| `Win + Up` | تكبير النافذة | تكبير كامل |
| `Win + Home` | تصغير كل النوافذة ما عدا النشطة | مفيد جداً للتركيز |

##### Snap Layouts (تخطيطات التقسيم) — مُحسّن في Windows 11

| الاختصار | الوظيفة | ملاحظات |
|---|---|---|
| `Win + Left/Right` | تقسيم النافذة يمين/يسار | يفتح Snap Assist في Windows 11 |
| `Win + Up` | تكبير النافذة أو Snap إلى الأعلى | يدعم تخطيطات متعددة في Win 11 |
| `Win + Alt + Up` | تقسيم النافذة إلى النصف العلوي | **جديد في Windows 11** |
| `Win + Alt + Down` | تقسيم النافذة إلى النصف السفلي | **جديد في Windows 11** |
| `Win + Z` | فتح تخطيطات Snap Layouts | **جديد في Windows 11** — يظهر خيارات تقسيم متعددة |

##### نقل النوافذ بين الشاشات

| الاختصار | الوظيفة |
|---|---|
| `Win + Shift + Left/Right` | نقل النافذة إلى الشاشة التالية |
| `Win + P` | إدارة خيارات العرض (Duplicate/Extend/Second screen only) |

#### 33.3 سطح المكتب والمهام المتعددة

##### سطح المكتب الافتراضي (Virtual Desktops)

| الاختصار | الوظيفة |
|---|---|
| `Win + Tab` | فتح Task View (عرض جميع النوافذة والأجهزة الافتراضية) |
| `Win + Ctrl + D` | إنشاء سطح مكتب افتراضي جديد |
| `Win + Ctrl + F4` | إغلاق سطح المكتب الافتراضي الحالي |
| `Win + Ctrl + Left/Right` | التنقل بين أسطح المكتب الافتراضية |

##### شريط المهام (Taskbar)

| الاختصار | الوظيفة |
|---|---|
| `Win + T` | التنقل بين التطبيقات المثبتة في شريط المهام |
| `Win + 1, 2, 3...` | فتح/التبديل إلى التطبيق المثبت في الموضع المحدد |
| `Win + Shift + 1, 2, 3...` | فتح نسخة جديدة من التطبيق المثبت |
| `Win + Ctrl + Shift + 1, 2, 3...` | فتح التطبيق كمسؤول |

#### 33.4 File Explorer والملفات

| الاختصار | الوظيفة |
|---|---|
| `Win + E` | فتح File Explorer |
| `Ctrl + N` | فتح نافذة File Explorer جديدة (عندما يكون File Explorer نشطاً) |
| `Ctrl + Shift + N` | إنشاء مجلد جديد |
| `F2` | إعادة تسمية العنصر المحدد |
| `F3` | البحث في File Explorer |
| `F4` | تحديد شريط العنوان (Address Bar) |
| `F5` | تحديث النافذة النشطة |
| `Alt + Enter` | فتح خصائص العنصر المحدد |
| `Alt + Left` | الرجوع للمجلد السابق |
| `Alt + Right` | التقدم للمجلد التالي |
| `Alt + Up` | الانتقال للمجلد الأب |
| `Ctrl + Shift + E` | توسيع كل المجلدات في الجزء الأيسر |
| `Ctrl + Shift + 1-8` | تغيير طريقة العرض (أيقونات، قائمة، تفاصيل...) |

##### اختصارات الملفات (عالمية)

| الاختصار | الوظيفة |
|---|---|
| `Ctrl + C` | نسخ |
| `Ctrl + X` | قص |
| `Ctrl + V` | لصق |
| `Ctrl + Z` | تراجع |
| `Ctrl + Y` | إعادة |
| `Ctrl + A` | تحديد الكل |
| `Delete` | حذف إلى سلة المحذوفات |
| `Shift + Delete` | حذف نهائي (بدون سلة المحذوفات) |

#### 33.5 المتصفح (Edge/Chrome — معظمها يعمل في كليهما)

| الاختصار | الوظيفة |
|---|---|
| `Ctrl + T` | فتح تبويب جديد |
| `Ctrl + W` | إغلاق التبويب الحالي |
| `Ctrl + Shift + T` | إعادة فتح آخر تبويب مُغلق |
| `Ctrl + Tab` | التنقل للتبويب التالي |
| `Ctrl + Shift + Tab` | التنقل للتبويب السابق |
| `Ctrl + 1-8` | الانتقال للتبويب رقم 1-8 |
| `Ctrl + 9` | الانتقال لآخر تبويب |
| `Ctrl + L` | تحديد شريط العنوان |
| `Ctrl + K` | فتح نسخة من الصفحة في تبويب جديد |
| `Ctrl + Shift + N` | فتح نافذة تصفح خاص (Incognito) |
| `Ctrl + F` | البحث في الصفحة |
| `Ctrl + H` | فتح سجل التصفح |
| `Ctrl + J` | فتح التنزيلات |
| `Ctrl + D` | إضافة الصفحة للمفضلة |
| `Ctrl + Shift + B` | إظهار/إخفاء شريط المفضلة |
| `F5` | تحديث الصفحة |
| `Ctrl + F5` | تحديث قسري (بمسح الكاش) |
| `Ctrl + + / -` | تكبير/تصغير الصفحة |
| `Ctrl + 0` | إعادة التكبير للوضع الافتراضي |

#### 33.6 تحرير النصوص (عالمي)

| الاختصار | الوظيفة |
|---|---|
| `Ctrl + C` | نسخ |
| `Ctrl + X` | قص |
| `Ctrl + V` | لصق |
| `Ctrl + Z` | تراجع |
| `Ctrl + Y` | إعادة |
| `Ctrl + A` | تحديد الكل |
| `Ctrl + B` | عريض (Bold) |
| `Ctrl + I` | مائل (Italic) |
| `Ctrl + U` | تحت خط (Underline) |
| `Ctrl + F` | بحث |
| `Ctrl + H` | بحث واستبدال |
| `Home` | بداية السطر |
| `End` | نهاية السطر |
| `Ctrl + Home` | بداية المستند |
| `Ctrl + End` | نهاية المستند |
| `Ctrl + Left/Right` | الانتقال كلمة كلمة |
| `Ctrl + Shift + Left/Right` | تحديد كلمة كلمة |
| `Shift + Home/End` | تحديد من المؤشر لبداية/نهاية السطر |
| `Ctrl + Shift + Home/End` | تحديد من المؤشر لبداية/نهاية المستند |
| `Ctrl + Backspace` | حذف الكلمة السابقة |
| `Ctrl + Delete` | حذف الكلمة التالية |

##### إدراج الرموز والإيموجي

| الاختصار | الوظيفة |
|---|---|
| `Win + .` أو `Win + ;` | فتح لوحة الإيموجي والرموز |
| `Win + V` | فتح سجل الحافظة (يحتوي على إيموجي أيضاً) |

#### 33.7 النظام والإعدادات

| الاختصار | الوظيفة | ملاحظات |
|---|---|---|
| `Win + I` | فتح الإعدادات (Settings) | أسرع طريقة للوصول للإعدادات |
| `Win + A` | فتح Quick Settings | Wi-Fi، Bluetooth، السطوع، الصوت |
| `Win + N` | فتح مركز الإشعارات والتقويم | **محدث في Windows 11** |
| `Win + C` | فتح Copilot أو البحث | **محدث في Windows 11** — كان يفتح Cortana في Win 10 |
| `Win + S` | فتح البحث | |
| `Win + R` | فتح مربع الحوار Run | |
| `Win + X` | فتح قائمة الوصول السريع (Power User Menu) | تحتوي على Task Manager، Device Manager، Power Options... |
| `Win + U` | فتح إعدادات إمكانية الوصول | |
| `Win + Pause/Break` | فتح خصائص النظام | |
| `Win + Space` | تبديل لغة الإدخال | |
| `Win + Ctrl + Space` | التبديل إلى خيار إدخال سابق | |
| `Win + Ctrl + V` | فتح إعدادات مخرج الصوت | **جديد في Windows 11** |
| `Win + Alt + B` | تفعيل/إيقاف HDR | **جديد في Windows 11** |

#### 33.8 Task Manager والأداء

| الاختصار | الوظيفة |
|---|---|
| `Ctrl + Shift + Esc` | فتح Task Manager مباشرة — الأسرع والأفضل |
| `Ctrl + Alt + Del` | فتح شاشة الخيارات الأمنية |
| `Win + X` ثم `T` | فتح Task Manager من قائمة Power User |

##### داخل Task Manager

| الاختصار | الوظيفة |
|---|---|
| `Tab` | التنقل بين التبويبات |
| `Alt + E` | إنهاء المهمة المحددة |
| `Ctrl + Shift + N` | تشغيل مهمة جديدة |

#### 33.9 اللقطات والتسجيل

| الاختصار | الوظيفة | ملاحظات |
|---|---|---|
| `Win + Shift + S` | أخذ لقطة شاشة جزئية | يفتح Snipping Tool مع خيارات: مستطيل، نافذة، شاشة كاملة، حر |
| `Win + PrtScn` | لقطة شاشة كاملة وحفظها تلقائياً | تُحفظ في `Pictures\Screenshots` |
| `PrtScn` | لقطة شاشة كاملة إلى الحافظة | |
| `Alt + PrtScn` | لقطة للنافذة النشطة فقط | |
| `Win + Shift + R` | تسجيل الشاشة | **جديد في Windows 11** — تسجيل فيديو عبر Snipping Tool |

#### 33.10 Xbox Game Bar والألعاب

| الاختصار | الوظيفة |
|---|---|
| `Win + G` | فتح Xbox Game Bar |
| `Win + Alt + G` | تسجيل آخر 30 ثانية |
| `Win + Alt + R` | بدء/إيقاف التسجيل |
| `Win + Alt + PrtScn` | لقطة شاشة للعبة |
| `Win + Alt + M` | كتم/إلغاء كتم الميكروفون |
| `Win + Alt + B` | تفعيل/إيقاف HDR (أثناء اللعب) |

#### 33.11 الطرفية (Command Prompt / PowerShell / Terminal)

| الاختصار | الوظيفة |
|---|---|
| `Ctrl + C` | نسخ النص المحدد |
| `Ctrl + V` | لصق |
| `Ctrl + A` | تحديد الكل |
| `Ctrl + M` | دخول وضع التحديد (Mark Mode) |
| `Ctrl + Shift + C` | نسخ (في Windows Terminal) |
| `Ctrl + Shift + V` | لصق (في Windows Terminal) |
| `Ctrl + Shift + +/-` | تكبير/تصغير الخط |
| `Ctrl + Shift + W` | إغلاق التبويب الحالي |
| `Ctrl + Shift + T` | فتح تبويب جديد |
| `Ctrl + Tab` | التنقل بين التبويبات |
| `Ctrl + Shift + Arrow` | تحديد كلمة كلمة |
| `Shift + Arrow` | تحديد حرف حرف |
| `Shift + Home/End` | تحديد لبداية/نهاية السطر |
| `Ctrl + Shift + Home/End` | تحديد لبداية/نهاية الشاشة |

#### 33.12 اختصارات احترافية (Power User)

| الاختصار | الوظيفة | لماذا هي احترافية؟ |
|---|---|---|
| `Win + V` | سجل الحافظة | يسمح بلصق أكثر من 25 عنصر سابق — يجب تفعيله في الإعدادات |
| `Win + Shift + S` | لقطة شاشة متقدمة | أسرع بكثير من فتح أي أداة خارجية |
| `Win + Z` | Snap Layouts | تنظيم الشاشة بسرعة — مفيد جداً للمطورين والمصممين |
| `Win + Ctrl + D` | سطح مكتب افتراضي جديد | فصل المشاريع: عمل، شخصي، ترفيه |
| `Win + Shift + Left/Right` | نقل النافذة بين الشاشات | أساسي للمستخدمين متعددي الشاشات |
| `Win + .` | الإيموجي والرموز | إدراج رموز برمجية ورياضية بسرعة |
| `Win + X, U, U` | إيقاف التشغيل | بدون استخدام الماوس نهائياً |
| `Win + X, A` | فتح PowerShell كمسؤول | الوصول السريع للأوامر المتقدمة |
| `Win + X, T` | Task Manager | الوصول الفوري |
| `Win + Ctrl + Shift + B` | إعادة تشغيل كارت الشاشة | يُحل مشاكل الشاشة السوداء بدون إعادة تشغيل الجهاز |
| `Win + Plus/Minus` | تكبير الشاشة (Magnifier) | مفيد لقراءة النصوص الصغيرة أو التفاصيل الدقيقة |
| `Win + Esc` | إغلاق Magnifier | |

#### 33.13 الاختصارات الجديدة والمختلفة في Windows 11

| الاختصار | الوظيفة | ملاحظة |
|---|---|---|
| `Win + Z` | Snap Layouts | **جديد كلياً** — تخطيطات متعددة للنوافذ |
| `Win + Alt + Up/Down` | تقسيم للنصف العلوي/السفلي | **جديد** |
| `Win + N` | مركز الإشعارات والتقويم | **محدث** — كان `Win + A` في Win 10 |
| `Win + A` | Quick Settings | **محدث** — كان Action Center في Win 10 |
| `Win + C` | Copilot أو البحث | **محدث** — كان Cortana في Win 10 |
| `Win + W` | Widgets | **محدث** — كان Windows Ink Workspace في Win 10 |
| `Win + Shift + R` | تسجيل الشاشة | **جديد** — تسجيل فيديو عبر Snipping Tool |
| `Win + Ctrl + V` | إعدادات مخرج الصوت | **جديد** |
| `Win + Alt + B` | تفعيل/إيقاف HDR | **جديد** |
| `Win + Alt + K` | كتم/إلغاء كتم الميكروفون | **جديد** — في التطبيقات المدعومة |

#### 33.14 اختصارات خاصة بالمبرمجين وصناع المحتوى

| الاختصار | الوظيفة | الفائدة |
|---|---|---|
| `Win + Shift + S` | لقطة شاشة جزئية | توثيق الأكواد والأخطاء بسرعة |
| `Win + V` | سجل الحافظة | نسخ أكواد متعددة ولصقها بالترتيب |
| `Win + .` | رموز برمجية | إدراج →, ⇒, ≠, ∞, √, ∑... |
| `Win + Ctrl + D` | سطح مكتب افتراضي | فصل بيئة التطوير عن التصفح |
| `Win + Z` | Snap Layouts | تقسيم الشاشة: IDE + متصفح + Terminal |
| `Win + E` | File Explorer | الوصول السريع للمشاريع |
| `Win + R` | Run | فتح المسارات مباشرة |
| `Win + X, A` | PowerShell Admin | تنفيذ أوامر إدارية |
| `Win + Shift + M` | إعادة النوافذ | بعد تصغير الكل للوصول لسطح المكتب |
| `Ctrl + Shift + Esc` | Task Manager | مراقبة استهلاك الموارد أثناء التطوير |
| `Win + Alt + R` | تسجيل الشاشة | تسجيل شرح سريع للأكواد |

#### 33.15 اختصارات الوصول السريع (Quick Access)

##### قائمة `Win + X` (Power User Menu)

عند الضغط على `Win + X`، يمكنك الضغط على الحرف المسطر لكل خيار:

| الحرف | الوظيفة |
|---|---|
| `A` | Windows Terminal (Admin) |
| `T` | Task Manager |
| `U` | إعدادات الطاقة |
| `U` ثم `U` | إيقاف التشغيل |
| `U` ثم `R` | إعادة التشغيل |
| `U` ثم `S` | Sleep |
| `M` | Device Manager |
| `P` | Control Panel |
| `E` | File Explorer |
| `R` | Run |

#### 33.16 ملاحظات مهمة

> **1. سجل الحافظة (`Win + V`):** يجب تفعيله يدوياً من `Settings > System > Clipboard > Clipboard history` قبل الاستخدام.

> **2. Snap Layouts في Windows 11:** تعمل بشكل أفضل على الشاشات الواسعة (Ultrawide) ومتعددة الشاشات.

> **3. Copilot (`Win + C`):** قد يختلف السلوك حسب إعدادات النظام والمنطقة. إذا لم يكن Copilot متاحاً، يفتح البحث.

> **4. اختصارات الطرفية:** في Windows Terminal الحديث، تختلف بعض الاختصارات عن Command Prompt القديم.

> **5. اختصارات الألعاب:** بعض الاختصارات قد تتعارض مع اختصارات داخل الألعاب، يمكن تعديلها من إعدادات Game Bar.

> 💡 **نصيحة للتعلّم:** لا تحاول حفظ الاختصارات دفعة واحدة؛ ابدأ بالأساسيات الواردة في هذا الفصل، ثم أضف 2–3 اختصارات كل أسبوع.

---

## المسار 10: الملاحق والمراجع

> التوافق والروابط والتراجع والأسئلة الشائعة

### الملحق أ: جدول التوافق

| التعديل | Windows 10 | Windows 11 | Home | Pro | Enterprise |
|---------|-----------|-----------|------|-----|-----------|
| God Mode | ✅ | ✅ | ✅ | ✅ | ✅ |
| GPEdit | ❌ | ❌ | ⚠️* | ✅ | ✅ |
| BitLocker بدون TPM | ❌ | ❌ | ❌ | ✅ | ✅ |
| Credential Guard | ❌ | ❌ | ❌ | ❌ | ✅ |
| ASR Rules | ✅ 1903+ | ✅ | ❌ | ✅ | ✅ |
| Ultimate Performance | ✅ | ✅ | ✅ | ✅ | ✅ |
| MSI Mode | ✅ | ✅ | ✅ | ✅ | ✅ |
| WSL2 | ✅ 2004+ | ✅ | ✅ | ✅ | ✅ |
| Hyper-V | ✅ | ✅ | ❌ | ✅ | ✅ |
| Windows Sandbox | ✅ | ✅ | ❌ | ✅ | ✅ |
| Storage Spaces | ✅ | ✅ | ✅ | ✅ | ✅ |
| Task Scheduler (متقدم) | ✅ | ✅ | ✅ | ✅ | ✅ |
| Firewall Whitelist Mode | ✅ | ✅ | ✅ | ✅ | ✅ |

> ⚠️ *يتطلب تفعيلًا يدويًا كما هو موضح في القسم 7.1

**نهاية الملحق أ**

### الملحق ب: روابط الأدوات الخارجية

| الأداة | الرابط | الاستخدام |
|--------|--------|-----------|
| Process Explorer | microsoft.com/sysinternals | إدارة العمليات المتقدمة |
| Autoruns | microsoft.com/sysinternals | إدارة بدء التشغيل |
| NTLite | ntlite.com | تخصيص ISO |
| DDU (Display Driver Uninstaller) | guru3d.com | إزالة تعريفات الشاشة |
| MSI Mode Utility | guru3d.com | تفعيل MSI للـ GPU |
| ParkControl | bitsum.com | إدارة Core Parking |
| ISLC | wagnardsoft.com | تنظيف Standby Memory |
| NSudo | github.com/M2Team/NSudo | صلاحيات TrustedInstaller |
| TCP Optimizer | speedguide.net | تحسين الشبكة |
| LatencyMon | resplendence.com | قياس DPC Latency |
| CrystalDiskMark | crystalmark.info | قياس أداء القرص |
| HWiNFO64 | hwinfo.com | مراقبة الحرارة والأداء |
| WinDirStat | windirstat.net | تحليل مساحة القرص |
| voidtools Everything | voidtools.com | بحث فوري في الملفات |
| Cinebench R24 | maxon.net | قياس أداء المعالج |

**نهاية الملحق ب**

### الملحق ج: كيفية التراجع عن التعديلات

| التعديل | طريقة التراجع |
|---------|--------------|
| تعديل الريجستري | استيراد ملف `.reg` الاحتياطي أو حذف القيمة |
| تعطيل خدمة | `Set-Service [الاسم] -StartupType Automatic` |
| تعديل netsh | `netsh int ip reset` ثم إعادة التشغيل |
| تغيير Power Plan | `powercfg /restoredefaultschemes` |
| تعطيل Fast Startup | `powercfg /h on` |
| تعديل Group Policy | اضبط على "Not Configured" |
| تعديل INF | استرجع النسخة الأصلية من النسخ الاحتياطي |
| تفعيل WSL2 | `wsl --unregister [التوزيعة]` لحذف التوزيعة |
| تفعيل Hyper-V | `Disable-WindowsOptionalFeature -Online -FeatureName Microsoft-Hyper-V` |
| قواعد Firewall | `netsh advfirewall import "C:\firewall_backup.wfw"` |
| Scheduled Task | `Unregister-ScheduledTask -TaskName "[الاسم]" -Confirm:$false` |

**نهاية الملحق ج**

### الملحق د: الأسئلة الشائعة (FAQ)

#### س1: هل يجب تطبيق كل أجزاء الدليل؟
**ج:** لا. استخدم **خريطة القرار** (الجزء 24.1) لتحديد الأجزاء المناسبة لهدفك. الدليل مصمم ليكون مرجعاً انتقائياً.

#### س2: ما هي الحد الأدنى من المعرفة المطلوبة؟
**ج:**
- **المبتدئ:** الجزء التمهيدي فقط.
- **المتوسط:** الجزء التمهيدي + الأجزاء 1-4 + 12 + 20.
- **المتقدم:** جميع الأجزاء مع مراعاة الجزء 25 (التعارضات).

#### س3: كيف أعرف إذا كان تعديل ما قد أثر سلباً على جهازي؟
**ج:**
1. راجع **Reliability Monitor** (`perfmon /rel`) — يظهر الأعطال والتغييرات.
2. راجع **Event Viewer** (الجزء 19) — ابحث عن Event IDs الجديدة.
3. قارن الأداء مع **Baseline** (الجزء 22).
4. استخدم **System Restore** للتراجع.

#### س4: هل يمكن تطبيق التعديلات على جهاز العمل/الشركة؟
**ج:** لا دون إذن مسؤول IT. بعض التعديلات (مثل تعطيل Telemetry أو Group Policy) قد تنتهك سياسات الشركة.

#### س5: ما الفرق بين WSL2 وHyper-V؟
**ج:**
- **WSL2:** Linux خفيف داخل Windows، يشترك النواة مع Windows.
- **Hyper-V:** بيئة افتراضية كاملة، مناسبة لاختبار أنظمة تشغيل مختلفة.
- **Windows Sandbox:** Windows معزول يُمحى بعد كل استخدام.

#### س6: هل تعطيل Telemetry يؤثر على Windows Update؟
**ج:** قد يمنع "Optional Updates" لكن "Security Updates" تستمر. إذا احتجت جميع التحديثات، اضبط Diagnostic Data على "Basic" بدلاً من "Security".

#### س7: كيف أختار بين Manual وDisabled للخدمات؟
**ج:**
- **Manual:** الخدمة لا تعمل تلقائياً لكن يمكن تشغيلها يدوياً عند الحاجة. **أكثر أماناً.**
- **Disabled:** الخدمة مُعطلة تماماً. **استخدم فقط إذا كنت متأكداً من عدم الحاجة إليها.**

#### س8: هل يمكن استخدام هذا الدليل على Windows Server؟
**ج:** جزء كبير من الأوامر متوافق، لكن بعض الإعدادات (مثل WSL2 على Server 2019) قد تختلف. راجع توثيق Server المنفصل.

#### س9: ما هي أخطر التعديلات في الدليل؟
**ج:** حسب الخطورة:
1. 🔴 تعديلات الريجستري العميقة (الجزء 6)
2. 🔴 تعطيل Driver Signature Enforcement (11.1)
3. 🔴 Whitelist Firewall Mode (18.2)
4. 🔴 تعديلات Bootloader (12.2)

#### س10: كيف أُبلّغ عن خطأ أو اقتراح تحسين؟
**ج:** راجع الملحق هـ للمصادر الرسمية، أو تواصل مع مجتمع تقني موثوق.

**نهاية الملحق د**

### الملحق هـ: المراجع والمصادر

#### وثائق Microsoft الرسمية

| الموضوع | الرابط |
|---------|--------|
| Windows Boot Process | https://learn.microsoft.com/en-us/windows-hardware/drivers/kernel/boot-options-in-windows |
| Fast Startup | https://learn.microsoft.com/en-us/windows-hardware/design/component-guidelines/fast-startup |
| File Permissions | https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/access-control |
| Sysinternals | https://learn.microsoft.com/en-us/sysinternals/ |
| WMIC Deprecation | https://learn.microsoft.com/en-us/windows/win32/wmisdk/wmic |
| Cipher | https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cipher |
| Icacls | https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls |
| Netsh | https://learn.microsoft.com/en-us/windows-server/networking/technologies/netsh/netsh |
| Execution Policy | https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/set-executionpolicy |
| Export-WindowsDriver | https://learn.microsoft.com/en-us/powershell/module/dism/export-windowsdriver |
| Set-MpPreference | https://learn.microsoft.com/en-us/powershell/module/defender/set-mppreference |
| Powercfg | https://learn.microsoft.com/en-us/windows-hardware/design/component-guidelines/powercfg-command-options |
| Core Parking | https://learn.microsoft.com/en-us/windows-server/administration/performance-tuning/hardware/power/power-performance-tuning |
| MSI | https://learn.microsoft.com/en-us/windows-hardware/drivers/kernel/introduction-to-message-signaled-interrupts |
| Memory Compression | https://learn.microsoft.com/en-us/windows-hardware/drivers/kernel/memory-compression |
| Windows 11 Requirements | https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements |
| Group Policy | https://learn.microsoft.com/en-us/windows/security/threat-protection/windows-security-configuration-framework/group-policy |
| Diagnostic Data | https://learn.microsoft.com/en-us/windows/privacy/configure-windows-diagnostic-data-in-your-organization |
| Netsh TCP | https://learn.microsoft.com/en-us/windows-server/networking/technologies/netsh/netsh-interface-tcp |
| DNS Client | https://learn.microsoft.com/en-us/windows-server/networking/dns/dns-client |
| ASR Rules | https://learn.microsoft.com/en-us/microsoft-365/security/defender-endpoint/attack-surface-reduction-rules-reference |
| BitLocker | https://learn.microsoft.com/en-us/windows/security/information-protection/bitlocker/bitlocker-overview |
| AppLocker | https://learn.microsoft.com/en-us/windows/security/threat-protection/windows-defender-application-control/applocker/applocker-overview |
| Credential Guard | https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/credential-guard-how-it-works |
| SMBv1 | https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3 |
| Driver Signing | https://learn.microsoft.com/en-us/windows-hardware/drivers/install/the-testsigning-boot-configuration-option |
| DISM Export-Driver | https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/export-or-add-drivers |
| SFC | https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sfc |
| Bootrec | https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/bootsect-command-line-options |
| Bug Check Codes | https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/bug-check-code-reference2 |
| WSL | https://learn.microsoft.com/en-us/windows/wsl/ |
| WSL Config | https://learn.microsoft.com/en-us/windows/wsl/wsl-config |
| Hyper-V | https://learn.microsoft.com/en-us/virtualization/hyper-v-on-windows/ |
| Windows Sandbox | https://learn.microsoft.com/en-us/windows/security/threat-protection/windows-sandbox/windows-sandbox-overview |
| Diskpart | https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/diskpart |
| Storage Spaces | https://learn.microsoft.com/en-us/windows-server/storage/storage-spaces/overview |
| SSD Optimization | https://learn.microsoft.com/en-us/windows-hardware/drivers/storage/nvme-features-supported-by-storNVMe |
| Scheduled Tasks | https://learn.microsoft.com/en-us/powershell/module/scheduledtasks/ |
| NetFirewallRule | https://learn.microsoft.com/en-us/powershell/module/netsecurity/new-netfirewallrule |
| Security Events | https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/security-auditing-overview |
| Windows Update Troubleshooter | https://support.microsoft.com/en-us/windows/troubleshoot-problems-updating-windows-188c2b0f-10a7-72f6-7a74-0f8500033f9f |
| DISM | https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/repair-a-windows-image |
| Activation | https://support.microsoft.com/en-us/windows/activate-windows-c39005d4-95ee-40d8-bf91-6b6c5579d7ed |
| Performance Tuning | https://learn.microsoft.com/en-us/windows-hardware/test/weg/ |
| GPU Scheduling | https://learn.microsoft.com/en-us/windows-hardware/drivers/display/gpu-scheduling |
| Pagefile | https://learn.microsoft.com/en-us/windows/client-management/change-virtual-memory-size |
| AppxPackage | https://learn.microsoft.com/en-us/powershell/module/appx/remove-appxpackage |
| CLSID Key | https://learn.microsoft.com/en-us/windows/win32/com/clsid-key-hklm |

#### مصادر إضافية

| المصدر | الوصف |
|--------|-------|
| NTLite Documentation | https://www.ntlite.com/ |
| Microsoft Support - PC Performance | https://support.microsoft.com/en-us/windows/tips-to-improve-pc-performance-in-windows-b3b3ef5b-5953-fb6a-2528-4bbfb935071a |

**نهاية الملحق هـ**

### خاتمة الكتاب

> **Windows Black Book v5.0** — دليلك الشامل لتحسين Windows وإدارته وتخصيصه
> هذا الكتاب يجمع بين المعرفة التقنية العميقة والأدوات العملية، من تحسين الأداء على مستوى النظام إلى أفضل المواقع والخدمات الأونلاين. سواء كنت مبتدئاً تبحث عن إعدادات آمنة أو محترفاً تريد تحكمًا كاملًا، ستجد هنا ما تحتاجه.
> **الإصدار:** 5.0 (موحد — يتضمن الأجزاء 1-33 + الملاحق + دليل اختصارات لوحة المفاتيح)
> **التوافق:** Windows 10 (20H2+) | Windows 11 (21H2+)
> **آخر تحديث:** مايو 2026
> *استخدمه بحكمة وعلى مسؤوليتك الخاصة.*
> *تم دمج وتنظيم هذا الدليل من مصادر متعددة موثوقة لضمان الشمولية والدقة.*
