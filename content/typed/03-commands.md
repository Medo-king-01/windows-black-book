<!-- typed-section: commands | 3. الأوامر -->
<!-- typed-simple: أوامر بتكتبها في الطرفية وبتعمل شغل بسرعة، ومعاها نتيجتها وخطرها. -->

::: card
id: intro-328
title: أ. قياس الأداء العام بـ WinSAT (مدمج في Windows)
origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.7. قياس الأداء الأساسي قبل أي تعديل (Baseline Measurement) › الأسطر 328–346
::: field ببساطة
أمر مدمج بيقيس أداء الجهاز ويديك رقم تقدر تقارن بيه بعد التعديل.
تحتاجه لما تحب تعرف جهازك اتحسن فعلاً ولا لأ بدل الإحساس.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows Vista و7 و8 حسب نطاق صفحة الأمر الرسمية، ويعمل أيضاً في Windows 10 و11 (تقدير)
::: field مستوى الخطر
منخفض — أمر قياس للقراءة، لا يغيّر إعدادات (تقدير)
::: field المتطلبات
صلاحيات المسؤول (Administrator)
::: field الخطوات
شغّل الأمر في CMD كمسؤول. سيستغرق 3-5 دقائق ويختبر CPU وRAM والقرص وGPU.

**عرض نتائج WinSAT:**

⚠️ **سجّل النتائج** في ملف نصي أو صورة قبل المتابعة.
::: field الأمر أو المسار
```cmd
winsat formal
```

```cmd
winsat results
```

أو تحقق من التقرير المحفوظ في:

```
C:\Windows\Performance\WinSAT\DataStore\
```
::: field النتيجة المتوقعة
تقرير XML لكل اختبار داخل C:\Windows\Performance\WinSAT\DataStore، وwinsat results يعرض ملخص النتائج
::: field التراجع
لا ينطبق — قياس للقراءة فقط، لا تغيير على النظام
::: field المصدر
https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/cc770542(v=ws.11)
::: end

::: card
id: intro-348
title: ب. قياس سرعة القرص
origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.7. قياس الأداء الأساسي قبل أي تعديل (Baseline Measurement) › الأسطر 348–358
::: field ببساطة
بتشوف سرعة القرص من مدير المهام من غير أي أمر.
تحتاجه لما الجهاز بطيء وتحب تعرف القرص هو السبب ولا حاجة تانية.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
منخفض — قراءة فقط (تقدير)
::: field المتطلبات
مدير المهام: لا شيء. CrystalDiskMark: تنزيل من الموقع الرسمي وتشغيله كمسؤول لبعض الاختبارات (تقدير)
::: field الخطوات
**الطريقة السريعة (Task Manager):**

**الأداة المتخصصة:**

- **CrystalDiskMark** (مجاني): يقيس سرعة القراءة/الكتابة التسلسلية والعشوائية

- **الرابط:** https://crystalmark.info/en/software/crystaldiskmark/
::: field الأمر أو المسار
```
Ctrl + Shift + Esc → Performance → Disk
→ لاحظ: Active time % / Read / Write speeds
```
::: field النتيجة المتوقعة
نسب Active time وسرعات القراءة/الكتابة الحالية في Performance، وأرقام MB/s للتسلسلي والعشوائي في CrystalDiskMark (تقدير)
::: field التراجع
لا ينطبق — قياس للقراءة فقط
::: field المصدر
https://crystalmark.info/en/software/crystaldiskmark/
::: end

::: card
id: intro-360
title: ج. قياس وقت الإقلاع
origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.7. قياس الأداء الأساسي قبل أي تعديل (Baseline Measurement) › الأسطر 360–371
::: field ببساطة
بيحسب لك وقت آخر قيام للجهاز بالثواني.
تحتاجه بعد ما تعمل تعديل لتسريع الإقلاع، تعرف فرق فعلاً ولا لأ.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
منخفض — قراءة فقط (تقدير)
::: field المتطلبات
PowerShell لقراءة LastBootUpTime، أو صلاحية قراءة سجل النظام في Event Viewer (تقدير)
::: field الخطوات
شغّل أمر PowerShell في نافذة عادية (لا يحتاج مسؤول) واقرأ الفرق الزمني الناتج عن آخر إقلاع.

للمقارنة من Event Viewer: افتح Windows Logs → System وابحث عن Event ID 6013 (وقت تشغيل النظام).
::: field الأمر أو المسار
```powershell
# عرض وقت آخر إقلاع بالثواني
(Get-Date) - (gcim Win32_OperatingSystem).LastBootUpTime
```

أو من Event Viewer:

```
Event Viewer → Windows Logs → System
→ ابحث عن Event ID: 6013 (وقت التشغيل)
```
::: field النتيجة المتوقعة
قيمة TimeSpan لزمن التشغيل منذ آخر إقلاع؛ والحدث 6013 يعرض عدد ثواني التشغيل (تقدير)
::: field التراجع
لا ينطبق — قراءة فقط، لا تغيير على النظام
::: field المصدر
https://learn.microsoft.com/en-us/powershell/module/cimcmdlets/get-ciminstance
::: end

::: card
id: p1-423
title: كيفية الإغلاق الحقيقي (Full Shutdown)
origin: الجزء الأول: الأساسيات التقنية › 1.2. Hybrid Boot و Fast Startup › الأسطر 423–433
::: field ببساطة
أمر بيقفل الجهاز قفل كامل، مش القفل السريع اللي بيخلي الحالة معلقة.
تحتاجه لما تحديث أو تعريف يرفض يشتغل غير بعد إغلاق حقيقي.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
متوسط — إغلاق فوري دون مهلة؛ احفظ عملك أولاً (تقدير)
::: field المتطلبات
صلاحيات المسؤول (Administrator)
::: field الخطوات
**الطريقة الأولى:** اضغط Shift أثناء النقر على Shut down

**الطريقة الثانية:** استخدم الأمر التالي في CMD (كمسؤول):

**لتعطيل Fast Startup مع الإبقاء على Hibernate:** افتح **Control Panel → Power Options → Choose what the power buttons do → Change settings that are currently unavailable**، ثم أزل خيار **Turn on fast startup** إذا كان متاحاً. لا تستخدم `powercfg /h off` لهذا الغرض؛ فهو يعطّل Hibernate وFast Startup معاً ويحذف ملف الإسبات، وحجم المساحة المحررة ليس ثابتاً ويساوي RAM بالضرورة.

📚 **مرجع:** [Microsoft - Fast Startup](https://learn.microsoft.com/en-us/windows/win32/power/system-power-states)
::: field الأمر أو المسار
```cmd
shutdown /s /t 0
```
::: field النتيجة المتوقعة
يبدأ إيقاف التشغيل فوراً (مهلة 0 ثانية) وتُغلق كل التطبيقات (تقدير)
::: field التراجع
لا ينطبق — لا تراجع عن إغلاق الجهاز
::: field المصدر
https://learn.microsoft.com/en-us/windows/win32/power/system-power-states
::: end

::: card
id: p2-546
title: Get-HotFix — التحديثات المثبتة
origin: الجزء الثاني: أدوات Windows المدمجة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 546–566
::: field ببساطة
بيعرض آخر التحديثات اللي اتثبتت على الجهاز وتاريخها.
تحتاجه لما تحب تعرف التحديث ده اتثبت ولا لسه.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 2+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** System Diagnostics

**البيئة:** PowerShell

**النوع:** معلومات

يسرد تحديثات KB المثبتة بتواريخها.

**طريقة الاستخدام:** للتحقق من تطبيق تحديث أمني معيّن.

**الفائدة:** التأكد من ترقيع الثغرات.
::: field الأمر أو المسار
```powershell
Get-HotFix | Sort InstalledOn -Descending | Select -First 10
```

- `Get-HotFix -Id KB5000000`
::: field النتيجة المتوقعة
آخر التحديثات.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-hotfix>

مدمج
::: end

::: card
id: p2-568
title: Get-ComputerInfo — تقرير شامل
origin: الجزء الثاني: أدوات Windows المدمجة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 568–588
::: field ببساطة
بيجمع معلومات الجهاز كلها في مكان واحد: النسخة والمعالج والذاكرة.
تحتاجه لما تحب تبعت مواصفات جهازك لحد أو تسجّلها قبل تعديل.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 5.1+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** System Diagnostics

**البيئة:** PowerShell

**النوع:** معلومات

يجمع معلومات النظام والعتاد والـ BIOS في كائن واحد.

**طريقة الاستخدام:** ثقيل نسبيًا؛ اختر الحقول.

**الفائدة:** بديل systeminfo بكائنات.
::: field الأمر أو المسار
```powershell
Get-ComputerInfo | Select WindowsVersion,OsBuildNumber,CsProcessors,BiosVersion,OsUptime
```

- `systeminfo`
::: field النتيجة المتوقعة
مواصفات تفصيلية.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-computerinfo>

مدمج
::: end

::: card
id: p2-610
title: Get-WindowsCapability — ميزات اختيارية
origin: الجزء الثاني: أدوات Windows المدمجة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 610–630
::: field ببساطة
بيعرض الميزات الاختيارية في Windows اللي تقدر تضيفها أو تشيلها.
تحتاجه لما برنامج يقولك محتاج ميزة معينة زي دعم ملفات قديمة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 1809+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
إنترنت للتثبيت

Administrator
::: field الخطوات
**الفئة:** Windows Hidden Commands & Features

**البيئة:** PowerShell

**النوع:** معلومات

يسرد القدرات الاختيارية (OpenSSH، RSAT) ويثبّتها من سطر الأوامر.

**طريقة الاستخدام:** للتثبيت: Add-WindowsCapability -Online -Name OpenSSH.Client~~~~0.0.1.0

**الفائدة:** إضافة SSH دون برامج إضافية.
::: field الأمر أو المسار
```powershell
Get-WindowsCapability -Online | Where State -eq Installed | Select Name
```

- `Get-WindowsCapability -Online | Where Name -like 'OpenSSH*'`
::: field النتيجة المتوقعة
قائمة بالمثبّت.
::: field التراجع
Remove-WindowsCapability -Online -Name <Name>
::: field المصدر
<https://learn.microsoft.com/powershell/module/dism/get-windowscapability>

مدمج
::: end

::: card
id: p2-632
title: البرامج المثبّتة من السجل
origin: الجزء الثاني: أدوات Windows المدمجة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 632–650
::: field ببساطة
بيقرا من الريجستري قائمة البرامج المثبتة عندك.
تحتاجه لما تحب تعمل جرد للبرامج من غير ما تفتح كل واحدة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 2+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** System Diagnostics

**البيئة:** PowerShell

**النوع:** معلومات

يسرد البرامج المثبّتة (64 و32 بت) بنسخها وناشريها.

**طريقة الاستخدام:** بديل أسرع وآمن من Win32_Product الذي قد يُشغّل إصلاح MSI.

**الفائدة:** جرد برامج الجهاز أو كشف برنامج مجهول.
::: field الأمر أو المسار
```powershell
Get-ItemProperty HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*,HKLM:\Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\* | Where DisplayName | Select DisplayName,DisplayVersion,Publisher | Sort DisplayName
```
::: field النتيجة المتوقعة
جدول البرامج.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-itemproperty>

مدمج
::: end

::: card
id: p2-652
title: DISM /Get-Features — فحص ميزات Windows
origin: الجزء الثاني: أدوات Windows المدمجة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 652–676
::: field ببساطة
أمر بيعرض ميزات Windows المفعّلة واللي مش مفعّلة.
تحتاجه لما تحب تفعّل أو تقفل ميزة زي دعم .NET القديم.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 8+؛ تختلف أسماء الميزات والتوفر بحسب الإصدار.
::: field مستوى الخطر
منخفضة للقراءة فقط؛ تغيير الميزة يتطلب مراجعة توافق وصلاحيات Administrator
::: field المتطلبات
لا شيء
::: field الخطوات
**الفئة:** Windows Hidden Commands & Features

**البيئة:** CMD

**النوع:** تشخيص/معلومات

يسرد ميزات Windows المفعّلة والمعطّلة (مثل .NET Framework 3.5 أو مكونات Hyper-V/Sandbox عند دعمها). توفر الميزة يتوقف على طبعة Windows والجهاز.

**طريقة الاستخدام:** أمر الاستعلام للقراءة فقط. لا تفعّل ميزة إلا عند الحاجة وبعد التحقق من دعم الطبعة والمتطلبات؛ قد تحتاج NetFx3 إلى مصدر مطابق أو Windows Update.

**الفائدة:** معرفة حالة المكونات قبل التغيير.

---
::: field الأمر أو المسار
```bat
DISM /Online /Get-Features /Format:Table
```

- `DISM /Online /Enable-Feature /FeatureName:NetFx3 /All`
  - `DISM /Online /Enable-Feature /FeatureName:Containers-DisposableClientVM /All` (لـWindows Sandbox على طبعة مدعومة)
::: field النتيجة المتوقعة
جدول بالميزات وحالتها.
::: field التراجع
بعد التحقق من الاسم الصحيح فقط: `DISM /Online /Disable-Feature /FeatureName:<FeatureName>`؛ قد يتطلب ذلك إعادة تشغيل ويعطّل الوظيفة المعتمدة عليها.
::: field المصدر
<https://learn.microsoft.com/windows-hardware/manufacture/desktop/enable-or-disable-windows-features-using-dism>

مدمج
::: end

::: card
id: p3-812
title: WMIC (Windows Management Instrumentation)
origin: الجزء الثالث: CMD المتقدم › 3.1. أوامر CMD المتقدمة › الأسطر 812–829
::: field ببساطة
أداة قديمة بتسأل الجهاز عن بياناته زي الرقم التسلسلي للوحة الأم.
تحتاجه لما تحتاج بيانات العتاد، وخد بالك إن الأداة اتلغت في النسخ الجديدة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10
::: field مستوى الخطر
منخفض — الأمثلة المعروضة استعلامات قراءة فقط (تقدير)
::: field المتطلبات
CMD عادي للاستعلامات؛ الأداة مهجورة رسمياً وقد لا تكون موجودة في تثبيت Windows 11 حديث
::: field الخطوات
⚠️ **ملاحظة:** تم إهمال هذه الأداة رسمياً في Windows 10/11. استخدم PowerShell بدلاً منها للمهام الجديدة. الأوامر التالية مُدرجة للتوافق مع الأنظمة القديمة فقط.

**إلغاء تثبيت البرامج:** لا تستخدم `wmic product ... call uninstall`؛ استعلام Win32_Product قد يطلق فحوص/إصلاحات Windows Installer، وWMIC متقادم. استخدم **Settings → Apps → Installed apps → Uninstall** أو أداة الشركة المصنّعة.

**معرفة الرقم التسلسلي للجهاز:**

💡 **البديل الحديث في PowerShell:**

```powershell

Get-CimInstance Win32_BIOS | Select SerialNumber

Get-CimInstance Win32_BaseBoard | Select Product,Manufacturer,Version,SerialNumber

```

📚 **مرجع:** [Microsoft - WMIC Deprecation](https://learn.microsoft.com/en-us/windows/win32/wmisdk/wmic)
::: field الأمر أو المسار
```cmd
wmic bios get serialnumber
wmic baseboard get product,Manufacturer,version,serialnumber
```
::: field النتيجة المتوقعة
يظهر الرقم التسلسلي للوحة الأم/BIOS أو بيانات اللوحة كنص في نافذة CMD (تقدير)
::: field التراجع
لا ينطبق — استعلام قراءة فقط
::: field المصدر
https://learn.microsoft.com/en-us/windows/win32/wmisdk/wmic
::: end

::: card
id: p3-831
title: Cipher (الحذف الآمن)
origin: الجزء الثالث: CMD المتقدم › 3.1. أوامر CMD المتقدمة › الأسطر 831–840
::: field ببساطة
بيكتب فوق المساحة الفاضية في القرص عشان البيانات المحذوفة متترجعش.
تحتاجه قبل ما تبيع الجهاز أو تشيل بيانات حساسة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
تحذير — قد يسبب مشاكل
::: field المتطلبات
صلاحيات المسؤول (Administrator) ومساحة حرة كافية على القرص المستهدف (تقدير)
::: field الخطوات
⚠️ **تحذير:** هذا الأمر يستغرق ساعات طويلة ويمنع استعادة البيانات نهائيًا.

**مسح المساحة الفارغة في القرص C:**

💡 **نصيحة:** استبدل `C:` بالقرص المستهدف. تأكد من وجود مساحة كافية.

📚 **مرجع:** [Microsoft - Cipher](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cipher)
::: field الأمر أو المسار
```cmd
cipher /w:C:
```
::: field النتيجة المتوقعة
يمسح المساحة الفارغة على القرص بكتابة بيانات فوقها، ويستغرق وقتاً طويلاً بحسب حجم القرص (تقدير)
::: field التراجع
لا ينطبق — البيانات الممسوحة لا تُستعاد
::: field المصدر
https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cipher
::: end

::: card
id: p3-842
title: Driverquery (كشف التعريفات)
origin: الجزء الثالث: CMD المتقدم › 3.1. أوامر CMD المتقدمة › الأسطر 842–851
::: field ببساطة
بيعمل تقرير بكل التعريفات اللي على الجهاز.
تحتاجه قبل تحديث النظام أو لما تحب تحفظ نسخة من قائمة التعريفات.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
منخفض — قراءة فقط (تقدير)
::: field المتطلبات
CMD عادي؛ الكتابة إلى جذر C: قد تحتاج مسؤول، ويمكن استخدام مسار في مجلد المستخدم (تقدير)
::: field الخطوات
**تقرير كامل عن التعريفات:**

💡 **للبحث عن تعريفات غير موقعة (مؤشر على Rootkits):**

```cmd

driverquery /v | findstr "False"

```
::: field الأمر أو المسار
```cmd
driverquery /v /fo list > C:\drivers_report.txt
```
::: field النتيجة المتوقعة
ملف C:\drivers_report.txt يحتوي قائمة التعريفات مع الحالة والتاريخ ومسار كل ملف (تقدير)
::: field التراجع
لا ينطبق — قراءة فقط؛ احذف ملف التقرير إن أردت
::: field المصدر
https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/driverquery
::: end

::: card
id: p3-855
title: الاستيلاء على الملكية (Take Ownership)
origin: الجزء الثالث: CMD المتقدم › 3.2. إدارة الصلاحيات (NTFS Permissions) › الأسطر 855–860
::: field ببساطة
بياخد ملكية ملف أو مجلد من حساب تاني لصالحك.
تحتاجه لما Windows يقولك مش عندك صلاحية تعديل ملف، وانت المسؤول عن الجهاز.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
متوسط — يغيّر مالك الملف، و/a يمنح الملكية لمجموعة Administrators (تقدير)
::: field المتطلبات
صلاحيات المسؤول (Administrator)
::: field الخطوات
`/a` تعطي الملكية لمجموعة Administrators وليس للمستخدم الحالي.
::: field الأمر أو المسار
```cmd
takeown /f "C:\Windows\System32\example.exe" /a
```
::: field النتيجة المتوقعة
رسالة نجاح لكل ملف أو مجلد، ويصبح Administrators مالك الكائن مع /a (تقدير)
::: field التراجع
سجّل المالك الأصلي من Security → Advanced قبل التنفيذ وأعده يدوياً؛ لا يوجد أمر تراجع مضمون (تقدير)
::: field المصدر
https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/takeown
::: end

::: card
id: p3-862
title: منح صلاحيات كاملة
origin: الجزء الثالث: CMD المتقدم › 3.2. إدارة الصلاحيات (NTFS Permissions) › الأسطر 862–868
::: field ببساطة
بيغيّر مين يقدر يقرا أو يعدّل ملف أو مجلد.
تحتاجه لما محتاج تدّي حساب صلاحية على ملف معين.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
متوسط — يمنح صلاحية كاملة (F) على الملف (تقدير)
::: field المتطلبات
صلاحيات المسؤول لتعديل ACL ملفات داخل System32 (تقدير)
::: field الخطوات
💡 **للتراجع:** `icacls "..." /reset`

📚 **مرجع:** [Microsoft - Icacls](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls)
::: field الأمر أو المسار
```cmd
icacls "C:\Windows\System32\example.exe" /grant Administrators:F
```
::: field النتيجة المتوقعة
رسالة processed file، ويصبح للمجموعة حق Full control على الملف (تقدير)
::: field التراجع
icacls "C:\Windows\System32\example.exe" /reset لإعادة الوراثة من المجلد الأب
::: field المصدر
https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls
::: end

::: card
id: p3-870
title: 3.3. شبكات CMD المتقدمة
origin: الجزء الثالث: CMD المتقدم › 3.3. شبكات CMD المتقدمة › الأسطر 870–889
::: field ببساطة
أوامر شبكة قديمة بتعرض شبكات الواي فاي المحفوظة وتعيد ضبط إعدادات الشبكة.
تحتاجه لما النت يتلخبط أو تنسى كلمة سر شبكة محفوظة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
متوسط — أوامر reset تعيد ضبط مكدس الشبكة وتتطلب إعادة تشغيل (تقدير)
::: field المتطلبات
CMD كمسؤول لأوامر reset ولعرض كلمة سر الشبكة (تقدير)
::: field الخطوات
**عرض كلمة مرور شبكة Wi-Fi محفوظة (لشبكتك/جهازك فقط):**

🔴 قد يُظهر هذا الأمر كلمة المرور نصاً صريحاً؛ لا تشارك المخرجات أو تسجيل الشاشة. استخدمه فقط إذا كنت مخولاً لإدارة ملف الشبكة.

**إعادة ضبط مكدس الشبكة (خطوة تشخيص أخيرة):**

قد تعيد ضبط تكوين TCP/IP وتتطلب إعادة تشغيل؛ سجّل IP/DNS الثابت وVPN وإعدادات محول خاصة بالمؤسسة أولاً. لا تستخدمها لمجرد تغيير شبكة عادي.

💡 **متى تستخدم:** بعد انقطاع الإنترنت الغامض، أو تغيير الشبكة.

📚 **مرجع:** [Microsoft - Netsh](https://learn.microsoft.com/en-us/windows-server/networking/technologies/netsh/netsh)
::: field الأمر أو المسار
```cmd
netsh wlan show profile name="اسم_الشبكة" key=clear
```

```cmd
netsh int ip reset
netsh winsock reset
ipconfig /flushdns
```
::: field النتيجة المتوقعة
يظهر Key Content لكلمة سر الشبكة؛ وأوامر reset تسجّل إعادة تعيين الإعدادات وتطلب إعادة التشغيل (تقدير)
::: field التراجع
لا تراجع تلقائي: سجّل IP/DNS الثابت وإعدادات VPN قبل التنفيذ وأعدها بعد إعادة التشغيل (تقدير)
::: field المصدر
https://learn.microsoft.com/en-us/windows-server/networking/technologies/netsh/netsh
::: end

::: card
id: p3-895
title: robocopy /E /L — معاينة نسخ دون حذف
origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 895–912
::: field ببساطة
بيوريك نتيجة النسخ قبل ما ينفّذها فعلاً، من غير ما يحذف أو يكتب حاجة.
تحتاجه قبل أي نسخ احتياطي كبير، تتأكد إن الملفات اللي هتتنقل صح.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (robocopy مدمج من Vista) (تقدير)
::: field مستوى الخطر
منخفضة مع `/L`
::: field المتطلبات
تحقق من مساري المصدر والوجهة وأن الوجهة وسيط النسخ الصحيح.
::: field الخطوات
**الفئة:** File & Directory Operations

**البيئة:** CMD

**النوع:** معاينة

يعرض الملفات المقترح نسخها من المصدر إلى الوجهة دون تنفيذ النسخ أو حذف ملفات الوجهة.

**طريقة الاستخدام:** راجع القائمة أولاً. بعد التحقق، أزل `/L` لتنفيذ النسخ؛ `/E` لا يحذف الملفات الإضافية الموجودة في الوجهة.

- **لا تستخدم `/MIR` كنسخة احتياطية:** هذا الخيار يعكس المصدر على الوجهة ويحذف من الوجهة ما لا يوجد في المصدر.
::: field الأمر أو المسار
```bat
robocopy D:\Src E:\Backup /E /R:2 /W:2 /MT:8 /L /NP /NDL
```
::: field النتيجة المتوقعة
تقرير معاينة للملفات.
::: field التراجع
النسخ المنفذ قابل للكتابة فوق الملفات؛ احتفظ بنسخ منفصلة واختبر استعادة عينة.
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/robocopy>
::: end

::: card
id: p3-914
title: certutil -hashfile / Get-FileHash
origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 914–934
::: field ببساطة
بيحسب بصمة الملف عشان تتأكد إنه متغيّرش أو إن التحميل كامل.
تحتاجه بعد تنزيل ملف كبير أو نسخة Windows، تقارن البصمة بالموقع الرسمي.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 4+ / certutil Windows 7+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** File & Directory Operations

**البيئة:** PowerShell

**النوع:** تشخيص

حساب بصمة ملف (SHA256…) للتحقق من سلامة التنزيلات.

**طريقة الاستخدام:** في CMD: certutil -hashfile file.iso SHA256

**الفائدة:** التحقق من ملفات ISO والبرامج.
::: field الأمر أو المسار
```powershell
Get-FileHash .\file.iso -Algorithm SHA256
```

- `certutil -hashfile file.iso SHA256`
::: field النتيجة المتوقعة
قيمة الهاش للمقارنة.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.utility/get-filehash>

مدمج
::: end

::: card
id: p3-959
title: attrib — كشف وإخفاء الملفات
origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 959–979
::: field ببساطة
بيشيل أو يحط علامة الإخفاء والنظام على الملفات.
تحتاجه لما ملف مخفي مش ظاهر، أو تحب تخفي ملف بنفسك.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 2000+
::: field مستوى الخطر
متوسطة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Windows Hidden Commands & Features

**البيئة:** CMD

**النوع:** تعديل

يعرض أو يغيّر سمات الملف (مخفي، نظام، للقراءة فقط).

**طريقة الاستخدام:** مفيد لفلاشة فيها ملفات اختفت بسبب فيروس اختصارات. لا تنفذه على C:\.

**الفائدة:** استعادة ملفات مخفية.
::: field الأمر أو المسار
```bat
attrib -h -s /s /d E:\*
```

- `attrib +h secret.txt`
::: field النتيجة المتوقعة
تظهر الملفات المخفية.
::: field التراجع
attrib +h +s
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/attrib>

مدمج
::: end

::: card
id: p3-981
title: mklink — روابط رمزية ووصلات
origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 981–1001
::: field ببساطة
بيعمل اختصار لمسار أو مجلد كأنه قرص حقيقي.
تحتاجه لما مسار طويل أو مجلد جوه درايف تاني وتحب توصل له بسرعة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows Vista+
::: field مستوى الخطر
متوسطة
::: field المتطلبات
لا شيء

Administrator (للرمزية /D ما لم يُفعّل Developer Mode)
::: field الخطوات
**الفئة:** Windows Hidden Commands & Features

**البيئة:** CMD

**النوع:** تعديل

ينشئ رابطًا رمزيًا أو وصلة (Junction) لنقل مجلد كبير لقرص آخر دون كسر المسارات.

**طريقة الاستخدام:** انقل المجلد أولًا إلى الوجهة ثم أنشئ الوصلة بالمسار الأصلي.

**الفائدة:** تحرير القرص C: دون تغيير إعدادات البرامج.
::: field الأمر أو المسار
```bat
mklink /J C:\Users\Me\Big D:\Big
```

- `mklink /D C:\link D:\target`
::: field النتيجة المتوقعة
مجلد يظهر بالمسارين.
::: field التراجع
rmdir C:\Users\Me\Big (يحذف الوصلة فقط)
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/mklink>

مدمج
::: end

::: card
id: p3-1003
title: fsutil file createnew — ملف اختبار
origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1003–1021
::: field ببساطة
بيعمل ملف بحجم معين بسرعة عشان تجرب بيه حاجة.
تحتاجه لما تحب تختبر مساحة القرص أو سرعة النسخ.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows XP+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Windows Hidden Commands & Features

**البيئة:** CMD

**النوع:** تعديل

ينشئ ملفًا بحجم محدد لاختبار السرعة أو المساحة.

**طريقة الاستخدام:** الحجم بالبايت (1 جيجا هنا).

**الفائدة:** اختبار النسخ والشبكة.
::: field الأمر أو المسار
```bat
fsutil file createnew C:\test.bin 1073741824
```
::: field النتيجة المتوقعة
ملف 1GB.
::: field التراجع
del C:\test.bin
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/fsutil-file>

مدمج
::: end

::: card
id: p3-1023
title: tar — أرشفة مدمجة
origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1023–1043
::: field ببساطة
أمر أرشفة مدمج بيعمل ملف مضغوط أو يفكّه.
تحتاجه لما تحب تضغط مجلد من غير ما تنزّل برنامج.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 1803+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
bsdtar مدمج بـ Windows 10 1803+

عادي
::: field الخطوات
**الفئة:** File & Directory Operations

**البيئة:** CMD

**النوع:** تعديل

ينشئ ويفك أرشيفات zip وtar دون برامج إضافية.

**طريقة الاستخدام:** الامتداد يحدد الصيغة. للفك: tar -xf out.zip -C D:\dest

**الفائدة:** ضغط سريع بلا تثبيت.
::: field الأمر أو المسار
```bat
tar -a -c -f C:\out.zip -C C:\Docs .
```

- `tar -xf C:\out.zip -C D:\dest`
::: field النتيجة المتوقعة
ملف الأرشيف.
::: field التراجع
احذف الأرشيف
::: field المصدر
<https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands>

مدمج
::: end

::: card
id: p3-1045
title: quser — من مسجّل الدخول على الجهاز
origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1045–1065
::: field ببساطة
بيوريك مين مسجّل دخول على الجهاز دلوقتي.
تحتاجه على جهاز فيه أكتر من مستخدم أو لما تحب تقفل جلسة قديمة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows Vista+ (Pro/Enterprise)
::: field مستوى الخطر
منخفضة
::: field المتطلبات
Windows Pro أو أعلى (غير متوفر في Home)

عادي
::: field الخطوات
**الفئة:** User & Permission Management

**البيئة:** CMD

**النوع:** معلومات

يعرض جلسات المستخدمين النشطة (محلية أو RDP) ووقت الدخول.

**طريقة الاستخدام:** للجهاز البعيد: quser /server:اسم_الجهاز

**الفائدة:** كشف جلسة RDP غير متوقعة أو مستخدم متصل.
::: field الأمر أو المسار
```bat
quser
```

- `query session`
::: field النتيجة المتوقعة
جدول جلسات بوقت الدخول.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/quser>

مدمج
::: end

::: card
id: p3-1067
title: fc /b — مقارنة ملفين بايت ببايت
origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1067–1087
::: field ببساطة
بيقارن ملفين وبيقولك الفرق بينهم.
تحتاجه لما تشك إن ملف اتغيّر أو نسخة اتعدلت.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 2000+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** File & Directory Operations

**البيئة:** CMD

**النوع:** تشخيص

يقارن ملفين ثنائيين ويعرض الفروقات.

**طريقة الاستخدام:** للنصوص: fc a.txt b.txt

**الفائدة:** التأكد من سلامة نسخة بعد النقل.
::: field الأمر أو المسار
```bat
fc /b original.iso copy.iso
```

- `fc /n a.txt b.txt`
::: field النتيجة المتوقعة
FC: no differences encountered إن تطابقا.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/fc>

مدمج
::: end

::: card
id: p3-1089
title: subst — قرص افتراضي لمسار طويل
origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1089–1109
::: field ببساطة
بيخلي مسار طويل يظهر كأنه قرص بحرف.
تحتاجه لما برنامج قديم مش قادر يتعامل مع مسار طويل.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 2000+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Productivity & Time-Saving Commands

**البيئة:** CMD

**النوع:** تعديل

يعيّن حرف قرص لمجلد عميق فيصبح الوصول إليه قصيرًا.

**طريقة الاستخدام:** للإزالة: subst X: /d. لا يبقى بعد إعادة التشغيل.

**الفائدة:** اختصار مسارات طويلة أو تجاوز حد 260 حرفًا.
::: field الأمر أو المسار
```bat
subst X: C:\Projects\Client\2026\Reports
```

- `subst`
::: field النتيجة المتوقعة
يظهر X: كقرص جديد.
::: field التراجع
subst X: /d
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/subst>

مدمج
::: end

::: card
id: p3-1111
title: tree /f — شجرة المجلدات
origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1111–1132
::: field ببساطة
بيرسم شكل المجلدات والملفات جوه بعض كشجرة.
تحتاجه لما تحب تشوف تنظيم مجلد كبير في نظرة واحدة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows XP+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** File & Directory Operations

**البيئة:** CMD

**النوع:** معلومات

يطبع بنية المجلدات والملفات على شكل شجرة للتوثيق.

**طريقة الاستخدام:** /a لحروف ASCII فقط حتى لا يتخرّب النص.

**الفائدة:** توثيق مشروع أو مشاركة بنية مجلدات.

---
::: field الأمر أو المسار
```bat
tree C:\Project /f /a > tree.txt
```
::: field النتيجة المتوقعة
ملف نصي بالبنية.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/tree>

مدمج
::: end

::: card
id: p4-1141
title: 4.1. تجاوز سياسة التنفيذ (Execution Policy)
origin: الجزء الرابع: PowerShell المتقدم › 4.1. تجاوز سياسة التنفيذ (Execution Policy) › الأسطر 1141–1158
::: field ببساطة
بيشغّل سكربت مرة واحدة من غير ما تغيّر إعداد الجهاز الدائم.
تحتاجه لما سكربت محتاج تشغيل لكن النظام مانع السكربتات.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (PowerShell 5.1 و7) (تقدير)
::: field مستوى الخطر
تحذير — قد يسبب مشاكل
::: field المتطلبات
PowerShell؛ تغيير السياسة على مستوى الجهاز أو المستخدم يحتاج مسؤول (تقدير)
::: field الخطوات
⚠️ **تحذير:** تغيير هذه السياسة يقلل من أمان النظام.

**الطريقة المؤقتة (للسكربت الحالي فقط):**

استخدم هذا فقط لسكربت تعرف مصدره ومحتواه، على ملف محلي موثوق؛ لا تتجاوز التحذير لتشغيل تنزيل مجهول.

لا تغيّر `LocalMachine` إلى `Unrestricted` أو `Bypass` كحل عام. Execution Policy طبقة توجيه وليست حدّاً أمنياً يمنع مهاجماً؛ تحقّق من مصدر السكربت وتوقيعه ومحتواه، والتزم بسياسة المؤسسة.

📚 **مرجع:** [Microsoft - Execution Policy](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/set-executionpolicy)
::: field الأمر أو المسار
```powershell
PowerShell.exe -ExecutionPolicy Bypass -File .\Script.ps1
```

**استثناء مؤقت لعملية PowerShell الحالية فقط (ليس ضبطاً دائماً):**

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```
::: field النتيجة المتوقعة
يعمل السكربت المحلي رغم السياسة المقيدة، وSet-ExecutionPolicy -Scope Process تسري على النافذة الحالية فقط (تقدير)
::: field التراجع
أغلق النافذة (انتهاء Scope Process)، أو أعد السياسة السابقة بـ Set-ExecutionPolicy -Scope <النطاق> -ExecutionPolicy <القيمة الأصلية>
::: field المصدر
https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/set-executionpolicy
::: end

::: card
id: p4-1160
title: 4.2. أوامر One-Liner قوية
origin: الجزء الرابع: PowerShell المتقدم › 4.2. أوامر One-Liner قوية › الأسطر 1160–1181
::: field ببساطة
أوامر سريعة بتنزّل ملف أو تفتح صفحة أو تدوّر في النظام بسطر واحد.
تحتاجه لما تحب تعمل شغل متكرر بسرعة من غير واجهة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (PowerShell 5.1+) (تقدير)
::: field مستوى الخطر
منخفض إلى متوسط — أوامر قراءة وتنزيل؛ لا تنفّذ الملف المنزّل (تقدير)
::: field المتطلبات
PowerShell؛ Export-WindowsDriver يحتاج مسؤول (تقدير)
::: field الخطوات
**تحميل ملف من الإنترنت (لا ينفّذه):**

لا تشغّل الملف بعد تنزيله لمجرد نجاح التحميل؛ تحقق من النطاق الرسمي والتوقيع الرقمي و/أو SHA-256 المنشور، وافحصه بـDefender. لا تستخدم روابط تنزيل من مصادر غير موثوقة.

**أكبر 10 ملفات داخل مجلد المستخدم (قد يستغرق وقتاً):**

لا تشغّل المسح على جذر كل الأقراص كروتين؛ قد يستغرق وقتاً طويلاً، ولا تحذف ملفاً لمجرد حجمه قبل معرفة وظيفته ونسخه.

**تصدير جميع تعريفات الجهاز:**

💡 **استبدل** `D:\DriversBackup` بالمسار المناسب لجهازك.

📚 **مرجع:** [Microsoft - Export-WindowsDriver](https://learn.microsoft.com/en-us/powershell/module/dism/export-windowsdriver)
::: field الأمر أو المسار
```powershell
Invoke-WebRequest -Uri "https://example.com/file.exe" -OutFile "$env:USERPROFILE\Downloads\file.exe"
```

```powershell
Get-ChildItem "$env:USERPROFILE" -File -Recurse -ErrorAction SilentlyContinue |
    Sort-Object Length -Descending |
    Select-Object -First 10 FullName, @{Name="MB";Expression={[math]::Round($_.Length / 1MB,1)}}
```

```powershell
Export-WindowsDriver -Online -Destination "D:\DriversBackup"
```
::: field النتيجة المتوقعة
ملف في مجلد Downloads، أو قائمة أكبر 10 ملفات بالحجم، أو نسخ التعريفات إلى مجلد الوجهة (تقدير)
::: field التراجع
لا ينطبق — لا تغيير على إعدادات النظام؛ احذف الملف المنزّل أو مجلد النسخ إن لم تحتجه
::: field المصدر
https://learn.microsoft.com/en-us/powershell/module/dism/export-windowsdriver
::: end

::: card
id: p4-1183
title: 4.3. إدارة العمليات والخدمات
origin: الجزء الرابع: PowerShell المتقدم › 4.3. إدارة العمليات والخدمات › الأسطر 1183–1194
::: field ببساطة
بيعرض العمليات والخدمات الشغالة وتقدر تتحكم فيها.
تحتاجه لما برنامج بياكل الجهاز أو خدمة واقفة ومحتاج تشوفها.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
منخفض — قراءة فقط بلا تغيير
::: field المتطلبات
PowerShell عادي؛ قراءة بعض خصائص الخدمات قد تحتاج مسؤول (تقدير)
::: field الخطوات
**عرض عمليات Edge (للقراءة فقط):**

أغلق المتصفح بالطريقة المعتادة لحفظ الجلسة. `Stop-Process -Force` قد يفقد بيانات غير محفوظة؛ لا تستخدمه جماعياً إلا عند تعطل عملية محددة وبعد مراجعة رقمها.

**الخدمات التي تعمل حاليًا:**
::: field الأمر أو المسار
```powershell
Get-Process | Where-Object {$_.ProcessName -like "*Edge*"} | Select-Object ProcessName, Id, CPU, WorkingSet
```

```powershell
Get-Service | Where-Object {$_.Status -eq 'Running'}
```
::: field النتيجة المتوقعة
جدول بعمليات Edge (الاسم، المعرّف، CPU، الذاكرة) وجدول بالخدمات التي حالتها Running (تقدير)
::: field التراجع
لا ينطبق — قراءة فقط، لا تغيير على النظام
::: field المصدر
https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-process
::: end

::: card
id: p4-1196
title: 4.4. إدارة Microsoft Defender بأمان
origin: الجزء الرابع: PowerShell المتقدم › 4.4. إدارة Microsoft Defender بأمان › الأسطر 1196–1205
::: field ببساطة
قواعد التعامل مع حماية Windows من غير ما تعطّلها.
تحتاجه لما برنامج شغلك بيتقفل بسبب الحماية، تعرف الحل الصح.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (وحدة Defender) (تقدير)
::: field مستوى الخطر
متوسط — قراءة الحالة آمنة، لكن إضافة استثناء أو تعطيل حماية يقلل الأمان (تقدير)
::: field المتطلبات
PowerShell كمسؤول لأوامر Set-MpPreference وAdd-MpPreference (تقدير)
::: field الخطوات
🔴 لا تعطّل الحماية اللحظية ولا تضف استثناءات واسعة كحل للأداء أو لتثبيت برنامج مجهول. الاستثناءات تقلل نطاق الفحص وقد تخفي برمجيات ضارة؛ بعض الإعدادات تخضع لـTamper Protection أو لسياسة المؤسسة.

افتح **Windows Security → Virus & threat protection → Manage settings** لمراجعة الحالة. إذا حُظر ملف موثوق، تحقق من مصدره وتوقيعه وافحصه؛ لا تستثنِ مجلداً عاماً مثل Downloads أو مجلد أدوات مشترك. عند الحاجة المؤسسية، استخدم سياسة Defender المعتمدة ونطاقاً ضيقاً موثقاً، ثم أزل الاستثناء بعد انتهاء الحاجة.

للتشخيص، افحص سجل الحماية واسم التهديد وتفاصيل الكشف، وحدّث تعريفات الحماية. لا تستخدم أوامر PowerShell لتعطيل Defender أو إيقاف إرسال العينات كإجراء تحسين اعتيادي.

📚 **مرجع:** [Microsoft - Set-MpPreference](https://learn.microsoft.com/en-us/powershell/module/defender/set-mppreference)
::: field الأمر أو المسار
Get-MpComputerStatus | Select-Object AMServiceEnabled, RealTimeProtectionEnabled, AntivirusSignatureVersion (تقدير)
::: field النتيجة المتوقعة
حالة خدمة مكافحة الفيروسات والحماية اللحظية وإصدار التعريفات (تقدير)
::: field التراجع
لا ينطبق على أوامر القراءة؛ أي استثناء تضيفه يُزال بـ Remove-MpPreference (تقدير)
::: field المصدر
https://learn.microsoft.com/en-us/powershell/module/defender/set-mppreference
::: end

::: card
id: p4-1211
title: Get-Content -Wait — متابعة ملف سجل
origin: الجزء الرابع: PowerShell المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1211–1229
::: field ببساطة
بيعرض آخر سطور من ملف وهو بيتحدّث لحظة بلحظة.
تحتاجه لما تتابع سجل برنامج أو خدمة وانت بتستخدمها.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 3+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Productivity & Time-Saving Commands

**البيئة:** PowerShell

**النوع:** تشخيص

يعرض آخر أسطر ملف ويتابع الإضافات (مثل tail -f).

**طريقة الاستخدام:** Ctrl+C للخروج.

**الفائدة:** تتبّع الأخطاء لحظيًا.
::: field الأمر أو المسار
```powershell
Get-Content C:\logs\app.log -Tail 20 -Wait
```
::: field النتيجة المتوقعة
بث حي للسجل.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-content>

مدمج
::: end

::: card
id: p4-1231
title: Measure-Command — قياس زمن أمر
origin: الجزء الرابع: PowerShell المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1231–1249
::: field ببساطة
بيقيس الوقت اللي أمر معين بياخده.
تحتاجه لما تحب تعرف أمر أو سكربت بطيء قد إيه بالظبط.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 2+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Productivity & Time-Saving Commands

**البيئة:** PowerShell

**النوع:** معلومات

يقيس زمن تنفيذ كتلة أوامر.

**طريقة الاستخدام:** للمقارنة بين طريقتين لنفس العمل.

**الفائدة:** تحسين سكربتاتك.
::: field الأمر أو المسار
```powershell
Measure-Command { Get-ChildItem C:\Windows -Recurse -ErrorAction SilentlyContinue }
```
::: field النتيجة المتوقعة
TotalSeconds وغيرها.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.utility/measure-command>

مدمج
::: end

::: card
id: p4-1251
title: Start-BitsTransfer — تنزيل ملف
origin: الجزء الرابع: PowerShell المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1251–1269
::: field ببساطة
بينزّل ملف في الخلفية ويكمّل لو النت فصل.
تحتاجه لما تنزّل ملف كبير والاتصال عندك متقطع.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 7+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Task Automation & Scripting

**البيئة:** PowerShell

**النوع:** تعديل

تنزيل بخلفية BITS يستأنف عند الانقطاع.

**طريقة الاستخدام:** -Asynchronous لتنزيل في الخلفية.

**الفائدة:** تنزيلات كبيرة وغير مستقرة.
::: field الأمر أو المسار
```powershell
Start-BitsTransfer -Source https://example.com/file.zip -Destination C:\Downloads\file.zip
```
::: field النتيجة المتوقعة
الملف في المجلد المحدد.
::: field التراجع
احذف الملف
::: field المصدر
<https://learn.microsoft.com/powershell/module/bitstransfer/start-bitstransfer>

مدمج
::: end

::: card
id: p4-1271
title: سجل أوامر PowerShell وخصوصيته
origin: الجزء الرابع: PowerShell المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1271–1294
::: field ببساطة
بيوريك مكان حفظ أوامر PowerShell اللي كتبتها.
تحتاجه لو قلقان إن أوامرك فيها كلمة سر محفوظة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 5.1+
::: field مستوى الخطر
متوسطة
::: field المتطلبات
PSReadLine

عادي
::: field الخطوات
**الفئة:** Security & Privacy

**البيئة:** PowerShell

**النوع:** معلومات

يحدد ملف سجل أوامرك الذي قد يحوي كلمات سر وتوكنات كتبتها بالأوامر.

**طريقة الاستخدام:** للحذف: Remove-Item (Get-PSReadLineOption).HistorySavePath. افحصه قبل المشاركة.

**الفائدة:** منع تسرّب أسرار مكتوبة بالأوامر.

---
::: field الأمر أو المسار
```powershell
(Get-PSReadLineOption).HistorySavePath
```

- `Get-Content (Get-PSReadLineOption).HistorySavePath -Tail 20`
::: field النتيجة المتوقعة
مسار ملف ConsoleHost_history.txt.
::: field التراجع
لا رجوع بعد الحذف
::: field المصدر
<https://learn.microsoft.com/powershell/module/psreadline/get-psreadlineoption>

مدمج
::: end

::: card
id: p8-1353
title: Get-Process — أثقل العمليات
origin: الجزء الثامن: إدارة الخدمات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1353–1374
::: field ببساطة
بيعرض البرامج اللي بتاخد أكبر ذاكرة أو معالج.
تحتاجه أول ما الجهاز يبطأ، تعرف مين السبب.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 2+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Process & Service Management

**البيئة:** PowerShell

**النوع:** تشخيص

يعرض أكثر العمليات استهلاكًا للذاكرة أو المعالج.

**طريقة الاستخدام:** غيّر الترتيب إلى CPU لعرض الأكثر استخدامًا للمعالج.

**الفائدة:** إيجاد المتسبب في البطء.
::: field الأمر أو المسار
```powershell
Get-Process | Sort-Object WorkingSet64 -Descending | Select-Object -First 10 Name,Id,@{n='MB';e={[int]($_.WorkingSet64/1MB)}}
```

- `Get-Process | Sort CPU -Desc | Select -First 5 Name,CPU`
  - `Stop-Process -Name notepad`
::: field النتيجة المتوقعة
جدول بأعلى 10 عمليات.
::: field التراجع
Stop-Process لا يُتراجع عنه
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-process>

مدمج
::: end

::: card
id: p8-1376
title: tasklist /svc — العمليات وخدماتها
origin: الجزء الثامن: إدارة الخدمات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1376–1397
::: field ببساطة
بيعرض العمليات وكل خدمة شغالة جواها.
تحتاجه لما تحب تعرف أي خدمة متخفية جوه عملية واحدة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows XP+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Process & Service Management

**البيئة:** CMD

**النوع:** تشخيص

يربط كل عملية بالخدمات التي تستضيفها (مفيد مع svchost).

**طريقة الاستخدام:** /fi للتصفية، /m لعرض الوحدات المحمّلة.

**الفائدة:** معرفة أي خدمة داخل svchost تستهلك الموارد.
::: field الأمر أو المسار
```bat
tasklist /svc /fi "imagename eq svchost.exe"
```

- `tasklist /m ntdll.dll`
  - `tasklist /v /fo csv`
::: field النتيجة المتوقعة
قائمة PID مع أسماء الخدمات.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/tasklist>

مدمج
::: end

::: card
id: p8-1399
title: Win32_Process — سطر أوامر كل عملية
origin: الجزء الثامن: إدارة الخدمات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1399–1419
::: field ببساطة
بيوريك الأمر الكامل اللي شغّل كل عملية.
تحتاجه لما تشوف عملية غريبة ومحتاج تعرف اتشغلت إزاي.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 3+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Process & Service Management

**البيئة:** PowerShell

**النوع:** تشخيص

يعرض الأمر الكامل الذي شغّل كل عملية (غير متاح في Get-Process).

**طريقة الاستخدام:** أضف Where Name -eq 'chrome.exe' للتصفية.

**الفائدة:** كشف عمليات مريبة أو معاملات تشغيل.
::: field الأمر أو المسار
```powershell
Get-CimInstance Win32_Process | Select ProcessId,Name,CommandLine | Where CommandLine
```

- `Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Select CommandLine`
::: field النتيجة المتوقعة
قائمة بأسطر الأوامر.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/windows/win32/cimwin32prov/win32-process>

مدمج
::: end

::: card
id: p22-1523
title: 22.4. قياسات قراءة فقط للأمن والأداء
origin: الجزء الثاني والعشرون: دليل القياس والأداء (Benchmarking) › 22.4. قياسات قراءة فقط للأمن والأداء › الأسطر 1523–1545
::: field ببساطة
فحوصات بتقرا الحالة وتسجّلها من غير ما تغيّر أي إعداد.
تحتاجه قبل أي تعديل، عشان يكون عندك أرقام تقارن بيها.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
منخفض — قراءة فقط بلا تغيير
::: field المتطلبات
PowerShell؛ وحدة SpeculationControl تحتاج تثبيتاً من PowerShell Gallery (تقدير)
::: field الخطوات
نفّذ هذه الفحوصات لتسجيل الحالة ومقارنة الأداء دون تعطيل وسائل الحماية. كرر القياس بالشروط نفسها، ولا تعتبر أمراً واحداً تشخيصاً كاملاً.

```powershell

# يعرض حالة التخفيفات؛ يتطلب توفر SpeculationControl module

Get-SpeculationControlSettings

# اختبار ذاكرة قصير؛ سجّل النتيجة مع حالة VBS/HVCI

winsat mem

# احفظ وقت البدء يدوياً لمقارنة زمن الإغلاق

$start = Get-Date

# أغلق البرامج بالطريقة نفسها وسجّل الزمن يدوياً

# لقطة لموارد التطبيق؛ لا تقيس وحدها أثر Power Throttling

Get-Process | Where-Object {$_.Name -eq "YOUR_APP"} | Select-Object Name, CPU, WorkingSet

# يعرض حالة Microsoft Defender، وليس حالة Spectre/Meltdown

Get-MpComputerStatus | Select-Object AMServiceEnabled, RealTimeProtectionEnabled

```

⚠️ **لا تعطّل Spectre/Meltdown أو VBS/HVCI لمجرد إجراء Benchmark.** استخدم مقارنة قراءة فقط، وسجّل إعدادات الحماية جنباً إلى جنب مع نتيجة الاختبار؛ تحديث Windows ليس بديلاً عن إبقاء وسائل التخفيف مفعلة.
::: field الأمر أو المسار
```powershell
Get-SpeculationControlSettings
winsat mem
Get-MpComputerStatus | Select-Object AMServiceEnabled, RealTimeProtectionEnabled
```
::: field النتيجة المتوقعة
تقرير حالة التخفيفات ونتيجة اختبار الذاكرة وحالة Defender، لتسجيلها كخط أساس قبل أي مقارنة (تقدير)
::: field التراجع
لا ينطبق — قياسات للقراءة فقط
::: field المصدر
غير مذكور في المصدر
::: end

::: card
id: p22-1551
title: typeperf — عدّادات الأداء
origin: الجزء الثاني والعشرون: دليل القياس والأداء (Benchmarking) › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1551–1572
::: field ببساطة
بيسجّل أرقام أداء الجهاز كل فترة قصيرة.
تحتاجه لما تحب تقيس حمل المعالج أو الذاكرة على مدة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows XP+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** System Monitoring & Logging

**البيئة:** CMD

**النوع:** معلومات

يطبع قيم عدّادات الأداء (Performance Counters) في الطرفية أو CSV.

**طريقة الاستخدام:** -si الفاصل بالثواني، -sc عدد العيّنات، -o لحفظ CSV.

**الفائدة:** مراقبة CPU/RAM بسكربت دون واجهة.
::: field الأمر أو المسار
```bat
typeperf "\Processor(_Total)\% Processor Time" -si 2 -sc 5
```

- `typeperf "\Memory\Available MBytes" -sc 3`
  - `typeperf -q Memory`
::: field النتيجة المتوقعة
سطر لكل عيّنة بالقيمة والوقت.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/typeperf>

مدمج
::: end

::: card
id: p22-1574
title: logman — جمع عدّادات الأداء في الخلفية
origin: الجزء الثاني والعشرون: دليل القياس والأداء (Benchmarking) › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1574–1596
::: field ببساطة
بيجمع أرقام الأداء في الخلفية على شكل ملف.
تحتاجه لما تحب تراقب الجهاز فترة طويلة وترجع للنتايج بعدين.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows XP+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** System Monitoring & Logging

**البيئة:** CMD

**النوع:** تشخيص

ينشئ مجمّع بيانات أداء يعمل في الخلفية ويحفظ القيم في ملف.

**طريقة الاستخدام:** شغّله بـ logman start ثم أوقفه بـ logman stop، وافتح الملف الناتج (CSV/BLG).

**الفائدة:** رصد بطء متقطّع على مدى ساعات.
::: field الأمر أو المسار
```bat
logman create counter PerfLog -c "\Processor(_Total)\% Processor Time" "\Memory\Available MBytes" -si 5 -o C:\PerfLogs\perf
```

- `logman start PerfLog`
  - `logman stop PerfLog`
  - `logman delete PerfLog`
::: field النتيجة المتوقعة
ملف أداء يغطي فترة المراقبة.
::: field التراجع
logman delete PerfLog
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/logman>

مدمج
::: end

::: card
id: p22-1598
title: Get-Counter — عدّادات الأداء بـ PowerShell
origin: الجزء الثاني والعشرون: دليل القياس والأداء (Benchmarking) › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1598–1619
::: field ببساطة
نفس فكرة تسجيل الأداء بس بأوامر PowerShell.
تحتاجه لو مرتاح أكتر في PowerShell أو عايز تحفظ النتايج في ملف.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 2+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** System Monitoring & Logging

**البيئة:** PowerShell

**النوع:** معلومات

يقرأ عدّادات الأداء ككائنات يمكن تصفيتها وتصديرها.

**طريقة الاستخدام:** Get-Counter -ListSet * لاستكشاف العدّادات المتاحة.

**الفائدة:** بديل typeperf بكائنات.
::: field الأمر أو المسار
```powershell
Get-Counter '\Processor(_Total)\% Processor Time' -SampleInterval 2 -MaxSamples 5
```

- `Get-Counter '\Memory\Available MBytes' -Continuous`
  - `Get-Counter -ListSet Memory`
::: field النتيجة المتوقعة
عيّنات بقيمة العدّاد والوقت.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.diagnostics/get-counter>

مدمج
::: end

::: card
id: p22-1621
title: wpr — تسجيل أداء Windows
origin: الجزء الثاني والعشرون: دليل القياس والأداء (Benchmarking) › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1621–1642
::: field ببساطة
بيسجّل كل حاجة بتحصل في النظام لأغراض تحليل الأداء.
تحتاجه لما تحب حد خبير يحلل مشكلة أداء معقدة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء (التحليل يحتاج WPA من Windows ADK)

Administrator
::: field الخطوات
**الفئة:** System Diagnostics

**البيئة:** CMD

**النوع:** تشخيص

يسجّل أثرًا (ETL) للمعالج والقرص والإقلاع لتحليل عميق لاحقًا.

**طريقة الاستخدام:** أعد إنتاج المشكلة ثم: wpr -stop C:\trace.etl

**الفائدة:** تحديد سبب بطء الإقلاع أو التجمّد.
::: field الأمر أو المسار
```bat
wpr -start GeneralProfile -filemode
```

- `wpr -profiles`
  - `wpr -cancel`
::: field النتيجة المتوقعة
ملف ETL.
::: field التراجع
wpr -cancel
::: field المصدر
<https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands>

مدمج
::: end

::: card
id: p22-1644
title: tracerpt — تحويل ملفات ETL
origin: الجزء الثاني والعشرون: دليل القياس والأداء (Benchmarking) › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1644–1665
::: field ببساطة
بيحوّل ملف التتبع لصيغة تقدر تقراها في برامج تانية.
تحتاجه بعد ما تجمع تتبع أداء وعايز تفتحه في Excel.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows XP+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** System Monitoring & Logging

**البيئة:** CMD

**النوع:** تشخيص

يحوّل ملفات التتبع (ETL) إلى CSV أو XML قابلة للقراءة.

**طريقة الاستخدام:** يعمل مع مخرجات wpr وpktmon وlogman.

**الفائدة:** قراءة الأثر بدون برامج رسومية.

---
::: field الأمر أو المسار
```bat
tracerpt C:\trace.etl -o C:\trace.csv -of CSV -y
```
::: field النتيجة المتوقعة
تقارير CSV.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/tracerpt_1>

مدمج
::: end

::: card
id: p5-1793
title: 5.4. إعدادات الطاقة المتقدمة
origin: الجزء الخامس: تحسين الأداء الشامل › 5.4. إعدادات الطاقة المتقدمة › الأسطر 1793–1810
::: field ببساطة
بيتعامل مع خطط الطاقة: يعرضها أو يكررها أو يضيف خطة مخفية.
تحتاجه لما تحب تختار خطة طاقة أو تظهر خطة الأداء القصوى.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
منخفض — إنشاء خطة لا يغيّر الخطة النشطة؛ التبديل إليها يرفع الاستهلاك والحرارة (تقدير)
::: field المتطلبات
CMD كمسؤول لإنشاء خطة طاقة أو تغييرها (تقدير)
::: field الخطوات
**خطة Ultimate Performance (اختيارية):**

قد تنشئ نسخة من الخطة بالأمر التالي، لكنه لا يفعّلها تلقائياً ولا يضمن تحسناً في الأداء. سجّل الخطة الحالية، ووازن استهلاك الطاقة والحرارة قبل التبديل؛ على اللابتوب استخدم خطة الشركة المصنّعة/Windows أولاً.

**التحقق من أوضاع النوم:**

إذا ظهر **S0 Low Power Idle (Modern Standby)** فقط، فهذا يعني أن الجهاز يعلن دعم نمط Modern Standby بدلاً من S3 التقليدي. لا يدل ذلك وحده على عطل أو استنزاف؛ افحص تقرير SleepStudy/استهلاك البطارية إذا واجهت مشكلة فعلية.

📚 **مرجع:** [Microsoft — Powercfg command-line options](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options)
::: field الأمر أو المسار
```cmd
powercfg -duplicatescheme e9a42b02-d5df-448d-aa00-03f14749eb61
powercfg /list
```

```cmd
powercfg /a
```
::: field النتيجة المتوقعة
تظهر خطة Ultimate Performance في powercfg /list، ويعرض powercfg /a أوضاع النوم المدعومة (تقدير)
::: field التراجع
سجّل GUID الخطة الحالية من powercfg /list، ثم powercfg /setactive <GUID> للعودة وpowercfg /delete <GUID> لحذف الخطة المنشأة (تقدير)
::: field المصدر
https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options
::: end

::: card
id: p5-1953
title: 5.13. اختبار Core Parking (للتشخيص المتقدم فقط)
origin: الجزء الخامس: تحسين الأداء الشامل › 5.13. اختبار Core Parking (للتشخيص المتقدم فقط) › الأسطر 1953–1968
::: field ببساطة
بيعدّل إعداد متقدم في الطاقة عشان تختبر سلوك أنوية المعالج.
تحتاجه للتشخيص المتقدم بس، مش كتحسين يومي.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (الإصدارات المكتبية: Home وPro وEnterprise وEducation)
::: field مستوى الخطر
🟡 متقدم.
::: field المتطلبات
CMD كمسؤول لتغيير قيم powercfg (تقدير)
::: field الخطوات
**الآلية:** يتيح Core Parking لـWindows تقليل عدد الأنوية المنطقية المتاحة للأحمال الخفيفة لتوفير الطاقة. هذا سلوك طبيعي ولا يثبت وحده وجود تأخير محسوس؛ لا تعطل الركن كتحسين عام.

**التحقق:** افتح `perfmon` وأضف العداد `Processor Information(*)\Parking Status` إن كان متاحاً. عداد استخدام CPU عند الصفر في Resource Monitor لا يعني وحده أن النواة parked. أسماء العدادات قد تختلف حسب لغة Windows.

**اختبار مؤقت على طاقة الكهرباء (AC) فقط:** قبل التغيير، سجّل قيمة `CPMINCORES` الحالية لخطة الطاقة النشطة. يجعل ضبطها على 100% جميع الأنوية متاحة للجدولة ويعطل Core Parking ضمن تلك الخطة؛ لا يثبت أن الأداء سيتحسن.

قارن اللعبة/التطبيق نفسه مع الحرارة والطاقة، ثم أعد القيمة الأصلية المسجلة إذا لم يظهر تحسن واضح. لا تطبق هذا الإعداد على البطارية أو جهاز محمول كقاعدة عامة.

📚 **مرجع:** [Microsoft - CPMinCores](https://learn.microsoft.com/en-us/windows-hardware/customize/power-settings/options-for-core-parking-cpmincores) يوضح أن القيمة 100 تعطل خوارزمية Core Parking.
::: field الأمر أو المسار
```powershell
powercfg -setacvalueindex scheme_current sub_processor CPMINCORES 100
powercfg -setactive scheme_current
```
::: field النتيجة المتوقعة
يصبح CPMINCORES = 100 للخطة الحالية، أي لا يُوقف Windows أي نواة (تقدير)
::: field التراجع
أعد القيمة الأصلية: powercfg -setacvalueindex scheme_current sub_processor CPMINCORES <القيمة السابقة> ثم powercfg -setactive scheme_current (تقدير)
::: field المصدر
https://learn.microsoft.com/en-us/windows-hardware/customize/power-settings/options-for-core-parking-cpmincores
::: end

::: card
id: p5-2019
title: powercfg /energy — تقرير كفاءة الطاقة
origin: الجزء الخامس: تحسين الأداء الشامل › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2019–2041
::: field ببساطة
بيسجّل تقرير بمشاكل استهلاك الطاقة والبطارية.
تحتاجه لما البطارية تنزل بسرعة أو اللابتوب بيسخن.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 7+ (sleepstudy: 10+)
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** System Diagnostics

**البيئة:** CMD

**النوع:** تشخيص

يراقب النظام 60 ثانية ويولّد تقرير HTML عن مشاكل الطاقة والمؤقتات.

**طريقة الاستخدام:** أغلق البرامج الثقيلة أثناء الفحص لنتيجة دقيقة.

**الفائدة:** استنزاف البطارية وإيقاظ الجهاز دون سبب.
::: field الأمر أو المسار
```bat
powercfg /energy /output "%USERPROFILE%\energy.html"
```

- `powercfg /batteryreport`
  - `powercfg /sleepstudy`
  - `powercfg /requests`
::: field النتيجة المتوقعة
ملف HTML يسرد الأخطاء والتحذيرات.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options>

مدمج
::: end

::: card
id: p5-2043
title: Get-CimInstance — حالة الذاكرة
origin: الجزء الخامس: تحسين الأداء الشامل › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2043–2064
::: field ببساطة
بيقرا كمية الذاكرة الكلية والفاضية من النظام.
تحتاجه لما تحب تعرف الرام فعلاً قليلة ولا المشكلة في حاجة تانية.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 3+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** CPU & RAM Management

**البيئة:** PowerShell

**النوع:** معلومات

يقرأ الذاكرة الحرة والكلية من CIM (بديل wmic المهجور).

**طريقة الاستخدام:** القيم بالكيلوبايت.

**الفائدة:** استبدال wmic الذي أُزيل من Windows 11 الحديثة.
::: field الأمر أو المسار
```powershell
Get-CimInstance Win32_OperatingSystem | Select TotalVisibleMemorySize,FreePhysicalMemory
```

- `Get-CimInstance Win32_Processor | Select Name,NumberOfCores,LoadPercentage`
  - `Get-CimInstance Win32_PhysicalMemory | Select Capacity,Speed,Manufacturer`
::: field النتيجة المتوقعة
كائنات بقيم الذاكرة.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/cimcmdlets/get-ciminstance>

مدمج
::: end

::: card
id: p5-2066
title: compact /compactos — ضغط النظام
origin: الجزء الخامس: تحسين الأداء الشامل › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2066–2090
::: field ببساطة
بيضغط ملفات النظام عشان توفّر مساحة على القرص.
تحتاجه على جهاز بمساحة قليلة، وخد بالك إنه ممكن يبطّئ شوية.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10+
::: field مستوى الخطر
متوسطة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** System Optimization & Performance

**البيئة:** CMD

**النوع:** تعديل

يضغط ملفات Windows لتحرير عدة جيجابايتات.

**طريقة الاستخدام:** query للاستعلام فقط. always للتفعيل.

**الفائدة:** مساحة على أقراص صغيرة.

---
::: field الأمر أو المسار
```bat
compact /compactos:query
```

- `compact /compactos:always`
  - `compact /compactos:never`
::: field النتيجة المتوقعة
يعرض الحالة أو يضغط/يفك الضغط.
::: field التراجع
compact /compactos:never
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/compact>

مدمج
::: end

::: card
id: p11-2216
title: 11.3. نسخ التعريفات الحالية
origin: الجزء الحادي عشر: إدارة التعريفات › 11.3. نسخ التعريفات الحالية › الأسطر 2216–2223
::: field ببساطة
بينسخ كل تعريفات الجهاز لمجلد واحد.
تحتاجه قبل إعادة تثبيت Windows عشان ترجع التعريفات بسرعة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
منخفض — تصدير فقط؛ يكتب ملفات في مجلد الوجهة (تقدير)
::: field المتطلبات
CMD كمسؤول، ومجلد وجهة على قرص به مساحة كافية (تقدير)
::: field الخطوات
💡 **استبدل** `D:\MyDriversBackup` بالمسار المناسب.

📚 **مرجع:** [Microsoft - DISM Export-Driver](https://learn.microsoft.com/en-us/powershell/module/dism/export-windowsdriver)
::: field الأمر أو المسار
```cmd
dism /online /export-driver /destination:"D:\MyDriversBackup"
```
::: field النتيجة المتوقعة
مجلد لكل تعريف داخل D:\MyDriversBackup يحتوي ملفات .inf والملفات المرتبطة بها (تقدير)
::: field التراجع
لا ينطبق — لا يغيّر تعريفات النظام؛ احذف مجلد النسخة إن أردت
::: field المصدر
https://learn.microsoft.com/en-us/powershell/module/dism/export-windowsdriver
::: end

::: card
id: p11-2229
title: pnputil — الأجهزة ذات المشاكل
origin: الجزء الحادي عشر: إدارة التعريفات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2229–2250
::: field ببساطة
أداة مدمجة بتعرض الأجهزة اللي عندها مشكلة أو التعريفات المثبتة.
تحتاجه لما جهاز مش شغال ومحتاج تشوف مشكلته.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 2004+ (/enum-devices)
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Hardware & Driver Management

**البيئة:** CMD

**النوع:** تشخيص

يسرد الأجهزة التي بها خطأ ويصدّر حزم التعريفات.

**طريقة الاستخدام:** تصدير: pnputil /export-driver * D:\Drivers

**الفائدة:** نسخة احتياطية للتعريفات قبل إعادة تثبيت Windows.
::: field الأمر أو المسار
```bat
pnputil /enum-devices /problem
```

- `pnputil /export-driver * D:\Drivers`
  - `pnputil /enum-drivers`
::: field النتيجة المتوقعة
قائمة أجهزة بكود المشكلة.
::: field التراجع
غير مطلوب للقراءة
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/pnputil>

مدمج
::: end

::: card
id: p11-2252
title: Get-StorageReliabilityCounter — صحة الأقراص
origin: الجزء الحادي عشر: إدارة التعريفات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2252–2272
::: field ببساطة
بيقرا بيانات صحة القرص: الحرارة ونسبة الاستهلاك وساعات التشغيل.
تحتاجه لما تشك إن القرص بيقرب يبوظ.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 8+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
قرص يدعم التقارير

Administrator
::: field الخطوات
**الفئة:** Hardware & Driver Management

**البيئة:** PowerShell

**النوع:** تشخيص

يقرأ حرارة القرص وساعات التشغيل وأخطاء القراءة/الكتابة.

**طريقة الاستخدام:** قيم قد تكون فارغة حسب المتحكم.

**الفائدة:** توقّع فشل SSD/HDD.
::: field الأمر أو المسار
```powershell
Get-PhysicalDisk | Get-StorageReliabilityCounter | Select DeviceId,Temperature,Wear,PowerOnHours,ReadErrorsTotal
```

- `Get-PhysicalDisk | Select FriendlyName,MediaType,HealthStatus`
::: field النتيجة المتوقعة
مؤشرات صحة الأقراص.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/storage/get-physicaldisk>

مدمج
::: end

::: card
id: p11-2274
title: driverquery /si — تعريفات غير موقّعة
origin: الجزء الحادي عشر: إدارة التعريفات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2274–2294
::: field ببساطة
بيعرض التعريفات غير الموقّعة أو القديمة.
تحتاجه لما تشك إن تعريف مش أصلي هو سبب مشكلة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows XP+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Hardware & Driver Management

**البيئة:** CMD

**النوع:** تشخيص

يعرض حالة توقيع كل تعريف؛ التعريف غير الموقّع سبب شائع لعدم الاستقرار أو اختراق.

**طريقة الاستخدام:** ابحث عن FALSE في عمود IsSigned.

**الفائدة:** فحص تعريفات مشبوهة بعد انهيار أو شاشة زرقاء.
::: field الأمر أو المسار
```bat
driverquery /si /fo csv
```

- `driverquery /v /fo csv > drivers.csv`
::: field النتيجة المتوقعة
قائمة التعريفات وتوقيعها.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/driverquery>

مدمج
::: end

::: card
id: p11-2296
title: DISM /Get-Drivers — تعريفات خارجية وتصديرها
origin: الجزء الحادي عشر: إدارة التعريفات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2296–2316
::: field ببساطة
بيعرض أو يصدّر تعريفات الجهاز من صورة النظام.
تحتاجه لما تحب تحفظ التعريفات أو تشيل تعريف قديم.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 8+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Hardware & Driver Management

**البيئة:** CMD

**النوع:** تشخيص

يسرد تعريفات طرف ثالث المثبّتة ويصدّرها لمجلد.

**طريقة الاستخدام:** التصدير: DISM /Online /Export-Driver /Destination:D:\Drivers

**الفائدة:** حفظ التعريفات قبل إعادة تثبيت Windows.
::: field الأمر أو المسار
```bat
DISM /Online /Get-Drivers /Format:Table
```

- `DISM /Online /Export-Driver /Destination:D:\Drivers`
::: field النتيجة المتوقعة
جدول بالتعريفات.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/en-us/powershell/module/dism/export-windowsdriver>

مدمج
::: end

::: card
id: p11-2318
title: pnputil /disable-device — تعطيل جهاز من الطرفية
origin: الجزء الحادي عشر: إدارة التعريفات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2318–2341
::: field ببساطة
بيوقف جهاز أو يشغّله من سطر الأوامر.
تحتاجه لما جهاز معلّق ومحتاج تعطله وتشغله تاني.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 2004+
::: field مستوى الخطر
متوسطة
::: field المتطلبات
InstanceId من Get-PnpDevice

Administrator
::: field الخطوات
**الفئة:** Hardware & Driver Management

**البيئة:** CMD

**النوع:** تعديل

يعطّل جهازًا أو يفعّله بمعرّفه دون مدير الأجهزة.

**طريقة الاستخدام:** التفعيل: pnputil /enable-device /instanceid "<InstanceId>"

**الفائدة:** إعادة تشغيل كرت شبكة أو USB في سكربت.

---
::: field الأمر أو المسار
```bat
pnputil /disable-device /instanceid "<InstanceId>"
```

- `pnputil /restart-device /instanceid "<InstanceId>"`
::: field النتيجة المتوقعة
يتوقف الجهاز.
::: field التراجع
pnputil /enable-device /instanceid "<InstanceId>"
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/pnputil>

مدمج
::: end

::: card
id: p16-2398
title: 16.4. تحسين أداء SSD
origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › 16.4. تحسين أداء SSD › الأسطر 2398–2420
::: field ببساطة
إعدادات بتخص أداء القرص الصلب الحديث: خدمة الخلفية وترتيب الحذف.
تحتاجه لو عندك SSD وحاسس إن أداءه مش زي المتوقع.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10، Windows Server 2012–2022، Windows 8.1، Windows 8، Windows Server 2008 R2، Windows 7 (Applies to في المرجع)
::: field مستوى الخطر
متوسط — يعتمد على الخيار المستخدم (تقدير)
::: field المتطلبات
CMD كمسؤول لأوامر fsutil وتغيير حالة الخدمة (تقدير)
::: field الخطوات
**ملاحظة بشأن SysMain وPrefetch:**
لا تعطّل SysMain لمجرد أن القرص SSD؛ اختبر أثر ذلك عند وجود مشكلة أداء قابلة للقياس، كما في [الفصل التمهيدي](#/c/intro) و[الفصل 8](#/c/p8). لا تغيّر إعدادات Prefetch عشوائياً؛ سجّل الحالة الأصلية وارجع عنها إذا لم يتحسن القياس.

**اختبار اختياري عند وجود مشكلة مثبتة فقط:**

**التحقق من تفعيل TRIM:**

`0` = TRIM مفعّل (جيد) | `1` = TRIM معطّل (اضبطه: `fsutil behavior set DisableDeleteNotify 0`)

**التحقق من وضع AHCI (مهم للأداء):**

📚 **مرجع:** [Microsoft - SSD Optimization](https://learn.microsoft.com/en-us/windows-hardware/drivers/storage/nvme-features-supported-by-storNVMe)
::: field الأمر أو المسار
```
الخدمة: SysMain → Disabled
```

```cmd
fsutil behavior query DisableDeleteNotify
```

```
Device Manager → IDE ATA/ATAPI controllers
يجب أن يظهر: "Standard SATA AHCI Controller" وليس "IDE"
```
::: field النتيجة المتوقعة
يعرض fsutil حالة Trim (0 = مفعّل)، ويظهر في Device Manager وحدة تحكم AHCI بدل IDE (تقدير)
::: field التراجع
أعد كل تغيير لقيمته السابقة: fsutil behavior set DisableDeleteNotify 0، وStartup type = Automatic لخدمة SysMain (تقدير)
::: field المصدر
https://learn.microsoft.com/en-us/windows-hardware/drivers/storage/nvme-features-supported-by-storNVMe
::: end

::: card
id: p16-2474
title: 16.8. تعطيل 8.3 Filename
origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › 16.8. تعطيل 8.3 Filename › الأسطر 2474–2501
::: field ببساطة
بيشوف أو يقفل نظام تسمية الملفات القديم اللي بيبطّئ البحث.
تحتاجه على أقراص كبيرة عشان تسرّع عرض الملفات.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10، Windows Server 2012–2022، Windows 8.1، Windows 8، Windows Server 2008 R2، Windows 7 (Applies to في المرجع)
::: field مستوى الخطر
🟢 آمن.
::: field المتطلبات
CMD كمسؤول (تقدير)
::: field الخطوات
**الآلية:** Windows يُنشئ اسم ملف قصير إضافي لكل ملف (موروث من DOS) لا يحتاجه أحد في 2026، لكنه يستهلك وقت المعالجة مع كل عملية قراءة/كتابة.

**التحقق من الحالة:**

- `0` = مفعّل (يُبطئ النظام)

- `1` = معطّل (أفضل)

**تعطيله:**

**تطبيقه على كل الأقراص:**

✅ **آمن** - التراجع بتغيير 1 إلى 0.
::: field الأمر أو المسار
```cmd
fsutil behavior query disable8dot3
```

```cmd
fsutil behavior set disable8dot3 1
```

```cmd
fsutil behavior set disable8dot3 C: 1
fsutil behavior set disable8dot3 D: 1
```
::: field النتيجة المتوقعة
يصبح disable8dot3 = 1 (معطّل)؛ والأمر على قرص محدد يغيّر إعداد ذلك القرص فقط (تقدير)
::: field التراجع
أعد القيمة 0: fsutil behavior set disable8dot3 0 (وعلى القرص: fsutil behavior set disable8dot3 C: 0)
::: field المصدر
https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/fsutil
::: end

::: card
id: p16-2503
title: 16.9. تعطيل Last Access Timestamp
origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › 16.9. تعطيل Last Access Timestamp › الأسطر 2503–2515
::: field ببساطة
بيقفل تسجيل وقت آخر فتح لكل ملف، وده بيقلل كتابة على القرص.
تحتاجه على SSD عشان يقلل الاستهلاك مع الوقت.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10، Windows Server 2012–2022، Windows 8.1، Windows 8، Windows Server 2008 R2، Windows 7 (Applies to في المرجع)
::: field مستوى الخطر
🟢 آمن جداً.
::: field المتطلبات
CMD كمسؤول (تقدير)
::: field الخطوات
**الآلية:** في كل مرة تفتح فيها ملفاً، Windows يُحدّث سمة "آخر وصول" في نظام الملفات، هذه الكتابة المستمرة تُبطئ الـ HDD وتُسرّع تآكل SSD مع مرور الوقت.

**تعطيله:**

✅ **آمن جداً** - لا تأثير على الاستخدام اليومي.
::: field الأمر أو المسار
```cmd
fsutil behavior set disablelastaccess 1
```
::: field النتيجة المتوقعة
يصبح disablelastaccess = 1، أي لا يُحدَّث وقت آخر وصول للملفات (تقدير)
::: field التراجع
الأمر يعكس نفسه: fsutil behavior set disablelastaccess 0 يعيد تفعيل التحديث ويحتاج إعادة تشغيل. سجّل القيمة السابقة أولاً لأن الافتراضي يختلف بين الأجهزة.
::: field المصدر
https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/fsutil
::: end

::: card
id: p16-2521
title: CHKDSK — فحص القرص أونلاين
origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2521–2542
::: field ببساطة
بيفحص القرص ويصلّح أخطاءه وهو شغال من غير إعادة تشغيل.
تحتاجه لما الملفات بتتلف أو الجهاز بيهنج فجأة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 8+ (NTFS)
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Disk & Storage Management

**البيئة:** CMD

**النوع:** تشخيص

يفحص نظام الملفات NTFS دون إيقاف القرص باستخدام /scan.

**طريقة الاستخدام:** /scan فحص مباشر، /spotfix يصلح أثناء إعادة التشغيل القصيرة.

**الفائدة:** فحص سريع بلا إعادة تشغيل طويلة.
::: field الأمر أو المسار
```bat
chkdsk C: /scan
```

- `chkdsk C: /scan /perf`
  - `chkdsk C: /spotfix`
::: field النتيجة المتوقعة
تقرير عن أخطاء نظام الملفات.
::: field التراجع
غير مطلوب (تجنّب /r على SSD دون حاجة)
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/chkdsk>

مدمج
::: end

::: card
id: p16-2544
title: fsutil volume diskfree
origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2544–2565
::: field ببساطة
بيقولك المساحة الفاضية والمستخدمة على قرص معين.
تحتاجه لما تحب تعرف المساحة من سطر الأوامر أو في سكربت.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows XP+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Disk & Storage Management

**البيئة:** CMD

**النوع:** معلومات

يعرض المساحة الحرة والكلية بدقة البايت، وإعدادات TRIM.

**طريقة الاستخدام:** فحص TRIM: fsutil behavior query DisableDeleteNotify.

**الفائدة:** تدقيق سعة القرص وTRIM.
::: field الأمر أو المسار
```bat
fsutil volume diskfree C:
```

- `fsutil behavior query DisableDeleteNotify`
  - `fsutil fsinfo ntfsinfo C:`
::: field النتيجة المتوقعة
قيم المساحة بالبايت.
::: field التراجع
غير مطلوب للاستعلام
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/fsutil-volume>

مدمج
::: end

::: card
id: p16-2589
title: vssadmin — نسخ Volume Shadow
origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2589–2610
::: field ببساطة
بيدير نسخ الظل: النقط اللي بتخلي الملفات القديمة ترجع.
تحتاجه لما تحب تشوف مساحة النسخ دي أو تقللها.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows Vista+
::: field مستوى الخطر
متوسطة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Disk & Storage Management

**البيئة:** CMD

**النوع:** معلومات

يعرض نقاط الاستعادة ومساحتها ويضبط حدّها.

**طريقة الاستخدام:** تقليص: vssadmin resize shadowstorage /for=C: /on=C: /maxsize=10GB

**الفائدة:** استرجاع مساحة تأخذها نقاط الاستعادة.
::: field الأمر أو المسار
```bat
vssadmin list shadowstorage
```

- `vssadmin list shadows`
  - `vssadmin resize shadowstorage /for=C: /on=C: /maxsize=10GB`
::: field النتيجة المتوقعة
المساحة المستخدمة للنسخ.
::: field التراجع
أعد maxsize السابق. delete shadows لا رجعة فيه
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/vssadmin>

مدمج
::: end

::: card
id: p16-2612
title: Win32_LogicalDisk — المساحة بالجيجابايت
origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2612–2632
::: field ببساطة
بيقرا مساحة كل قرص بالجيجابايت.
تحتاجه لما تعمل سكربت بيراقب المساحة الفاضية.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 3+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Disk & Storage Management

**البيئة:** PowerShell

**النوع:** معلومات

ملخص المساحة الحرة والكلية لكل قرص.

**طريقة الاستخدام:** بديل wmic logicaldisk.

**الفائدة:** مراقبة امتلاء الأقراص.
::: field الأمر أو المسار
```powershell
Get-CimInstance Win32_LogicalDisk -Filter "DriveType=3" | Select DeviceID,@{n='FreeGB';e={[math]::Round($_.FreeSpace/1GB,1)}},@{n='SizeGB';e={[math]::Round($_.Size/1GB,1)}}
```

- `Get-Volume`
::: field النتيجة المتوقعة
جدول بالمساحات.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/windows/win32/cimwin32prov/win32-logicaldisk>

مدمج
::: end

::: card
id: p16-2634
title: أكبر 20 ملفًا في مجلد
origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2634–2652
::: field ببساطة
بيدوّر على أكبر الملفات في مجلدك ويوريك أكبر عشرين ملف.
تحتاجه لما المساحة تقل ومش عارف مين بياكلها.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 3+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Disk & Storage Management

**البيئة:** PowerShell

**النوع:** تشخيص

يجد أكبر الملفات تحت مجلد لمعرفة ما يأكل المساحة.

**طريقة الاستخدام:** غيّر المسار لقرص أو مجلد آخر. قد يستغرق دقائق.

**الفائدة:** تحرير مساحة بدون برامج رسومية.
::: field الأمر أو المسار
```powershell
Get-ChildItem $env:USERPROFILE -Recurse -File -ErrorAction SilentlyContinue | Sort Length -Descending | Select -First 20 FullName,@{n='MB';e={[int]($_.Length/1MB)}}
```
::: field النتيجة المتوقعة
جدول بأكبر الملفات.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-childitem>

مدمج
::: end

::: card
id: p16-2654
title: diskpart /s — سكربت للقراءة فقط
origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2654–2672
::: field ببساطة
بيسجّل أوامر إدارة الأقراص في ملف ويشغّلها كلها مرة واحدة.
تحتاجه لما تحب تشوف تقسيم الأقراص من غير ما تكتب الأمر بإيدك.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows XP+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Disk & Storage Management

**البيئة:** CMD

**النوع:** تشخيص

يشغّل diskpart من ملف أوامر لعرض الأقراص والمقاطع بلا تعديل.

**طريقة الاستخدام:** احذر أمري clean وformat في diskpart: تمسحان القرص المحدد بلا رجعة. تأكد من رقم القرص قبل أي select.

**الفائدة:** تحديد رقم القرص بدقة قبل أي إجراء.
::: field الأمر أو المسار
```bat
(echo list disk& echo list volume) > %TEMP%\dp.txt & diskpart /s %TEMP%\dp.txt
```
::: field النتيجة المتوقعة
قائمة الأقراص والمقاطع.
::: field التراجع
غير مطلوب للقراءة
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/diskpart>

مدمج
::: end

::: card
id: p16-2674
title: Set-Disk — تشغيل قرص Offline
origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2674–2694
::: field ببساطة
بيشغّل قرص كان متوقف ويرجّعه يشتغل.
تحتاجه لما قرص يختفي من الجهاز وتلاقيه متوقف في أداة الأقراص.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 8+
::: field مستوى الخطر
متوسطة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Disk & Storage Management

**البيئة:** PowerShell

**النوع:** إصلاح

يكشف الأقراص التي تم إقفالها (Offline) ويعيدها للعمل.

**طريقة الاستخدام:** للتشغيل: Set-Disk -Number 1 -IsOffline $false. قد ينشأ تعارض توقيع مع قرص مستنسخ.

**الفائدة:** قرص يختفي من المستكشف بعد استنساخ.
::: field الأمر أو المسار
```powershell
Get-Disk | Where IsOffline | Select Number,FriendlyName,OfflineReason
```

- `Set-Disk -Number 1 -IsReadOnly $false`
::: field النتيجة المتوقعة
القرص Online.
::: field التراجع
Set-Disk -Number 1 -IsOffline $true
::: field المصدر
<https://learn.microsoft.com/powershell/module/storage/set-disk>

مدمج
::: end

::: card
id: p16-2696
title: Get-StoragePool — مساحات التخزين
origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2696–2716
::: field ببساطة
بيعرض مساحات التخزين المجمّعة وحالتها.
تحتاجه لو عندك أكتر من قرص متجمّعين وعايز تشوف صحتهم.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 8+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Disk & Storage Management

**البيئة:** PowerShell

**النوع:** تشخيص

يعرض مجمعات Storage Spaces والأقراص الافتراضية وصحتها.

**طريقة الاستخدام:** Get-VirtualDisk للقرص الافتراضي ونوع المراية.

**الفائدة:** مراقبة RAID برمجي منزلي.
::: field الأمر أو المسار
```powershell
Get-StoragePool | Select FriendlyName,HealthStatus,OperationalStatus,Size
```

- `Get-VirtualDisk | Select FriendlyName,ResiliencySettingName,HealthStatus`
::: field النتيجة المتوقعة
حالة المجمعات.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/storage/get-storagepool>

مدمج
::: end

::: card
id: p16-2718
title: fsutil dirty query — هل القرص متسخ؟
origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2718–2736
::: field ببساطة
بيسأل القرص إذا كان محتاج فحص بعد مشكلة.
تحتاجه لما الجهاز يقف فجأة وتشك إن القرص محتاج فحص.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows XP+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Disk & Storage Management

**البيئة:** CMD

**النوع:** تشخيص

يتحقق من علم «المتسخ» الذي يجبر Windows على فحص القرص عند الإقلاع.

**طريقة الاستخدام:** إن كان Dirty شغّل chkdsk /scan.

**الفائدة:** فهم سبب فحص القرص عند كل إقلاع.
::: field الأمر أو المسار
```bat
fsutil dirty query C:
```
::: field النتيجة المتوقعة
Volume is dirty / NOT Dirty.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/fsutil-dirty>

مدمج
::: end

::: card
id: p28-2816
title: 28.5. أوامر تشخيص الطاقة — قراءة أولاً
origin: الجزء الثامن والعشرون: إدارة الحرارة والطاقة (Thermal & Power Management) › 28.5. أوامر تشخيص الطاقة — قراءة أولاً › الأسطر 2816–2834
::: field ببساطة
أوامر بتقرا إيه اللي بيصحّي الجهاز من النوم.
تحتاجه لما الجهاز يصحى لوحده وانت مش عايزه.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
منخفض — قراءة فقط (تقدير)
::: field المتطلبات
CMD عادي؛ بعض أوامر powercfg تحتاج مسؤول (تقدير)
::: field الخطوات
الأوامر التالية تقرأ حالة الطاقة أو سجلات الاستيقاظ. لا تستخدم تعطيل جهاز إيقاظ إلا إذا حددت الجهاز المقصود وعرفت أثره؛ قد يمنع ذلك لوحة المفاتيح أو الشبكة من إيقاظ الجهاز.

للتقارير، احفظ المخرجات في مجلد خاص بك، ولا تشارك تقارير الطاقة/النظام علناً إذا تضمنت أسماء أجهزة أو مستخدمين.

قد تعرض بعض الأجهزة حساس ACPI حرارياً، لكن قراءة WMI قد تكون غير مدعومة أو لا تمثل حرارة CPU/GPU الفعلية:

إذا لم تظهر نتيجة أو خالفت أداة الشركة، فلا تستنتج عطلاً من ذلك؛ اعتمد حساساً موثقاً للطراز.
::: field الأمر أو المسار
```cmd
powercfg /devicequery wake_armed
powercfg /lastwake
```

```powershell
Get-CimInstance -Namespace root/wmi -ClassName MSAcpi_ThermalZoneTemperature -ErrorAction SilentlyContinue |
  Select-Object InstanceName,@{Name='Celsius';Expression={[math]::Round($_.CurrentTemperature / 10 - 273.15, 1)}}
```
::: field النتيجة المتوقعة
قائمة الأجهزة المسموح لها بالإيقاظ، وسبب آخر استيقاظ، وقراءة حرارية إن دعمها العتاد (تقدير)
::: field التراجع
لا ينطبق — قراءة فقط
::: field المصدر
https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options
::: end

::: card
id: p28-2838
title: powercfg /devicequery — أجهزة إيقاظ النظام
origin: الجزء الثامن والعشرون: إدارة الحرارة والطاقة (Thermal & Power Management) › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2838–2852
::: field ببساطة
بيعرض الأجهزة المسموح لها تصحّي الجهاز من النوم.
تحتاجه لما الجهاز يقوم من النوم من غير سبب واضح.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 7 و10 و11 (تقدير)
::: field مستوى الخطر
منخفضة
::: field المتطلبات
عادةً لا تحتاج Administrator
::: field الخطوات
**الفئة:** Windows Power Management

**البيئة:** CMD

**النوع:** تشخيص/قراءة فقط

يعرض الأجهزة المسموح لها بطلب إيقاظ الكمبيوتر. لا يثبت وحده أي جهاز أنه سبب الاستيقاظ.

**طريقة الاستخدام:** قارن وقت الاستيقاظ وسجل Windows مع الأجهزة الظاهرة. لا تعطل جهازاً قبل معرفة وظيفته.
::: field الأمر أو المسار
```cmd
powercfg /devicequery wake_armed
powercfg /lastwake
```
::: field النتيجة المتوقعة
قائمة بأسماء الأجهزة التي تستطيع إيقاظ الجهاز (wake_armed)، وتفاصيل آخر استيقاظ (lastwake) (تقدير)
::: field التراجع
إذا غيّرت إذن جهاز بعينه، أعد الإذن من Device Manager/Power Management أو استخدم `powercfg /deviceenablewake "اسم الجهاز"` بعد التحقق من الاسم.
::: field المصدر
[Microsoft — Powercfg command-line options](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options)
::: end

::: card
id: p28-2854
title: MSAcpi_ThermalZoneTemperature — حساس ACPI اختياري
origin: الجزء الثامن والعشرون: إدارة الحرارة والطاقة (Thermal & Power Management) › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2854–2871
::: field ببساطة
بيقرا حساس الحرارة من النظام لو الجهاز بيدعمه.
تحتاجه لما تحب تعرف حرارة الجهاز من غير برنامج خارجي.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
منخفضة
::: field المتطلبات
قد تختلف حسب العتاد
::: field الخطوات
**الفئة:** System Diagnostics

**البيئة:** PowerShell

**النوع:** قراءة فقط

بعض الأجهزة تعرض منطقة حرارية ACPI عبر WMI؛ قد لا تمثل قراءة CPU/GPU أو لا تكون مدعومة.

**طريقة الاستخدام:** تحقق من القراءة بأداة الشركة المصنّعة؛ لا تتخذ قرار صيانة استناداً إلى هذا الحساس وحده.

📚 **مراجع:** دليل الصيانة وحدود الحرارة المنشورة من مُصنّع جهازك/معالجك/بطاقتك؛ [Microsoft — Powercfg command-line options](https://learn.microsoft.com/windows-hardware/design/device-experiences/powercfg-command-line-options).
::: field الأمر أو المسار
```powershell
Get-CimInstance -Namespace root/wmi -ClassName MSAcpi_ThermalZoneTemperature -ErrorAction SilentlyContinue |
  Select-Object InstanceName,@{Name='Celsius';Expression={[math]::Round($_.CurrentTemperature / 10 - 273.15, 1)}}
```
::: field النتيجة المتوقعة
اسم كل منطقة ACPI حرارية ودرجة حرارتها بالسيلسيوس؛ أو نتيجة فارغة إذا لم يعرّضها العتاد (تقدير)
::: field التراجع
لا ينطبق؛ الأمر للقراءة فقط.
::: field المصدر
[Microsoft — Get-CimInstance](https://learn.microsoft.com/en-us/powershell/module/cimcmdlets/get-ciminstance)
::: end

::: card
id: p9-2936
title: 9.1. إعدادات TCP/IP — ابدأ بالقيم الافتراضية
origin: الجزء التاسع: تحسين الشبكات › 9.1. إعدادات TCP/IP — ابدأ بالقيم الافتراضية › الأسطر 2936–2971
::: field ببساطة
بيرجّع إعدادات الشبكة الأساسية لقيمها الطبيعية.
تحتاجه لما النت يبقى بطيء أو مش مستقر وانت مش فاكر إيه اللي غيّرته.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
متوسط — يغيّر إعدادات TCP على مستوى النظام (تقدير)
::: field المتطلبات
صلاحيات المسؤول (Administrator)
::: field الخطوات
⚠️ تغيّر أوامر `netsh` إعدادات الشبكة على مستوى النظام وقد تؤثر في كل الاتصالات. احتفظ بمخرجات `netsh int tcp show global` قبل التعديل، وغيّر خياراً واحداً في كل مرة. القيم الافتراضية ليست بطيئة تلقائياً، ولا تضمن هذه التغييرات خفض Ping الألعاب.

🟡 **شغّل CMD كمسؤول عند الحاجة فقط**

**ضبط Window Auto-Tuning:**

💡 اترك `normal` عادةً؛ لا تستخدم `experimental` لمجرد سرعة الاشتراك. اختبره فقط إذا كانت هناك مشكلة موثقة في نافذة TCP، ثم أعد القيمة الأصلية إذا لم يتحسن الأداء أو ظهر خلل.

**تفعيل RSS (Receive Side Scaling):**

📌 RSS/RSC ميزتان يعتمدان على دعم بطاقة الشبكة والتعريف؛ تحقق من الحالة الحالية ولا تغيّرهما لمجرد أن الاستخدام ألعاب.

**تعطيل RSC (اختبار تشخيصي فقط عند مشكلة قابلة للتكرار):**

لا توجد خوارزمية تضمن خفض Ping لكل الألعاب؛ قارن الإعداد الحالي بالبديل على الخادم والمسار نفسيهما.

📚 **مرجع:** [Microsoft - Netsh TCP](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netsh-interface)
::: field الأمر أو المسار
```cmd
netsh int tcp set global autotuninglevel=normal
```

```cmd
netsh int tcp set global rss=enabled
```

```cmd
netsh int tcp set global rsc=disabled
```

**تغيير خوارزمية الازدحام (أمثلة بديلة؛ لا تشغّل الخيارين بالتتابع):**

```cmd
# اختر CTCP فقط للاختبار إذا كان متاحاً
netsh int tcp set supplemental template=internet congestionprovider=ctcp

# أو اختر CUBIC كبديل للاختبار، وليس بعد الأمر السابق مباشرةً
netsh int tcp set supplemental template=internet congestionprovider=cubic
```
::: field النتيجة المتوقعة
رسالة Ok. بعد كل أمر، ويعرض netsh int tcp show global القيم الجديدة (تقدير)
::: field التراجع
أعد كل خيار إلى قيمته المسجلة من show global، أو netsh int tcp reset لإعادة الافتراضيات العامة (وليس تراجعاً دقيقاً) (تقدير)
::: field المصدر
https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netsh-interface
::: end

::: card
id: p9-3064
title: 9.7. فحص إعدادات TCP — تجنّب وصفات Registry القديمة
origin: الجزء التاسع: تحسين الشبكات › 9.7. فحص إعدادات TCP — تجنّب وصفات Registry القديمة › الأسطر 3064–3077
::: field ببساطة
بيعرض إعدادات الشبكة الحالية من غير ما يغيّرها.
تحتاجه قبل أي تعديل، تعرف القيمة الأصلية اللي ترجع لها.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
منخفض — قراءة فقط (تقدير)
::: field المتطلبات
CMD عادي؛ أوامر show لا تحتاج مسؤول (تقدير)
::: field الخطوات
لا توجد حزمة `netsh` واحدة ترفع أداء كل الشبكات. ابدأ بفحص القيم الحالية فقط:

اترك الإعدادات الافتراضية غالباً، ولا تغيّر RSS أو Auto-Tuning أو RSC إلا عند تشخيص مشكلة محددة وبعد الرجوع إلى توثيق تعريف بطاقة الشبكة. أوامر TCP Chimney القديمة مهجورة وقد تضر الأداء؛ وDCA/NetDMA غير مدعومة في إصدارات Windows الحديثة. لا تنفذ وصفات قديمة تجمع هذه الخيارات.

📚 **مراجع:** [Microsoft — Network Adapter Performance Tuning](https://learn.microsoft.com/en-us/windows-server/networking/technologies/network-subsystem/net-sub-performance-tuning-nics)؛ [Microsoft — Netsh Interface TCP](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netsh-interface).
::: field الأمر أو المسار
```cmd
netsh interface tcp show global
netsh interface tcp show heuristics
```
::: field النتيجة المتوقعة
قائمة بقيم TCP العامة (Auto-Tuning، RSS، RSC، ECN) وحالة heuristics (تقدير)
::: field التراجع
⚠️ `netsh int tcp reset` يعيد إعدادات TCP الواسعة إلى قيم افتراضية، وليس تراجعاً دقيقاً عن تغيير واحد. سجّل الحالة السابقة، ثم أعد كل خيار غيّرته إلى قيمته الأصلية.
::: field المصدر
https://learn.microsoft.com/en-us/windows-server/networking/technologies/network-subsystem/net-sub-performance-tuning-nics
::: end

::: card
id: p9-3114
title: Get-NetTCPConnection مع العملية المالكة
origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3114–3134
::: field ببساطة
بيوريك الاتصالات المفتوحة والبرنامج اللي فاتح كل واحد.
تحتاجه لما تشك إن برنامج بيبعت بيانات أو منفذ غريب مفتوح.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 8 / Server 2012+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Network & Internet Tools

**البيئة:** PowerShell

**النوع:** تشخيص

يربط اتصالات TCP النشطة باسم العملية صاحبتها.

**طريقة الاستخدام:** أضف -State Listen لرؤية المنافذ المفتوحة.

**الفائدة:** كشف اتصالات مريبة أو منافذ غير متوقعة.
::: field الأمر أو المسار
```powershell
Get-NetTCPConnection -State Established | Select LocalPort,RemoteAddress,RemotePort,@{n='Proc';e={(Get-Process -Id $_.OwningProcess).Name}}
```

- `Get-NetTCPConnection -State Listen | Sort LocalPort`
::: field النتيجة المتوقعة
جدول اتصالات مع أسماء العمليات.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/nettcpip/get-nettcpconnection>

مدمج
::: end

::: card
id: p9-3136
title: Test-NetConnection — اختبار منفذ
origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3136–3157
::: field ببساطة
بيختبر إذا كان منفذ معين مفتوح على جهاز أو موقع.
تحتاجه لما خدمة مش بتوصل وانت عايز تعرف المشكلة في الشبكة ولا في الخدمة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 8.1+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Network & Internet Tools

**البيئة:** PowerShell

**النوع:** تشخيص

يختبر الوصول إلى مضيف ومنفذ ويعرض المسار.

**طريقة الاستخدام:** -TraceRoute لتتبّع المسار.

**الفائدة:** بديل telnet لفحص المنافذ.
::: field الأمر أو المسار
```powershell
Test-NetConnection -ComputerName example.com -Port 443
```

- `Test-NetConnection 8.8.8.8 -TraceRoute`
  - `Test-NetConnection -ComputerName example.com -CommonTCPPort HTTP`
::: field النتيجة المتوقعة
TcpTestSucceeded: True/False.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/nettcpip/test-netconnection>

مدمج
::: end

::: card
id: p9-3159
title: pathping — تتبّع مع إحصاء الفقد
origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3159–3179
::: field ببساطة
بيتتبع طريق الاتصال ويحسب نسبة الفقد في كل خطوة.
تحتاجه لما النت بيقطع أو البنق عالي وعايز تعرف المشكلة فين.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows NT+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Network & Internet Tools

**البيئة:** CMD

**النوع:** تشخيص

يجمع بين ping وtracert ويحسب نسبة فقد الحزم في كل قفزة.

**طريقة الاستخدام:** يستغرق دقائق؛ -q عدد الاستعلامات لكل قفزة.

**الفائدة:** تحديد القفزة المسببة لتقطّع الإنترنت.
::: field الأمر أو المسار
```bat
pathping -q 50 -p 200 8.8.8.8
```

- `pathping -n example.com`
::: field النتيجة المتوقعة
جدول فقد الحزم لكل راوتر في المسار.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/pathping>

مدمج
::: end

::: card
id: p9-3181
title: netsh wlan show wlanreport
origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3181–3202
::: field ببساطة
بيعمل تقرير مفصّل عن مشاكل الواي فاي.
تحتاجه لما الواي فاي بيفصل كتير ومحتاج دليل تشوفه أو تبعته.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 8+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
بطاقة Wi-Fi

Administrator
::: field الخطوات
**الفئة:** Network & Internet Tools

**البيئة:** CMD

**النوع:** تشخيص

يولّد تقرير HTML بجلسات الواي فاي والأخطاء آخر 3 أيام.

**طريقة الاستخدام:** يُحفظ التقرير في C:\ProgramData\Microsoft\Windows\WlanReport\.

**الفائدة:** تشخيص انقطاع الواي فاي المتكرر.
::: field الأمر أو المسار
```bat
netsh wlan show wlanreport
```

- `netsh wlan show interfaces`
  - `netsh wlan show drivers`
::: field النتيجة المتوقعة
ملف wlan-report-latest.html.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/netsh-wlan>

مدمج
::: end

::: card
id: p9-3204
title: netsh wlan show profile — كلمة سر الواي فاي
origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3204–3224
::: field ببساطة
بيوريك كلمة سر شبكة الواي فاي المحفوظة على الجهاز.
تحتاجه لما تنسى باسورد الشبكة وعايز توصل جهاز جديد بيها.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 7+
::: field مستوى الخطر
متوسطة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Security & Privacy

**البيئة:** CMD

**النوع:** معلومات

يعرض كلمة سر شبكة Wi-Fi محفوظة بنص واضح.

**طريقة الاستخدام:** ابحث عن Key Content. لا تشاركها ولا تحفظ المخرجات.

**الفائدة:** استرجاع كلمة سر شبكتك أنت.
::: field الأمر أو المسار
```bat
netsh wlan show profile name="SSID" key=clear
```

- `netsh wlan show profiles`
::: field النتيجة المتوقعة
تفاصيل الملف الشخصي مع المفتاح.
::: field التراجع
netsh wlan delete profile name="SSID" لحذف الشبكة
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/netsh-wlan>

مدمج
::: end

::: card
id: p9-3226
title: pktmon — التقاط حزم مدمج
origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3226–3248
::: field ببساطة
بيسجّل كل حزم الشبكة اللي بتعدي على الجهاز.
تحتاجه لما تحب تحلل مشكلة شبكة بدقة شديدة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 1809+
::: field مستوى الخطر
متوسطة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Network & Internet Tools

**البيئة:** CMD

**النوع:** تشخيص

التقاط وتحليل حزم الشبكة بأداة مدمجة دون Wireshark.

**طريقة الاستخدام:** أوقفه بـ pktmon stop ثم حوّل: pktmon etl2txt.

**الفائدة:** تحليل مشاكل الشبكة بدون تثبيت أدوات.
::: field الأمر أو المسار
```bat
pktmon start --capture --comp nics -f %TEMP%\cap.etl
```

- `pktmon stop`
  - `pktmon etl2txt %TEMP%\cap.etl -o %TEMP%\cap.txt`
  - `pktmon filter add -p 443`
::: field النتيجة المتوقعة
ملف ETL بالحزم الملتقطة.
::: field التراجع
pktmon filter remove
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/pktmon>

مدمج
::: end

::: card
id: p9-3250
title: Resolve-DnsName — استعلام DNS
origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3250–3271
::: field ببساطة
بيسأل سيرفر الأسماء عن عنوان موقع أو بياناته.
تحتاجه لما موقع مش بيفتح وعايز تعرف المشكلة في الأسماء ولا في الاتصال.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 8+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Network & Internet Tools

**البيئة:** PowerShell

**النوع:** تشخيص

استعلام DNS متقدّم بأنواع سجلات وخادم محدد.

**طريقة الاستخدام:** -DnsOnly لتجاهل hosts وLLMNR.

**الفائدة:** بديل nslookup بمخرجات كائنية.
::: field الأمر أو المسار
```powershell
Resolve-DnsName example.com -Type MX -Server 1.1.1.1
```

- `Resolve-DnsName example.com -Type TXT`
  - `Clear-DnsClientCache`
::: field النتيجة المتوقعة
سجلات DNS المطلوبة.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/dnsclient/resolve-dnsname>

مدمج
::: end

::: card
id: p9-3295
title: Get-SmbShare — المشاركات المفتوحة
origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3295–3315
::: field ببساطة
بيعرض المجلدات المشتركة على الشبكة ومين واصل لها.
تحتاجه لما تحب تعرف إيه اللي مفتوح للمشاركة على جهازك.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 8+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Network & Internet Tools

**البيئة:** PowerShell

**النوع:** تشخيص

يعرض مجلدات مشاركة الشبكة والجلسات المتصلة.

**طريقة الاستخدام:** مشاركات تنتهي بـ $ إدارية افتراضية.

**الفائدة:** إغلاق مشاركات منسية.
::: field الأمر أو المسار
```powershell
Get-SmbShare; Get-SmbSession
```

- `net share`
::: field النتيجة المتوقعة
قائمة المشاركات.
::: field التراجع
Remove-SmbShare -Name X
::: field المصدر
<https://learn.microsoft.com/powershell/module/smbshare/get-smbshare>

مدمج
::: end

::: card
id: p9-3339
title: curl.exe -w — توقيت اتصال HTTP
origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3339–3359
::: field ببساطة
بيقيس كل مرحلة من مراحل الاتصال بموقع.
تحتاجه لما موقع بيفتح ببطء وعايز تعرف البطء فين بالظبط.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 1803+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
curl مدمج بـ Windows 10 1803+

عادي
::: field الخطوات
**الفئة:** Network & Internet Tools

**البيئة:** CMD

**النوع:** تشخيص

يقيس زمن DNS والاتصال والاستجابة لطلب HTTP.

**طريقة الاستخدام:** في PowerShell اكتب curl.exe لتفادي الاسم المستعار.

**الفائدة:** تحديد أين يتأخر الموقع.
::: field الأمر أو المسار
```bat
curl.exe -s -o NUL -w "dns:%{time_namelookup} connect:%{time_connect} total:%{time_total}" https://example.com
```

- `curl.exe -I https://example.com`
::: field النتيجة المتوقعة
أزمنة بالثواني.
::: field التراجع
غير مطلوب
::: field المصدر
<https://curl.se/docs/manpage.html>

مدمج
::: end

::: card
id: p9-3361
title: arp -a — أجهزة الشبكة المحلية
origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3361–3384
::: field ببساطة
بيعرض أجهزة الشبكة المحلية اللي اتكلمت معاها.
تحتاجه لما تحب تعرف الأجهزة اللي على نفس الشبكة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows XP+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Network & Internet Tools

**البيئة:** CMD

**النوع:** معلومات

يعرض عناوين IP وMAC للأجهزة التي تواصل معها جهازك مؤخرًا.

**طريقة الاستخدام:** اعمل ping للشبكة أولًا لتظهر أجهزة أكثر.

**الفائدة:** كشف جهاز غريب على الشبكة المنزلية.

---
::: field الأمر أو المسار
```bat
arp -a
```

- `getmac /v /fo list`
::: field النتيجة المتوقعة
جدول IP ↔ MAC.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/arp>

مدمج
::: end

::: card
id: p27-3404
title: 27.2. فحص إعدادات TCP دون وصفات Buffer ثابتة
origin: الجزء السابع والعشرون: تحسين الشبكة للألعاب (Gaming Network Optimization) › 27.2. فحص إعدادات TCP دون وصفات Buffer ثابتة › الأسطر 3404–3414
::: field ببساطة
بيعرض إعدادات الشبكة المتقدمة الحالية للمقارنة.
تحتاجه قبل ما تجرب أي وصفة تحسين شبكة، تعرف انت واقف فين.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
🟡 تشخيص قراءة فقط.
::: field المتطلبات
PowerShell لأمر Get-NetTCPSetting؛ قراءة فقط (تقدير)
::: field الخطوات
أحجام AFD وTCP لا تُحسّن الكمون تلقائياً بمجرد رفعها؛ يضبط Windows النوافذ والميزات بحسب التعريف والاتصال. قيم Registry الثابتة وخوارزميات الازدحام قد تكون غير مدعومة أو غير مناسبة لخطتك.

اترك القيم المعتادة ما لم يحدد قياس أو توثيق مورد الشبكة سبباً لتغيير محدد. تجنب `Set-ItemProperty` على مفاتيح AFD العامة، ولا تطبق إعدادات ECN/RSS/CTCP/Timestamps كحزمة للألعاب. انظر [الفصل 9.1](#/c/p9) لفحص TCP، وسجل الحالة السابقة قبل أي تغيير.
::: field الأمر أو المسار
```powershell
netsh interface tcp show global
Get-NetTCPSetting | Format-List *
```
::: field النتيجة المتوقعة
جدول بإعدادات TCP لكل قالب (Internet، Datacenter) وخصائص الإعدادات الحالية (تقدير)
::: field التراجع
لا ينطبق — قراءة فقط
::: field المصدر
https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netsh
::: end

::: card
id: p10-3505
title: 10.5. تدقيق SMBv1 وNetBIOS
origin: الجزء العاشر: الأمن المتقدم › 10.5. تدقيق SMBv1 وNetBIOS › الأسطر 3505–3511
::: field ببساطة
بروتوكول مشاركة ملفات قديم فيه ثغرات، والمطلوب تتأكد إنه مقفول.
تحتاجه في تدقيق أمني لجهازك أو شبكتك.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (وخادم Windows Server 2012 وأحدث) (تقدير)
::: field مستوى الخطر
متوسط إلى عالٍ — إزالة SMBv1 قد تمنع أجهزة أو تطبيقات قديمة من الاتصال (تقدير)
::: field المتطلبات
PowerShell كمسؤول، والتحقق أولاً من الأجهزة والتطبيقات القديمة التي تعتمد على SMBv1
::: field الخطوات
SMBv1 بروتوكول قديم عالي المخاطر؛ تحقق أولاً مما إذا كان مفعلاً أو مطلوباً لجهاز/تطبيق قديم، ثم أزله ضمن تغيير مخطط وبعد التأكد من توافق العملاء والخوادم. لا تشغّل أمر إزالة لمجرد وجوده في دليل عام؛ الخيارات تختلف حسب إصدار Windows.

بالنسبة إلى NetBIOS over TCP/IP، لا تعطلها عموماً على كل محولات الشبكة. افحص الاعتماد على اكتشاف/تسمية الأجهزة القديمة وسياسة الشبكة أولاً، وغيّر إعداد المحول المتأثر فقط بتوجيه مسؤول الشبكة.

📚 **مرجع:** [Microsoft — Detect, enable, and disable SMBv1, SMBv2, and SMBv3](https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3)
::: field الأمر أو المسار
```powershell
Get-SmbServerConfiguration | Select EnableSMB1Protocol
Disable-WindowsOptionalFeature -Online -FeatureName SMB1Protocol
Set-SmbServerConfiguration -EnableSMB1Protocol $false
```
::: field النتيجة المتوقعة
يظهر EnableSMB1Protocol = False بعد التعطيل، ولا يعود الخادم يقبل اتصالات SMBv1 (تقدير)
::: field التراجع
Enable-WindowsOptionalFeature -Online -FeatureName SMB1Protocol (مع إعادة تشغيل) أو Set-SmbServerConfiguration -EnableSMB1Protocol $true
::: field المصدر
https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3
::: end

::: card
id: p10-3527
title: whoami /priv — صلاحيات الحساب
origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3527–3548
::: field ببساطة
بيوريك صلاحيات حسابك بالتفصيل.
تحتاجه لما أمر يرفض يشتغل وتشك إن الصلاحيات ناقصة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows Vista+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** User & Permission Management

**البيئة:** CMD

**النوع:** معلومات

يعرض الصلاحيات والمجموعات ومستوى النزاهة للحساب الحالي.

**طريقة الاستخدام:** /groups أو /priv لجزء محدد.

**الفائدة:** معرفة سبب فشل أمر يحتاج صلاحية.
::: field الأمر أو المسار
```bat
whoami /all
```

- `whoami /groups`
  - `whoami /priv`
::: field النتيجة المتوقعة
SID والمجموعات والصلاحيات.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/whoami>

مدمج
::: end

::: card
id: p10-3550
title: Get-LocalUser — تدقيق الحسابات
origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3550–3571
::: field ببساطة
بيعرض حسابات المستخدمين على الجهاز وحالتها.
تحتاجه لما تحب تعرف مين عنده حساب ومين حسابه مفتوح.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10+ / PowerShell 5.1
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** User & Permission Management

**البيئة:** PowerShell

**النوع:** تشخيص

يعرض الحسابات المحلية وحالتها وآخر دخول وتاريخ كلمة السر.

**طريقة الاستخدام:** ابحث عن حسابات مفعّلة دون كلمة سر أو غير معروفة.

**الفائدة:** اكتشاف حسابات زائدة أو ضعيفة.
::: field الأمر أو المسار
```powershell
Get-LocalUser | Select Name,Enabled,LastLogon,PasswordLastSet,PasswordRequired
```

- `Get-LocalUser Guest`
  - `net user`
::: field النتيجة المتوقعة
جدول بالحسابات.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.localaccounts/get-localuser>

مدمج
::: end

::: card
id: p10-3573
title: Get-LocalGroupMember — أعضاء Administrators
origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3573–3593
::: field ببساطة
بيوريك مين جوه مجموعة المسؤولين.
تحتاجه في مراجعة أمنية، عشان تعرف مين يقدر يعمل أي حاجة على الجهاز.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** User & Permission Management

**البيئة:** PowerShell

**النوع:** تشخيص

يسرد من يملك صلاحيات المدير على الجهاز.

**طريقة الاستخدام:** أي اسم لا تعرفه يستحق التحقيق.

**الفائدة:** مراجعة الصلاحيات العالية.
::: field الأمر أو المسار
```powershell
Get-LocalGroupMember -Group Administrators
```

- `net localgroup Administrators`
::: field النتيجة المتوقعة
قائمة الأعضاء ونوع المصدر.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.localaccounts/get-localgroupmember>

مدمج
::: end

::: card
id: p10-3595
title: Disable-LocalUser — تعطيل حساب
origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3595–3615
::: field ببساطة
بيوقف حساب مستخدم من غير ما تحذفه.
تحتاجه لما تحب تقفل حساب مش مستخدم وتقدر ترجّعه بعدين.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10+
::: field مستوى الخطر
متوسطة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** User & Permission Management

**البيئة:** PowerShell

**النوع:** تعديل

يعطّل حسابًا محليًا دون حذفه.

**طريقة الاستخدام:** التعطيل أأمن من الحذف لأنه قابل للعكس.

**الفائدة:** إغلاق حسابات غير مستخدمة.
::: field الأمر أو المسار
```powershell
Disable-LocalUser -Name "Guest"
```

- `Enable-LocalUser -Name Guest`
::: field النتيجة المتوقعة
لا يمكن الدخول بالحساب.
::: field التراجع
Enable-LocalUser -Name Guest
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.localaccounts/disable-localuser>

مدمج
::: end

::: card
id: p10-3617
title: net accounts — سياسة كلمات السر
origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3617–3638
::: field ببساطة
بيتحكم في سياسة كلمات السر: الطول وعدد المحاولات.
تحتاجه في جهاز شغل أو جهاز فيه بيانات مهمة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows XP+
::: field مستوى الخطر
متوسطة
::: field المتطلبات
لا شيء

Administrator (للتعديل)
::: field الخطوات
**الفئة:** User & Permission Management

**البيئة:** CMD

**النوع:** معلومات

يعرض سياسة كلمات السر والقفل ويعدّلها محليًا.

**طريقة الاستخدام:** مثال تعديل: net accounts /lockoutthreshold:5

**الفائدة:** تقوية الدخول ضد التخمين.
::: field الأمر أو المسار
```bat
net accounts
```

- `net accounts /lockoutthreshold:5`
  - `net accounts /minpwlen:12`
::: field النتيجة المتوقعة
السياسة الحالية.
::: field التراجع
أعد القيم السابقة (سجّلها أولًا)
::: field المصدر
<https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands>

مدمج
::: end

::: card
id: p10-3640
title: auditpol — سياسة التدقيق
origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3640–3661
::: field ببساطة
بيتحكم في إيه اللي بيتسجّل في سجلات الأمان.
تحتاجه لما تحب تعرف مين دخل الجهاز وإمتى.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows Vista+
::: field مستوى الخطر
متوسطة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Security & Privacy

**البيئة:** CMD

**النوع:** معلومات

يعرض ويضبط ما يسجّله Windows في سجل Security.

**طريقة الاستخدام:** فعّل تدقيق تسجيل الدخول: auditpol /set /subcategory:"Logon" /success:enable /failure:enable

**الفائدة:** ضمان تسجيل محاولات الدخول الفاشلة.
::: field الأمر أو المسار
```bat
auditpol /get /category:*
```

- `auditpol /backup /file:D:\audit.csv`
  - `auditpol /restore /file:D:\audit.csv`
::: field النتيجة المتوقعة
جدول فئات التدقيق وحالتها.
::: field التراجع
auditpol /restore
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/auditpol>

مدمج
::: end

::: card
id: p10-3663
title: secedit /export — تصدير السياسة الأمنية
origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3663–3683
::: field ببساطة
بيصدّر إعدادات الأمان في ملف عشان تحفظها أو ترجعها.
تحتاجه قبل تغيير سياسات أمان، عشان يكون عندك نسخة ترجع لها.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows XP+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Security & Privacy

**البيئة:** CMD

**النوع:** معلومات

يصدّر إعدادات السياسة الأمنية المحلية لملف للمراجعة.

**طريقة الاستخدام:** اقرأ الملف نصيًا. لا تستورد دون فهم.

**الفائدة:** تدقيق وتوثيق خط الأساس الأمني.
::: field الأمر أو المسار
```bat
secedit /export /cfg %TEMP%\sec.cfg /areas SECURITYPOLICY
```

- `secedit /analyze /db %TEMP%\s.sdb /cfg %TEMP%\sec.cfg`
::: field النتيجة المتوقعة
ملف cfg بالإعدادات.
::: field التراجع
غير مطلوب للتصدير
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/secedit>

مدمج
::: end

::: card
id: p10-3685
title: Get-AuthenticodeSignature — توقيع الملفات
origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3685–3705
::: field ببساطة
بيتحقق من توقيع الملف: هل جاي من شركة معروفة ولا لأ.
تحتاجه قبل ما تشغّل ملف نزّلته من النت.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 3+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Security & Privacy

**البيئة:** PowerShell

**النوع:** تشخيص

يتحقق من التوقيع الرقمي لملف تنفيذي.

**طريقة الاستخدام:** Valid تعني توقيعًا صالحًا، لا ضمان أمان.

**الفائدة:** فحص ملفات مشبوهة.
::: field الأمر أو المسار
```powershell
Get-AuthenticodeSignature "C:\Path\app.exe" | Select Status,SignerCertificate
```

- `Get-ChildItem C:\Tools -Filter *.exe | Get-AuthenticodeSignature | Where Status -ne Valid`
::: field النتيجة المتوقعة
حالة التوقيع.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.security/get-authenticodesignature>

مدمج
::: end

::: card
id: p10-3707
title: cmdkey /list — الاعتمادات المخزّنة
origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3707–3727
::: field ببساطة
بيعرض كلمات السر المحفوظة للاتصالات والشبكات.
تحتاجه لما تشك إن فيه بيانات دخول قديمة متخزنة على الجهاز.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows XP+
::: field مستوى الخطر
متوسطة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Security & Privacy

**البيئة:** CMD

**النوع:** معلومات

يعرض الاعتمادات المحفوظة في Credential Manager.

**طريقة الاستخدام:** حذف: cmdkey /delete:Target

**الفائدة:** مراجعة كلمات سر محفوظة.
::: field الأمر أو المسار
```bat
cmdkey /list
```

- `cmdkey /delete:TERMSRV/server`
::: field النتيجة المتوقعة
قائمة الأهداف المحفوظة.
::: field التراجع
أعد الإدخال يدويًا
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/cmdkey>

مدمج
::: end

::: card
id: p10-3751
title: fltmc filters — مرشّحات نظام الملفات
origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3751–3771
::: field ببساطة
بيعرض البرامج اللي بتتدخل في قراءة وكتابة الملفات.
تحتاجه لما تحب تعرف مين بيتحكم في الملفات جوه النظام.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows Vista+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Windows Hidden Commands & Features

**البيئة:** CMD

**النوع:** تشخيص

يعرض تعريفات مرشّحات نظام الملفات (مضاد فيروسات، نسخ احتياطي، تشفير) المرتبطة بالأقراص.

**طريقة الاستخدام:** fltmc volumes لربطها بالأقراص.

**الفائدة:** تشخيص بطء قرص سببه برنامج حماية أو نسخ احتياطي.
::: field الأمر أو المسار
```bat
fltmc filters
```

- `fltmc volumes`
::: field النتيجة المتوقعة
قائمة مع Altitude لكل مرشّح.
::: field التراجع
غير مطلوب (fltmc unload قد يعطّل الحماية)
::: field المصدر
<https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands>

مدمج
::: end

::: card
id: p10-3773
title: محاولات تسجيل الدخول الفاشلة (4625)
origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3773–3791
::: field ببساطة
بيجيب محاولات الدخول الفاشلة من سجل الأمان.
تحتاجه لما تشك إن حد بيحاول يخمّن كلمة سر جهازك.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows Vista+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
تفعيل تدقيق الدخول (auditpol)

Administrator
::: field الخطوات
**الفئة:** Security & Privacy

**البيئة:** PowerShell

**النوع:** تشخيص

يعرض محاولات الدخول الفاشلة من سجل Security لكشف تخمين كلمات السر.

**طريقة الاستخدام:** كثرة المحاولات من عنوان واحد علامة هجوم.

**الفائدة:** كشف هجمات RDP وتخمين الحسابات.
::: field الأمر أو المسار
```powershell
Get-WinEvent -FilterHashtable @{LogName='Security';Id=4625} -MaxEvents 20 | Select TimeCreated,Message
```
::: field النتيجة المتوقعة
أحداث الدخول الفاشل.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.diagnostics/get-winevent>

مدمج
::: end

::: card
id: p10-3815
title: Alternate Data Streams — بيانات مخفية داخل الملفات
origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3815–3836
::: field ببساطة
بيانات مخفية بتتخزن جوه ملف عادي ومش بتظهر في العرض العادي.
تحتاجه لما تفتش جهاز وتشك إن فيه ملفات مخفية بطريقة غير معتادة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 3+ / NTFS
::: field مستوى الخطر
منخفضة
::: field المتطلبات
NTFS

عادي
::: field الخطوات
**الفئة:** Security & Privacy

**البيئة:** PowerShell

**النوع:** تشخيص

يكشف المجاري المخفية للملفات في NTFS مثل Zone.Identifier (علامة التنزيل من الإنترنت).

**طريقة الاستخدام:** في CMD: dir /r. المجاري الغريبة الكبيرة تستحق الفحص. Unblock-File يزيل علامة التنزيل فقط لملف تثق به.

**الفائدة:** كشف خدعة تخفي بيانات في ملف عادي.
::: field الأمر أو المسار
```powershell
Get-Item .\file.exe -Stream *
```

- `dir /r`
  - `Get-Content .\file.exe -Stream Zone.Identifier`
::: field النتيجة المتوقعة
قائمة المجاري وأحجامها.
::: field التراجع
غير مطلوب للقراءة
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.management/get-item>

مدمج
::: end

::: card
id: p10-3838
title: WMI Event Subscriptions — البقاء الخفي بـ WMI
origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3838–3858
::: field ببساطة
بيوريك أدوات خفية اتسجلت في النظام عشان تشتغل لوحدها.
تحتاجه في فحص جهاز مش واثق فيه.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 3+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Security & Privacy

**البيئة:** PowerShell

**النوع:** تشخيص

يسرد اشتراكات WMI الدائمة؛ أسلوب معروف للبرمجيات الخبيثة للبقاء بعيدًا عن Run والمهام.

**طريقة الاستخدام:** أضف -ClassName __EventFilter و__FilterToConsumerBinding للصورة الكاملة. قائمة فارغة طبيعية على أغلب الأجهزة.

**الفائدة:** فحص بقاء خفي بعد شكّ باختراق.
::: field الأمر أو المسار
```powershell
Get-CimInstance -Namespace root/subscription -ClassName __EventConsumer | Select Name,@{n='Type';e={$_.CimClass.CimClassName}}
```

- `Get-CimInstance -Namespace root/subscription -ClassName __EventFilter`
::: field النتيجة المتوقعة
قائمة المستهلكين.
::: field التراجع
غير مطلوب للقراءة (لا تحذف شيئًا دون فهمه)
::: field المصدر
<https://learn.microsoft.com/windows/win32/wmisdk/receiving-a-wmi-event>

مدمج
::: end

::: card
id: p10-3860
title: Get-BitsTransfer -AllUsers — مهام BITS
origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3860–3878
::: field ببساطة
بيعرض مهام التنزيل اللي شغالة في الخلفية لكل المستخدمين.
تحتاجه لما تحب تعرف فيه تنزيل شغال ولا لأ.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 7+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Security & Privacy

**البيئة:** PowerShell

**النوع:** تشخيص

يسرد مهام النقل في الخلفية؛ يستعملها Windows وتسيء استخدامها برمجيات خبيثة.

**طريقة الاستخدام:** مهام Windows Update طبيعية وتظهر أحيانًا.

**الفائدة:** مراجعة تنزيلات غير معروفة.
::: field الأمر أو المسار
```powershell
Get-BitsTransfer -AllUsers | Select DisplayName,JobState,OwnerAccount
```
::: field النتيجة المتوقعة
قائمة المهام.
::: field التراجع
Remove-BitsTransfer (لمهمة معروفة فقط)
::: field المصدر
<https://learn.microsoft.com/powershell/module/bitstransfer/get-bitstransfer>

مدمج
::: end

::: card
id: p10-3880
title: Get-ProcessMitigation — Exploit Protection
origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3880–3900
::: field ببساطة
بيعرض حماية الجهاز من استغلال الثغرات لكل برنامج.
تحتاجه لما برنامج قديم مش راضي يشتغل بسبب الحماية.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 1709+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Security & Privacy

**البيئة:** PowerShell

**النوع:** معلومات

يعرض حمايات الذاكرة المفعّلة (DEP، ASLR، CFG) للنظام أو برنامج معيّن.

**طريقة الاستخدام:** لبرنامج: Get-ProcessMitigation -Name chrome.exe

**الفائدة:** تدقيق حماية الذاكرة بلا واجهة.
::: field الأمر أو المسار
```powershell
Get-ProcessMitigation -System
```

- `Get-ProcessMitigation -Name chrome.exe`
::: field النتيجة المتوقعة
إعدادات التخفيف المفعّلة.
::: field التراجع
غير مطلوب للقراءة
::: field المصدر
<https://learn.microsoft.com/powershell/module/processmitigations/get-processmitigation>

مدمج
::: end

::: card
id: p18-3932
title: 18.1. فتح وإغلاق المنافذ عبر PowerShell
origin: الجزء الثامن عشر: Windows Firewall المتقدم › 18.1. فتح وإغلاق المنافذ عبر PowerShell › الأسطر 3932–3962
::: field ببساطة
بيضيف أو يشيل قاعدة بتسمح لبرنامج يفتح منفذ في الجدار الناري.
تحتاجه لما لعبة أو برنامج محتاج يفتح منفذ ومش شغال.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
متوسط — قاعدة سماح تفتح منفذاً، وقاعدة حظر قد تقطع اتصال تطبيق (تقدير)
::: field المتطلبات
PowerShell كمسؤول (وحدة NetSecurity) (تقدير)
::: field الخطوات
**مثال محدود للسماح بمنفذ على شبكة Private فقط:**

افتح منفذاً فقط لتطبيق يستمع عليه فعلاً، وحدد الملف التنفيذي والعناوين المطلوبة. لا تستخدم هذا المثال على شبكة عامة أو لتطبيق غير موثوق.

**حظر برنامج بالكامل:**

**حذف قاعدة:**

📚 **مرجع:** [Microsoft - NetFirewallRule](https://learn.microsoft.com/en-us/powershell/module/netsecurity/new-netfirewallrule)
::: field الأمر أو المسار
```powershell
New-NetFirewallRule `
    -DisplayName "Allow Local HTTP 8080" `
    -Direction Inbound `
    -Protocol TCP `
    -LocalPort 8080 `
    -Profile Private `
    -RemoteAddress LocalSubnet `
    -Action Allow
```

```powershell
New-NetFirewallRule `
    -DisplayName "Block Notepad Internet" `
    -Direction Outbound `
    -Program "C:\Windows\System32\notepad.exe" `
    -Action Block
```

```powershell
Remove-NetFirewallRule -DisplayName "Allow HTTP 8080"
```
::: field النتيجة المتوقعة
تظهر القاعدة في Windows Defender Firewall → Advanced settings وتُطبع تفاصيلها بعد الإنشاء (تقدير)
::: field التراجع
Remove-NetFirewallRule -DisplayName "Allow HTTP 8080" (أو اسم القاعدة التي أنشأتها)
::: field المصدر
https://learn.microsoft.com/en-us/powershell/module/netsecurity/new-netfirewallrule
::: end

::: card
id: p18-3970
title: 18.3. تحليل القواعد الحالية
origin: الجزء الثامن عشر: Windows Firewall المتقدم › 18.3. تحليل القواعد الحالية › الأسطر 3970–3986
::: field ببساطة
بيعرض قواعد الجدار الناري الموجودة.
تحتاجه قبل ما تضيف قاعدة، تتأكد إن فيه قاعدة قديمة مش مطلوبة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
منخفض — عرض وتصدير فقط (تقدير)
::: field المتطلبات
PowerShell كمسؤول لتصدير القواعد بـ netsh advfirewall export (تقدير)
::: field الخطوات
شغّل الأوامر في PowerShell: اعرض القواعد الواردة النشطة، ثم قواعد تطبيق معين، ثم صدّر نسخة .wfw إلى سطح المكتب.

لا تشغّل أمر الاستيراد إلا لاستعادة ملف تعرف مصدره وتأكدت من ملاءمته.
::: field الأمر أو المسار
```powershell
# عرض جميع قواعد الـ Inbound النشطة
Get-NetFirewallRule -Direction Inbound -Enabled True | 
    Select-Object DisplayName, Action, Profile

# البحث عن قواعد لبرنامج معين
Get-NetFirewallRule | Where-Object {$_.DisplayName -like "*Chrome*"}

# تصدير القواعد إلى ملف في مجلد المستخدم
netsh advfirewall export "$env:USERPROFILE\Desktop\firewall_backup.wfw"

# ⚠️ الاستيراد يغيّر القواعد الحالية؛ استخدمه فقط لاستعادة ملف تعرف مصدره وتأكدت من ملاءمته
# netsh advfirewall import "$env:USERPROFILE\Desktop\firewall_backup.wfw"
```
::: field النتيجة المتوقعة
جداول بالقواعد (الاسم، الإجراء، الملف الشخصي) وملف firewall_backup.wfw في مجلد المستخدم (تقدير)
::: field التراجع
لا ينطبق — التصدير لا يغيّر القواعد؛ الاستيراد هو الذي يغيّرها
::: field المصدر
https://learn.microsoft.com/en-us/powershell/module/netsecurity/get-netfirewallrule
::: end

::: card
id: p19-4019
title: 19.3. البحث المتقدم في السجلات
origin: الجزء التاسع عشر: Event Viewer — تحليل الأحداث واستكشاف الأعطال › 19.3. البحث المتقدم في السجلات › الأسطر 4019–4048
::: field ببساطة
بيدوّر في سجلات الأحداث بشرط معين وتاريخ.
تحتاجه لما تفتش عن حدث معين خلال فترة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
منخفض — قراءة وتصدير سجلات (تقدير)
::: field المتطلبات
PowerShell كمسؤول لقراءة سجل Security، وإلا فقد تظهر أخطاء وصول (تقدير)
::: field الخطوات
**البحث عن محاولات دخول فاشلة:**

**البحث عن Scheduled Tasks الجديدة:**

**تصدير السجل للتحليل (قد يتضمن معلومات حساسة):**

احمِ الملف ولا تشاركه علناً؛ قد يحتوي أسماء حسابات وعناوين وأحداث دخول.

---
::: field الأمر أو المسار
```powershell
Get-WinEvent -FilterHashtable @{
    LogName = 'Security'
    Id = 4625
    StartTime = (Get-Date).AddDays(-7)
} | Select-Object TimeCreated, Message | Format-List
```

```powershell
Get-WinEvent -FilterHashtable @{
    LogName = 'Security'
    Id = 4698
} | Select-Object -First 20 TimeCreated, Message
```

```powershell
$logDir = Join-Path $env:USERPROFILE 'EventExports'
New-Item -ItemType Directory -Path $logDir -Force | Out-Null
wevtutil epl Security (Join-Path $logDir 'Security_Export.evtx')
```
::: field النتيجة المتوقعة
قائمة أحداث 4625 (فشل دخول) و4698 (مهمة جديدة) بوقتها ورسالتها، وملف Security_Export.evtx في مجلد EventExports (تقدير)
::: field التراجع
لا ينطبق — قراءة فقط؛ احذف ملفات التصدير إن لم تحتجها
::: field المصدر
https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.diagnostics/get-winevent
::: end

::: card
id: p19-4054
title: Get-WinEvent — أخطاء آخر 24 ساعة
origin: الجزء التاسع عشر: Event Viewer — تحليل الأحداث واستكشاف الأعطال › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4054–4074
::: field ببساطة
بيجيب الأخطاء المهمة اللي حصلت في آخر يوم.
تحتاجه أول ما الجهاز يعمل مشكلة غريبة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 2+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator (لسجل Security)
::: field الخطوات
**الفئة:** System Monitoring & Logging

**البيئة:** PowerShell

**النوع:** تشخيص

يسحب أحداث الأخطاء والحرجة من سجل النظام بتصفية سريعة.

**طريقة الاستخدام:** FilterHashtable أسرع بكثير من Where-Object.

**الفائدة:** معرفة سبب الانهيارات وإعادة التشغيل.
::: field الأمر أو المسار
```powershell
Get-WinEvent -FilterHashtable @{LogName='System';Level=1,2;StartTime=(Get-Date).AddDays(-1)} | Select TimeCreated,Id,ProviderName,Message -First 20
```

- `Get-WinEvent -ListLog * | Sort RecordCount -Desc | Select -First 5`
::: field النتيجة المتوقعة
قائمة أحداث الأخطاء.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.diagnostics/get-winevent>

مدمج
::: end

::: card
id: p19-4076
title: wevtutil — تصدير وتفريغ السجلات
origin: الجزء التاسع عشر: Event Viewer — تحليل الأحداث واستكشاف الأعطال › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4076–4100
::: field ببساطة
بيصدّر أو يقرا سجلات الأحداث من سطر الأوامر.
تحتاجه لما تحب تحفظ السجل وتبعته لحد خبير.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows Vista+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** System Monitoring & Logging

**البيئة:** CMD

**النوع:** تشخيص

استعلام وتصدير سجلات الأحداث من CMD؛ مسح السجل إجراء عالي الأثر لا تستخدمه كصيانة روتينية.

**طريقة الاستخدام:** epl لتصدير سجل كامل.

**الفائدة:** أرشفة السجلات قبل الصيانة.

---
::: field الأمر أو المسار
```bat
wevtutil qe System /c:10 /rd:true /f:text
```

- `wevtutil epl System %TEMP%\system.evtx`
  - `wevtutil el`
::: field النتيجة المتوقعة
آخر 10 أحداث نصيًا.
::: field التراجع
سجل cl لا يُتراجع عنه — صدّر أولًا
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/wevtutil>

مدمج
::: end

::: card
id: p12-4152
title: w32tm — فحص ومزامنة الوقت
origin: الجزء الثاني عشر: حل المشكلات الشائعة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4152–4173
::: field ببساطة
بيتحقق من إعداد الوقت ومزامنته مع سيرفر.
تحتاجه لما الساعة في الجهاز غلط أو الشهادات بتقولك الوقت مش مظبوط.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows XP+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
خدمة Windows Time مفعّلة

Administrator (للمزامنة)
::: field الخطوات
**الفئة:** Windows Troubleshooting & Repair

**البيئة:** CMD

**النوع:** تشخيص

يفحص مصدر الوقت ويزامن الساعة؛ خطأ الوقت يكسر شهادات HTTPS وتسجيل الدخول.

**طريقة الاستخدام:** للإصلاح: w32tm /resync

**الفائدة:** أخطاء شهادة أمنية بسبب ساعة خاطئة.
::: field الأمر أو المسار
```bat
w32tm /query /status
```

- `w32tm /resync`
  - `w32tm /query /peers`
::: field النتيجة المتوقعة
مصدر الوقت وآخر مزامنة.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands>

مدمج
::: end

::: card
id: p12-4175
title: أحداث الإطفاء المفاجئ والشاشة الزرقاء
origin: الجزء الثاني عشر: حل المشكلات الشائعة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4175–4193
::: field ببساطة
بيجيب أحداث الإطفاء المفاجئ والشاشة الزرقاء.
تحتاجه لما الجهاز بيقف فجأة وعايز تعرف حصل إمتى وكام مرة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows Vista+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Windows Troubleshooting & Repair

**البيئة:** PowerShell

**النوع:** تشخيص

يجلب Kernel-Power 41 (إطفاء غير نظيف) وBugCheck 1001 من سجل النظام.

**طريقة الاستخدام:** إن لم توجد أحداث يظهر خطأ «No events were found» وهذا طبيعي.

**الفائدة:** معرفة متى وكيف انهار الجهاز.
::: field الأمر أو المسار
```powershell
Get-WinEvent -FilterHashtable @{LogName='System';Id=41,1001} -MaxEvents 10 | Select TimeCreated,Id,Message
```
::: field النتيجة المتوقعة
أحدث الأحداث بتواريخها.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.diagnostics/get-winevent>

مدمج
::: end

::: card
id: p12-4195
title: Checkpoint-Computer — نقطة استعادة قبل أي تعديل
origin: الجزء الثاني عشر: حل المشكلات الشائعة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4195–4216
::: field ببساطة
بيعمل نقطة استعادة قبل التعديل عشان ترجع لها لو حصل مشكلة.
تحتاجه قبل أي تعديل مهم على النظام.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows PowerShell 5.1 (غير متاح في PowerShell 7)
::: field مستوى الخطر
منخفضة
::: field المتطلبات
حماية النظام (System Protection) مفعّلة على C:

Administrator
::: field الخطوات
**الفئة:** Windows Troubleshooting & Repair

**البيئة:** PowerShell

**النوع:** تعديل

ينشئ نقطة استعادة عند دعم System Protection وتوفر مساحة. نقطة الاستعادة ليست نسخة احتياطية من ملفاتك ولا تضمن التراجع عن كل تحديث أو تغيير.

**طريقة الاستخدام:** افتراضيًا نقطة واحدة كل 24 ساعة. العرض: Get-ComputerRestorePoint.

**الفائدة:** خيار استرداد إضافي لبعض ملفات النظام والإعدادات؛ احتفظ بنسخة احتياطية منفصلة للبيانات.
::: field الأمر أو المسار
```powershell
Checkpoint-Computer -Description "Before tweak" -RestorePointType MODIFY_SETTINGS
```

- `Get-ComputerRestorePoint`
  - `Enable-ComputerRestore -Drive C:\`
::: field النتيجة المتوقعة
نقطة استعادة جديدة.
::: field التراجع
Restore-Computer -RestorePoint <رقم> (PowerShell 5.1)
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.management/checkpoint-computer>

مدمج
::: end

::: card
id: p12-4218
title: reagentc /info — حالة بيئة الاسترداد
origin: الجزء الثاني عشر: حل المشكلات الشائعة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4218–4242
::: field ببساطة
بيوريك حالة أدوات الاسترداد في الجهاز.
تحتاجه لما الإقلاع الآمن أو الاسترداد مش شغال.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows Vista+
::: field مستوى الخطر
متوسطة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** Windows Troubleshooting & Repair

**البيئة:** CMD

**النوع:** تشخيص

يفحص هل WinRE مفعّل وأين ملفه؛ ضروري لإصلاح الإقلاع ولـ shutdown /r /o.

**طريقة الاستخدام:** للتفعيل: reagentc /enable

**الفائدة:** تشخيص لماذا لا تعمل خيارات الاسترداد.

---
::: field الأمر أو المسار
```bat
reagentc /info
```

- `reagentc /enable`
  - `reagentc /disable`
::: field النتيجة المتوقعة
Windows RE status: Enabled/Disabled.
::: field التراجع
reagentc /disable
::: field المصدر
<https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands>

مدمج
::: end

::: card
id: p20-4297
title: DISM — تنظيف مخزن المكوّنات
origin: الجزء العشرون: إصلاح مشاكل Windows Update › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4297–4317
::: field ببساطة
بيفحص وينضّف مخزن تحديثات النظام اللي بيكبر مع الوقت.
تحتاجه لما مساحة القرص تقل بسبب ملفات التحديثات القديمة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 8.1+
::: field مستوى الخطر
متوسطة
::: field المتطلبات
لا شيء

Administrator
::: field الخطوات
**الفئة:** System Optimization & Performance

**البيئة:** CMD

**النوع:** تعديل

يحلّل WinSxS ويزيل نسخ التحديثات القديمة لتحرير مساحة.

**طريقة الاستخدام:** إن أوصى التحليل: DISM /Online /Cleanup-Image /StartComponentCleanup

**الفائدة:** تحرير جيجابايتات بأمان.
::: field الأمر أو المسار
```bat
DISM /Online /Cleanup-Image /AnalyzeComponentStore
```

- `DISM /Online /Cleanup-Image /StartComponentCleanup`
::: field النتيجة المتوقعة
تقرير بحجم المخزن وتوصية.
::: field التراجع
لا رجوع لإزالة التحديثات القديمة
::: field المصدر
<https://learn.microsoft.com/windows-hardware/manufacture/desktop/clean-up-the-winsxs-folder>

مدمج
::: end

::: card
id: p20-4319
title: هل ينتظر الجهاز إعادة تشغيل؟
origin: الجزء العشرون: إصلاح مشاكل Windows Update › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4319–4339
::: field ببساطة
بيسأل النظام إذا كان مستني إعادة تشغيل لإكمال تحديث.
تحتاجه لما تحديث مش بيكتمل ومحتاج تعرف السبب.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 7+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** Windows Troubleshooting & Repair

**البيئة:** PowerShell

**النوع:** تشخيص

يفحص مفاتيح السجل التي يضعها Windows Update والمثبّتات عند انتظار إعادة تشغيل.

**طريقة الاستخدام:** True يعني مطلوب إعادة تشغيل. فحص إضافي أدناه.

**الفائدة:** لماذا فشل تحديث أو تثبيت برنامج قبل إعادة التشغيل.
::: field الأمر أو المسار
```powershell
Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending'
```

- `Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired'`
::: field النتيجة المتوقعة
True/False.
::: field التراجع
غير مطلوب
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.management/test-path>

مدمج
::: end

::: card
id: p20-4341
title: Get-WindowsUpdateLog — سجل Windows Update قابل للقراءة
origin: الجزء العشرون: إصلاح مشاكل Windows Update › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4341–4362
::: field ببساطة
بيحوّل سجل تحديثات Windows لملف تقدر تقرا فيه.
تحتاجه لما تحديث بيفشل بشكل متكرر.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10+
::: field مستوى الخطر
منخفضة
::: field المتطلبات
إنترنت (يحمّل رموز من Microsoft)

Administrator
::: field الخطوات
**الفئة:** Windows Troubleshooting & Repair

**البيئة:** PowerShell

**النوع:** تشخيص

يحوّل أثر ETL للتحديثات إلى ملف نصي.

**طريقة الاستخدام:** ابحث في الملف عن FATAL أو 0x8 لأكواد الخطأ.

**الفائدة:** معرفة سبب فشل تحديث معيّن.

---
::: field الأمر أو المسار
```powershell
Get-WindowsUpdateLog -LogPath $env:USERPROFILE\WU.log
```
::: field النتيجة المتوقعة
ملف WU.log.
::: field التراجع
احذف الملف
::: field المصدر
<https://learn.microsoft.com/powershell/module/windowsupdate/get-windowsupdatelog>

مدمج
::: end

::: card
id: p13-4379
title: 13.1. التثبيت والإعداد الأساسي
origin: الجزء الثالث عشر: WSL2 — Linux داخل Windows › 13.1. التثبيت والإعداد الأساسي › الأسطر 4379–4407
::: field ببساطة
بيثبت لينكس جوه Windows بأمر واحد.
تحتاجه لو محتاج تشتغل بأدوات لينكس من غير جهاز تاني.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10، Windows 11
::: field مستوى الخطر
منخفض إلى متوسط — تثبيت مكوّن نظام وإعادة تشغيل (تقدير)
::: field المتطلبات
Windows 10 إصدار 2004 (Build 19041) أو أحدث، أو Windows 11؛ صلاحيات مسؤول؛ وتفعيل Virtualization في BIOS/UEFI
::: field الخطوات
**التثبيت بأمر واحد (Windows 10 2004+ / Windows 11):**

**اختيار توزيعة معينة:**

**تحديد WSL2 كإصدار افتراضي:**

**التحقق من الإصدار:**

💡 يجب أن يظهر `VERSION 2` بجانب كل توزيعة.

📚 **مرجع:** [Microsoft - WSL](https://learn.microsoft.com/en-us/windows/wsl/)
::: field الأمر أو المسار
```powershell
# يثبت WSL2 + Ubuntu افتراضياً
wsl --install
```

```powershell
# عرض التوزيعات المتاحة
wsl --list --online

# تثبيت توزيعة محددة
wsl --install -d Debian
wsl --install -d kali-linux
```

```powershell
wsl --set-default-version 2
```

```powershell
wsl --list --verbose
```
::: field النتيجة المتوقعة
تثبيت WSL2 مع توزيعة Ubuntu افتراضية، وظهور VERSION 2 بجانب التوزيعة في wsl --list --verbose (تقدير)
::: field التراجع
wsl --unregister <اسم التوزيعة> لإزالة تسجيلها، أو إلغاء تفعيل ميزتي Windows Subsystem for Linux وVirtual Machine Platform من Turn Windows features on or off (تقدير)
::: field المصدر
https://learn.microsoft.com/en-us/windows/wsl/
::: end

::: card
id: p13-4446
title: 13.4. أوامر WSL المهمة
origin: الجزء الثالث عشر: WSL2 — Linux داخل Windows › 13.4. أوامر WSL المهمة › الأسطر 4446–4464
::: field ببساطة
أوامر بتدير لينكس اللي جوه Windows: توقفها، تصدّرها، تنقلها.
تحتاجه لما توزيعة تبوظ أو تحب تنقلها لجهاز تاني.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 2004+ و11 بعد تثبيت WSL (تقدير)
::: field مستوى الخطر
متوسط — wsl --unregister يحذف التوزيعة وملفاتها نهائياً (تقدير)
::: field المتطلبات
WSL مثبت، ومساحة كافية على القرص لملف التصدير (تقدير)
::: field الخطوات
نفّذ الأوامر من PowerShell: أوقف كل التوزيعات، صدّر نسخة .tar، ثم استوردها باسم ومسار جديدين، وتحقق بتشغيل أمر Linux مباشرة.
::: field الأمر أو المسار
```powershell
# إيقاف تشغيل جميع توزيعات Linux
wsl --shutdown

# تصدير توزيعة كنسخة احتياطية
wsl --export Ubuntu "D:\Ubuntu_backup.tar"

# استيراد توزيعة من نسخة احتياطية
wsl --import Ubuntu "D:\WSL\Ubuntu" "D:\Ubuntu_backup.tar"

# ⚠️ يحذف تسجيل التوزيعة وملفاتها نهائياً؛ صدّر نسخة وتحقق منها أولاً
# wsl --export Ubuntu "D:\Ubuntu_backup.tar"
# wsl --unregister Ubuntu

# تشغيل أمر Linux مباشرة من PowerShell
wsl ls -la /home
```
::: field النتيجة المتوقعة
ملف Ubuntu_backup.tar، وتوزيعة مستوردة تعمل من المسار الجديد، ومخرجات ls -la من داخل التوزيعة (تقدير)
::: field التراجع
احتفظ بملف التصدير قبل أي unregister؛ الاستيراد منه يعيد التوزيعة، أما توزيعة حُذفت بلا نسخة فلا تُستعاد (تقدير)
::: field المصدر
https://learn.microsoft.com/en-us/windows/wsl/basic-commands
::: end

::: card
id: p13-4466
title: 13.5. تشغيل Docker داخل WSL2
origin: الجزء الثالث عشر: WSL2 — Linux داخل Windows › 13.5. تشغيل Docker داخل WSL2 › الأسطر 4466–4484
::: field ببساطة
بيشغّل برامج الحاويات جوه لينكس اللي على Windows.
تحتاجه لو بتشتغل على برامج بتتبني وتشتغل في حاويات.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 2004+ و11 مع WSL2 (تقدير)
::: field مستوى الخطر
منخفض — حاويات تجريبية؛ احذر نشر المنفذ على كل الواجهات (تقدير)
::: field المتطلبات
Docker Desktop مثبت ومفعّل عليه WSL 2 based engine، وWSL2 يعمل (تقدير)
::: field الخطوات
**من داخل WSL terminal:**

💡 الشبكة مشتركة بين Windows وWSL2، أي خدمة على `localhost` داخل Linux متاحة من Windows أيضاً.
::: field الأمر أو المسار
```powershell
# تثبيت Docker Desktop مع تفعيل WSL2 Backend
# من إعدادات Docker Desktop: Settings → General → Use WSL 2 based engine ✅
```

```bash
# التحقق من عمل Docker
docker run hello-world

# تشغيل خادم ويب
docker run -d -p 127.0.0.1:8080:80 nginx
# الربط على loopback يجعل الخدمة محلية على المضيف
# ثم افتح المتصفح على: http://localhost:8080
```
::: field النتيجة المتوقعة
رسالة Hello from Docker، وحاوية nginx تعمل وتفتح صفحة الترحيب على http://localhost:8080 (تقدير)
::: field التراجع
docker rm -f <اسم أو معرّف الحاوية> لإيقافها وحذفها، وdocker rmi nginx لحذف الصورة (تقدير)
::: field المصدر
https://learn.microsoft.com/en-us/windows/wsl/basic-commands
::: end

::: card
id: p14-4554
title: 14.1. تفعيل Hyper-V
origin: الجزء الرابع عشر: Hyper-V وبيئات الاختبار › 14.1. تفعيل Hyper-V › الأسطر 4554–4566
::: field ببساطة
بيفعّل ميزة تشغيل أجهزة وهمية على Windows.
تحتاجه لما تحب تجرب نظام أو إعداد خطير في بيئة معزولة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10/11 Pro وEnterprise وEducation — غير متوفر في Home
::: field مستوى الخطر
متوسط — يتطلب إعادة تشغيل، وقد يتعارض مع محاكيات تعتمد على virtualization (تقدير)
::: field المتطلبات
صلاحيات مسؤول، وتفعيل Virtualization (VT-x/AMD-V) في BIOS/UEFI، وإعادة تشغيل (تقدير)
::: field الخطوات
⚠️ يتطلب إعادة تشغيل. تأكد من تفعيل Virtualization في BIOS أولاً.

📚 **مرجع:** [Microsoft - Hyper-V](https://learn.microsoft.com/en-us/virtualization/hyper-v-on-windows/)
::: field الأمر أو المسار
```powershell
# تفعيل Hyper-V من PowerShell (كمسؤول)
Enable-WindowsOptionalFeature -Online -FeatureName Microsoft-Hyper-V -All
```

أو عبر لوحة التحكم:

```
Control Panel → Programs → Turn Windows features on or off → Hyper-V ✅
```
::: field النتيجة المتوقعة
تصبح ميزة Microsoft-Hyper-V مفعّلة بعد إعادة التشغيل، ويظهر Hyper-V Manager وأدوات PowerShell (تقدير)
::: field التراجع
Disable-WindowsOptionalFeature -Online -FeatureName Microsoft-Hyper-V-All ثم إعادة تشغيل (تقدير)
::: field المصدر
https://learn.microsoft.com/en-us/virtualization/hyper-v-on-windows/
::: end

::: card
id: p14-4594
title: 14.3. Checkpoint (نقطة استعادة للـ VM)
origin: الجزء الرابع عشر: Hyper-V وبيئات الاختبار › 14.3. Checkpoint (نقطة استعادة للـ VM) › الأسطر 4594–4606
::: field ببساطة
بيعمل نقطة ترجع لها في جهاز وهمي قبل التجربة.
تحتاجه قبل ما تجرب حاجة على جهاز وهمي وتخاف تخربه.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 مع Hyper-V
::: field مستوى الخطر
متوسط — الاسترجاع يعيد حالة القرص الافتراضي ويفقد ما بعده (تقدير)
::: field المتطلبات
نسخة احتياطية أو نقطة استعادة قبل التنفيذ
::: field الخطوات
⚠️ Checkpoint ليس نسخة احتياطية أو حاجزاً أمنياً ضد البرمجيات الخبيثة؛ قد يستهلك مساحة كبيرة، واسترجاعه يعيد حالة القرص الافتراضي فقط ولا يتراجع عن تغييرات خارج الـVM. استخدمه في التطوير/الاختبار، واحتفظ بنسخة مستقلة للبيانات المهمة.
::: field الأمر أو المسار
```powershell
# إنشاء Checkpoint
Checkpoint-VM -Name "TestVM" -SnapshotName "قبل_التجربة"

# العودة لـ Checkpoint
Restore-VMCheckpoint -Name "قبل_التجربة" -VMName "TestVM"

# حذف Checkpoint
Remove-VMCheckpoint -VMName "TestVM" -Name "قبل_التجربة"
```
::: field النتيجة المتوقعة
تظهر نقطة استرجاع باسم محدد في Hyper-V Manager، ويعيد Restore-VMCheckpoint الجهاز إلى تلك الحالة (تقدير)
::: field التراجع
Remove-VMCheckpoint -VMName "TestVM" -Name "قبل_التجربة" لحذف النقطة، والرجوع لحالة سابقة يتم بـ Restore-VMCheckpoint (تقدير)
::: field المصدر
https://learn.microsoft.com/en-us/powershell/module/hyper-v/checkpoint-vm
::: end

::: card
id: p17-5002
title: 17.3. إدارة المهام الموجودة
origin: الجزء السابع عشر: Task Scheduler — أتمتة المهام › 17.3. إدارة المهام الموجودة › الأسطر 5002–5022
::: field ببساطة
بيعرض المهام المجدولة وتقدر تشغّلها أو توقفها.
تحتاجه لما تحب تعرف إيه اللي بيشتغل لوحده في الخلفية.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 10 و11 (وحدة ScheduledTasks) (تقدير)
::: field مستوى الخطر
متوسط — Unregister-ScheduledTask يحذف المهمة نهائياً (تقدير)
::: field المتطلبات
PowerShell؛ مهام النظام أو التغيير على مستوى الجهاز يحتاج مسؤول (تقدير)
::: field الخطوات
⚠️ لا تعطّل مهام تحديث Microsoft Edge أو Adobe أو Google لمجرد تقليل المهام الخلفية؛ قد يؤدي ذلك إلى تأخير تحديثات الأمان. إذا كانت مهمة تطبيق غير مستخدم، أزل التطبيق بالطريقة الرسمية أو غيّر إعداد التحديث عبر واجهته، لا بإيقاف مهام عامة.
::: field الأمر أو المسار
```powershell
# عرض جميع المهام
Get-ScheduledTask | Where-Object {$_.State -ne 'Disabled'}

# تشغيل مهمة يدوياً
Start-ScheduledTask -TaskName "WeeklyCleanup"

# معاينة بيانات مهمة قبل تغييرها
Get-ScheduledTask -TaskName 'UserTaskCheck' | Format-List *

# معاينة الحذف أولاً؛ أزل -WhatIf فقط بعد التحقق من الاسم والمسار والمالك
Unregister-ScheduledTask -TaskName 'UserTaskCheck' -WhatIf

# عرض سجل تنفيذ مهمة
Get-ScheduledTaskInfo -TaskName "WeeklyCleanup"
```
::: field النتيجة المتوقعة
جداول بالمهام غير المعطّلة وتفاصيلها، وتشغيل يدوي للمهمة، وسجل آخر تنفيذ (تقدير)
::: field التراجع
صدّر المهمة قبل الحذف: Export-ScheduledTask -TaskName "UserTaskCheck" > task.xml، ثم Register-ScheduledTask -Xml (Get-Content task.xml) -TaskName "UserTaskCheck"
::: field المصدر
https://learn.microsoft.com/en-us/powershell/module/scheduledtasks/get-scheduledtask
::: end

::: card
id: p23-5135
title: Remove-Item -WhatIf — تنظيف TEMP بتجربة
origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 5135–5155
::: field ببساطة
بيوريك الملفات اللي هتتحذف من غير ما يحذفها فعلاً.
تحتاجه قبل أي تنظيف للملفات المؤقتة، تتأكد إن مفيش حاجة مهمة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 3+
::: field مستوى الخطر
مرتفعة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** System Optimization & Performance

**البيئة:** PowerShell

**النوع:** تعديل

يحذف الملفات المؤقتة؛ -WhatIf يعرض ما سيحدث دون حذف.

**طريقة الاستخدام:** المعاينة لا تحذف. لا تزل `-WhatIf` من أمر عام دون مراجعة كل مسار؛ قد تحتوي TEMP ملفات يحتاجها برنامج أو جلسة مفتوحة. استخدم Storage Settings/Storage Sense أولاً، ولا تنظف بهدف «تسريع» النظام.

**الفائدة:** استرجاع مساحة وتنظيف آثار.
::: field الأمر أو المسار
```powershell
Remove-Item "$env:TEMP\*" -Recurse -Force -WhatIf
```

- `Clear-RecycleBin -WhatIf` (preview only; review before deleting anything)
::: field النتيجة المتوقعة
قائمة بما سيُحذف.
::: field التراجع
لا رجوع بعد الحذف
::: field المصدر
<https://learn.microsoft.com/powershell/module/microsoft.powershell.management/remove-item>

مدمج
::: end

::: card
id: p23-5157
title: forfiles — حذف ملفات أقدم من 30 يومًا
origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 5157–5175
::: field ببساطة
بيلاقي الملفات القديمة حسب تاريخها ويوريك مسارها.
تحتاجه لما تحب تشيل ملفات سجلات قديمة من غير ما تلمس الجديد.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows Vista+
::: field مستوى الخطر
مرتفعة
::: field المتطلبات
لا شيء

عادي
::: field الخطوات
**الفئة:** File & Directory Operations

**البيئة:** CMD

**النوع:** تعديل

ينفّذ أمرًا على ملفات أقدم من عدد أيام محدد.

**طريقة الاستخدام:** يبقى المثال معاينة فقط. لا تستبدل `echo` بأمر حذف مجمع قبل التحقق من النطاق والنسخ الاحتياطي وسياسة الاحتفاظ؛ سجلات قديمة قد تظل مطلوبة للتحقيق أو التدقيق.

**الفائدة:** تنظيف سجلات قديمة مجدولًا.
::: field الأمر أو المسار
```bat
forfiles /p C:\Logs /s /m *.log /d -30 /c "cmd /c echo @path"
```
::: field النتيجة المتوقعة
قائمة المسارات.
::: field التراجع
لا رجوع بعد del
::: field المصدر
<https://learn.microsoft.com/windows-server/administration/windows-commands/forfiles>

مدمج
::: end

::: card
id: p23-5177
title: متغير بيئة دائم عبر .NET بدل setx
origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 5177–5200
::: field ببساطة
بيحفظ متغير بيئة بشكل دائم من غير ما تعيد تشغيل الجهاز.
تحتاجه لما برنامج محتاج مسار أو إعداد يفضل موجود بعد إغلاق النافذة.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
PowerShell 2+
::: field مستوى الخطر
متوسطة
::: field المتطلبات
لا شيء

عادي (Machine يحتاج Administrator)
::: field الخطوات
**الفئة:** Task Automation & Scripting

**البيئة:** PowerShell

**النوع:** تعديل

يضبط متغير بيئة للمستخدم دون حد 1024 حرفًا الذي يقطع PATH بـ setx.

**طريقة الاستخدام:** تظهر القيمة في النوافذ الجديدة فقط. لا تُعدّل PATH دون نسخ قيمته أولًا.

**الفائدة:** أتمتة إعداد بيئة تطوير.

---
::: field الأمر أو المسار
```powershell
[Environment]::SetEnvironmentVariable("MY_VAR","value","User")
```

- `[Environment]::GetEnvironmentVariable("Path","User")`
::: field النتيجة المتوقعة
متغير دائم.
::: field التراجع
[Environment]::SetEnvironmentVariable("MY_VAR",$null,"User")
::: field المصدر
<https://learn.microsoft.com/dotnet/api/system.environment.setenvironmentvariable>

مدمج
::: end

::: card
id: p32-5773
title: ⚡ أمثلة تثبيت عبر winget — راجع الحزمة قبل التنفيذ
origin: الجزء 32: أمثلة على برامج Windows (تحقق قبل التنزيل) › ⚡ أمثلة تثبيت عبر winget — راجع الحزمة قبل التنفيذ › الأسطر 5773–5799
::: field ببساطة
بينزّل ويثبّت برامج من مستودع رسمي بأمر واحد.
تحتاجه لما تحب تثبت برنامج بسرعة من غير ما تدور على ملف التحميل.
::: field القسم
3. الأوامر
::: field نسخة ويندوز
Windows 11، وإصدارات Windows 10 الحديثة، وWindows Server 2025 (مع App Installer)
::: field مستوى الخطر
متوسط — تثبيت برامج يغيّر النظام؛ راجع المعرّف والناشر قبل كل تثبيت (تقدير)
::: field المتطلبات
winget مثبت، واتصال بالإنترنت، وقبول اتفاقية الحزمة (تقدير)
::: field الخطوات
المعرّفات أدناه أمثلة وليست ضماناً لحالة الحزمة أو ناشرها الحالية. قبل كل تثبيت منفرداً، نفّذ بحثاً مثل `winget search Firefox` ثم افحص المعرّف الذي اخترته عبر `winget show --id Mozilla.Firefox --exact`، وتحقق من **Publisher** و**Source** واتفاقيات التثبيت؛ لا تلصق القائمة كاملة في PowerShell دون مراجعتها. قد تتغير المعرّفات أو إتاحة الحزم.
::: field الأمر أو المسار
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
::: field النتيجة المتوقعة
تنزيل الحزمة وتثبيتها وظهورها في winget list؛ بعض الحزم تطلب إعادة تشغيل (تقدير)
::: field التراجع
winget uninstall --id <Package.Id> --exact لإزالة الحزمة المثبتة
::: field المصدر
https://learn.microsoft.com/en-us/windows/package-manager/winget/
::: end

