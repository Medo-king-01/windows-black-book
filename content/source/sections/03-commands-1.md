<!-- typed-section: 03-commands-1 -->
#### ت.7. قياس الأداء الأساسي قبل أي تعديل (Baseline Measurement)

> 🟢 **مستوى الأمان:** آمن تماماً — قراءة فقط، لا يُعدِّل النظام.
> **الهدف:** قياس أداء نظامك الحالي قبل تطبيق أي تحسين، حتى تتمكن من مقارنة النتائج بموضوعية وتحديد ما أثّر فعلاً وما لم يُحدث فرقاً.

> 💡 **لماذا هذه الخطوة ضرورية؟** بدون قياس أساسي (Baseline)، لن تعرف إن كان التحسين أفاد أم لا. كثير من التحسينات "تُحسَّ" نفسياً لكن لا تُقاس فعلياً — القياس يفصل الحقيقة عن الوهم.
> 📚 **نطاق هذا القسم:** أدوات بدء سريعة وتسجيل أولي. لإجراء مقارنة منظمة قبل/بعد وقياسات التأخير والمؤشرات التفصيلية، راجع [الفصل 22](#/c/p22).

<!-- entry: intro|7|1 lines: 328-346 origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.7. قياس الأداء الأساسي قبل أي تعديل (Baseline Measurement) › الأسطر 328–346 -->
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

<!-- entry: intro|7|2 lines: 348-358 origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.7. قياس الأداء الأساسي قبل أي تعديل (Baseline Measurement) › الأسطر 348–358 -->
##### ب. قياس سرعة القرص

**الطريقة السريعة (Task Manager):**
```
Ctrl + Shift + Esc → Performance → Disk
→ لاحظ: Active time % / Read / Write speeds
```

**الأداة المتخصصة:**
- **CrystalDiskMark** (مجاني): يقيس سرعة القراءة/الكتابة التسلسلية والعشوائية
- **الرابط:** https://crystalmark.info/en/software/crystaldiskmark/

<!-- entry: intro|7|3 lines: 360-371 origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.7. قياس الأداء الأساسي قبل أي تعديل (Baseline Measurement) › الأسطر 360–371 -->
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

<!-- entry: p1|2|2 lines: 423-433 origin: الجزء الأول: الأساسيات التقنية › 1.2. Hybrid Boot و Fast Startup › الأسطر 423–433 -->
##### كيفية الإغلاق الحقيقي (Full Shutdown)

**الطريقة الأولى:** اضغط Shift أثناء النقر على Shut down

**الطريقة الثانية:** استخدم الأمر التالي في CMD (كمسؤول):
```cmd
shutdown /s /t 0
```

**لتعطيل Fast Startup مع الإبقاء على Hibernate:** افتح **Control Panel → Power Options → Choose what the power buttons do → Change settings that are currently unavailable**، ثم أزل خيار **Turn on fast startup** إذا كان متاحاً. لا تستخدم `powercfg /h off` لهذا الغرض؛ فهو يعطّل Hibernate وFast Startup معاً ويحذف ملف الإسبات، وحجم المساحة المحررة ليس ثابتاً ويساوي RAM بالضرورة.
> 📚 **مرجع:** [Microsoft - Fast Startup](https://learn.microsoft.com/en-us/windows/win32/power/system-power-states)

<!-- entry: p2|6|2 lines: 546-566 origin: الجزء الثاني: أدوات Windows المدمجة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 546–566 -->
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

<!-- entry: p2|6|3 lines: 568-588 origin: الجزء الثاني: أدوات Windows المدمجة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 568–588 -->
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

<!-- entry: p2|6|5 lines: 610-630 origin: الجزء الثاني: أدوات Windows المدمجة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 610–630 -->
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

<!-- entry: p2|6|6 lines: 632-650 origin: الجزء الثاني: أدوات Windows المدمجة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 632–650 -->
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

<!-- entry: p2|6|7 lines: 652-676 origin: الجزء الثاني: أدوات Windows المدمجة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 652–676 -->
##### DISM /Get-Features — فحص ميزات Windows

> **الفئة:** Windows Hidden Commands & Features · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص/معلومات · **الخطورة:** منخفضة للقراءة فقط؛ تغيير الميزة يتطلب مراجعة توافق وصلاحيات Administrator

يسرد ميزات Windows المفعّلة والمعطّلة (مثل .NET Framework 3.5 أو مكونات Hyper-V/Sandbox عند دعمها). توفر الميزة يتوقف على طبعة Windows والجهاز.

**الأمر:**

```bat
DISM /Online /Get-Features /Format:Table
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** أمر الاستعلام للقراءة فقط. لا تفعّل ميزة إلا عند الحاجة وبعد التحقق من دعم الطبعة والمتطلبات؛ قد تحتاج NetFx3 إلى مصدر مطابق أو Windows Update.
- **أمثلة أو أوامر مرتبطة:**
  - `DISM /Online /Enable-Feature /FeatureName:NetFx3 /All`
  - `DISM /Online /Enable-Feature /FeatureName:Containers-DisposableClientVM /All` (لـWindows Sandbox على طبعة مدعومة)
- **النتيجة:** جدول بالميزات وحالتها.
- **الفائدة:** معرفة حالة المكونات قبل التغيير.
- **التوافق:** Windows 8+؛ تختلف أسماء الميزات والتوفر بحسب الإصدار.
- **التراجع/الإزالة:** بعد التحقق من الاسم الصحيح فقط: `DISM /Online /Disable-Feature /FeatureName:<FeatureName>`؛ قد يتطلب ذلك إعادة تشغيل ويعطّل الوظيفة المعتمدة عليها.
- **المرجع:** <https://learn.microsoft.com/windows-hardware/manufacture/desktop/enable-or-disable-windows-features-using-dism>

---


## الجزء الثاني — إدارة النظام وأدواته <!-- book-group:administration -->

> CMD وPowerShell وGroup Policy والخدمات والأتمتة

<!-- book-chapter:p3 -->
### الجزء الثالث: CMD المتقدم

> 🟡 **المستوى:** متوسط → متقدم
> **متطلب سابق:** الجزء الثاني
> **تحذير ما قبل التنفيذ:** [ ] أنشأت نقطة استعادة | [ ] أفهم ما يفعله كل أمر

#### 3.1. أوامر CMD المتقدمة

<!-- entry: p3|1|1 lines: 812-829 origin: الجزء الثالث: CMD المتقدم › 3.1. أوامر CMD المتقدمة › الأسطر 812–829 -->
##### WMIC (Windows Management Instrumentation)

> ⚠️ **ملاحظة:** تم إهمال هذه الأداة رسمياً في Windows 10/11. استخدم PowerShell بدلاً منها للمهام الجديدة. الأوامر التالية مُدرجة للتوافق مع الأنظمة القديمة فقط.

**إلغاء تثبيت البرامج:** لا تستخدم `wmic product ... call uninstall`؛ استعلام Win32_Product قد يطلق فحوص/إصلاحات Windows Installer، وWMIC متقادم. استخدم **Settings → Apps → Installed apps → Uninstall** أو أداة الشركة المصنّعة.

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

<!-- entry: p3|1|2 lines: 831-840 origin: الجزء الثالث: CMD المتقدم › 3.1. أوامر CMD المتقدمة › الأسطر 831–840 -->
##### Cipher (الحذف الآمن)

> ⚠️ **تحذير:** هذا الأمر يستغرق ساعات طويلة ويمنع استعادة البيانات نهائيًا.

**مسح المساحة الفارغة في القرص C:**
```cmd
cipher /w:C:
```
> 💡 **نصيحة:** استبدل `C:` بالقرص المستهدف. تأكد من وجود مساحة كافية.
> 📚 **مرجع:** [Microsoft - Cipher](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cipher)

<!-- entry: p3|1|3 lines: 842-851 origin: الجزء الثالث: CMD المتقدم › 3.1. أوامر CMD المتقدمة › الأسطر 842–851 -->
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

<!-- entry: p3|2|1 lines: 855-860 origin: الجزء الثالث: CMD المتقدم › 3.2. إدارة الصلاحيات (NTFS Permissions) › الأسطر 855–860 -->
##### الاستيلاء على الملكية (Take Ownership)

```cmd
takeown /f "C:\Windows\System32\example.exe" /a
```
> `/a` تعطي الملكية لمجموعة Administrators وليس للمستخدم الحالي.

<!-- entry: p3|2|2 lines: 862-868 origin: الجزء الثالث: CMD المتقدم › 3.2. إدارة الصلاحيات (NTFS Permissions) › الأسطر 862–868 -->
##### منح صلاحيات كاملة

```cmd
icacls "C:\Windows\System32\example.exe" /grant Administrators:F
```
> 💡 **للتراجع:** `icacls "..." /reset`
> 📚 **مرجع:** [Microsoft - Icacls](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls)

<!-- entry: p3|3|0 lines: 870-889 origin: الجزء الثالث: CMD المتقدم › 3.3. شبكات CMD المتقدمة › الأسطر 870–889 -->
#### 3.3. شبكات CMD المتقدمة

**عرض كلمة مرور شبكة Wi-Fi محفوظة (لشبكتك/جهازك فقط):**

> 🔴 قد يُظهر هذا الأمر كلمة المرور نصاً صريحاً؛ لا تشارك المخرجات أو تسجيل الشاشة. استخدمه فقط إذا كنت مخولاً لإدارة ملف الشبكة.
```cmd
netsh wlan show profile name="اسم_الشبكة" key=clear
```

**إعادة ضبط مكدس الشبكة (خطوة تشخيص أخيرة):**

> قد تعيد ضبط تكوين TCP/IP وتتطلب إعادة تشغيل؛ سجّل IP/DNS الثابت وVPN وإعدادات محول خاصة بالمؤسسة أولاً. لا تستخدمها لمجرد تغيير شبكة عادي.
```cmd
netsh int ip reset
netsh winsock reset
ipconfig /flushdns
```
> 💡 **متى تستخدم:** بعد انقطاع الإنترنت الغامض، أو تغيير الشبكة.
> 📚 **مرجع:** [Microsoft - Netsh](https://learn.microsoft.com/en-us/windows-server/networking/technologies/netsh/netsh)


#### أوامر CLI إضافية مُدمجة من الموسوعة



<!-- entry: p3|4|1 lines: 895-912 origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 895–912 -->
##### robocopy /E /L — معاينة نسخ دون حذف

> **الفئة:** File & Directory Operations · **البيئة:** CMD · **النوع:** معاينة · **الخطورة:** منخفضة مع `/L`

يعرض الملفات المقترح نسخها من المصدر إلى الوجهة دون تنفيذ النسخ أو حذف ملفات الوجهة.

**الأمر:**

```bat
robocopy D:\Src E:\Backup /E /R:2 /W:2 /MT:8 /L /NP /NDL
```

- **المتطلبات:** تحقق من مساري المصدر والوجهة وأن الوجهة وسيط النسخ الصحيح.
- **طريقة الاستخدام:** راجع القائمة أولاً. بعد التحقق، أزل `/L` لتنفيذ النسخ؛ `/E` لا يحذف الملفات الإضافية الموجودة في الوجهة.
- **لا تستخدم `/MIR` كنسخة احتياطية:** هذا الخيار يعكس المصدر على الوجهة ويحذف من الوجهة ما لا يوجد في المصدر.
- **النتيجة:** تقرير معاينة للملفات.
- **التراجع:** النسخ المنفذ قابل للكتابة فوق الملفات؛ احتفظ بنسخ منفصلة واختبر استعادة عينة.
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/robocopy>

<!-- entry: p3|4|2 lines: 914-934 origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 914–934 -->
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

<!-- entry: p3|4|4 lines: 959-979 origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 959–979 -->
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

<!-- entry: p3|4|5 lines: 981-1001 origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 981–1001 -->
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

<!-- entry: p3|4|6 lines: 1003-1021 origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1003–1021 -->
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

<!-- entry: p3|4|7 lines: 1023-1043 origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1023–1043 -->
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
- **المرجع:** <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands>

<!-- entry: p3|4|8 lines: 1045-1065 origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1045–1065 -->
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

<!-- entry: p3|4|9 lines: 1067-1087 origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1067–1087 -->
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

<!-- entry: p3|4|10 lines: 1089-1109 origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1089–1109 -->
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

<!-- entry: p3|4|11 lines: 1111-1132 origin: الجزء الثالث: CMD المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1111–1132 -->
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


<!-- book-chapter:p4 -->
### الجزء الرابع: PowerShell المتقدم

> 🟡 **المستوى:** متقدم
> **متطلب سابق:** الجزء الثالث
> **تحذير ما قبل التنفيذ:** [ ] فهمت سياسة التنفيذ | [ ] أدرك مخاطر الأوامر الإدارية

<!-- entry: p4|1|0 lines: 1141-1158 origin: الجزء الرابع: PowerShell المتقدم › 4.1. تجاوز سياسة التنفيذ (Execution Policy) › الأسطر 1141–1158 -->
#### 4.1. تجاوز سياسة التنفيذ (Execution Policy)

> ⚠️ **تحذير:** تغيير هذه السياسة يقلل من أمان النظام.

**الطريقة المؤقتة (للسكربت الحالي فقط):**
```powershell
PowerShell.exe -ExecutionPolicy Bypass -File .\Script.ps1
```
> استخدم هذا فقط لسكربت تعرف مصدره ومحتواه، على ملف محلي موثوق؛ لا تتجاوز التحذير لتشغيل تنزيل مجهول.

**استثناء مؤقت لعملية PowerShell الحالية فقط (ليس ضبطاً دائماً):**
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

لا تغيّر `LocalMachine` إلى `Unrestricted` أو `Bypass` كحل عام. Execution Policy طبقة توجيه وليست حدّاً أمنياً يمنع مهاجماً؛ تحقّق من مصدر السكربت وتوقيعه ومحتواه، والتزم بسياسة المؤسسة.

> 📚 **مرجع:** [Microsoft - Execution Policy](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/set-executionpolicy)

<!-- entry: p4|2|0 lines: 1160-1181 origin: الجزء الرابع: PowerShell المتقدم › 4.2. أوامر One-Liner قوية › الأسطر 1160–1181 -->
#### 4.2. أوامر One-Liner قوية

**تحميل ملف من الإنترنت (لا ينفّذه):**
```powershell
Invoke-WebRequest -Uri "https://example.com/file.exe" -OutFile "$env:USERPROFILE\Downloads\file.exe"
```
> لا تشغّل الملف بعد تنزيله لمجرد نجاح التحميل؛ تحقق من النطاق الرسمي والتوقيع الرقمي و/أو SHA-256 المنشور، وافحصه بـDefender. لا تستخدم روابط تنزيل من مصادر غير موثوقة.

**أكبر 10 ملفات داخل مجلد المستخدم (قد يستغرق وقتاً):**
```powershell
Get-ChildItem "$env:USERPROFILE" -File -Recurse -ErrorAction SilentlyContinue |
    Sort-Object Length -Descending |
    Select-Object -First 10 FullName, @{Name="MB";Expression={[math]::Round($_.Length / 1MB,1)}}
```
> لا تشغّل المسح على جذر كل الأقراص كروتين؛ قد يستغرق وقتاً طويلاً، ولا تحذف ملفاً لمجرد حجمه قبل معرفة وظيفته ونسخه.

**تصدير جميع تعريفات الجهاز:**
```powershell
Export-WindowsDriver -Online -Destination "D:\DriversBackup"
```
> 💡 **استبدل** `D:\DriversBackup` بالمسار المناسب لجهازك.
> 📚 **مرجع:** [Microsoft - Export-WindowsDriver](https://learn.microsoft.com/en-us/powershell/module/dism/export-windowsdriver)

<!-- entry: p4|3|0 lines: 1183-1194 origin: الجزء الرابع: PowerShell المتقدم › 4.3. إدارة العمليات والخدمات › الأسطر 1183–1194 -->
#### 4.3. إدارة العمليات والخدمات

**عرض عمليات Edge (للقراءة فقط):**
```powershell
Get-Process | Where-Object {$_.ProcessName -like "*Edge*"} | Select-Object ProcessName, Id, CPU, WorkingSet
```
> أغلق المتصفح بالطريقة المعتادة لحفظ الجلسة. `Stop-Process -Force` قد يفقد بيانات غير محفوظة؛ لا تستخدمه جماعياً إلا عند تعطل عملية محددة وبعد مراجعة رقمها.

**الخدمات التي تعمل حاليًا:**
```powershell
Get-Service | Where-Object {$_.Status -eq 'Running'}
```

<!-- entry: p4|4|0 lines: 1196-1205 origin: الجزء الرابع: PowerShell المتقدم › 4.4. إدارة Microsoft Defender بأمان › الأسطر 1196–1205 -->
#### 4.4. إدارة Microsoft Defender بأمان

> 🔴 لا تعطّل الحماية اللحظية ولا تضف استثناءات واسعة كحل للأداء أو لتثبيت برنامج مجهول. الاستثناءات تقلل نطاق الفحص وقد تخفي برمجيات ضارة؛ بعض الإعدادات تخضع لـTamper Protection أو لسياسة المؤسسة.

افتح **Windows Security → Virus & threat protection → Manage settings** لمراجعة الحالة. إذا حُظر ملف موثوق، تحقق من مصدره وتوقيعه وافحصه؛ لا تستثنِ مجلداً عاماً مثل Downloads أو مجلد أدوات مشترك. عند الحاجة المؤسسية، استخدم سياسة Defender المعتمدة ونطاقاً ضيقاً موثقاً، ثم أزل الاستثناء بعد انتهاء الحاجة.

للتشخيص، افحص سجل الحماية واسم التهديد وتفاصيل الكشف، وحدّث تعريفات الحماية. لا تستخدم أوامر PowerShell لتعطيل Defender أو إيقاف إرسال العينات كإجراء تحسين اعتيادي.

> 📚 **مرجع:** [Microsoft - Set-MpPreference](https://learn.microsoft.com/en-us/powershell/module/defender/set-mppreference)


#### أوامر CLI إضافية مُدمجة من الموسوعة



<!-- entry: p4|5|1 lines: 1211-1229 origin: الجزء الرابع: PowerShell المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1211–1229 -->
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

<!-- entry: p4|5|2 lines: 1231-1249 origin: الجزء الرابع: PowerShell المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1231–1249 -->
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

<!-- entry: p4|5|3 lines: 1251-1269 origin: الجزء الرابع: PowerShell المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1251–1269 -->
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

<!-- entry: p4|5|4 lines: 1271-1294 origin: الجزء الرابع: PowerShell المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1271–1294 -->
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


#### أوامر CLI إضافية مُدمجة من الموسوعة



<!-- entry: p8|3|1 lines: 1353-1374 origin: الجزء الثامن: إدارة الخدمات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1353–1374 -->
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

<!-- entry: p8|3|2 lines: 1376-1397 origin: الجزء الثامن: إدارة الخدمات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1376–1397 -->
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

<!-- entry: p8|3|3 lines: 1399-1419 origin: الجزء الثامن: إدارة الخدمات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1399–1419 -->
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

<!-- entry: p22|4|0 lines: 1523-1545 origin: الجزء الثاني والعشرون: دليل القياس والأداء (Benchmarking) › 22.4. قياسات قراءة فقط للأمن والأداء › الأسطر 1523–1545 -->
#### 22.4. قياسات قراءة فقط للأمن والأداء

> نفّذ هذه الفحوصات لتسجيل الحالة ومقارنة الأداء دون تعطيل وسائل الحماية. كرر القياس بالشروط نفسها، ولا تعتبر أمراً واحداً تشخيصاً كاملاً.
>
> ```powershell
> # يعرض حالة التخفيفات؛ يتطلب توفر SpeculationControl module
> Get-SpeculationControlSettings
>
> # اختبار ذاكرة قصير؛ سجّل النتيجة مع حالة VBS/HVCI
> winsat mem
>
> # احفظ وقت البدء يدوياً لمقارنة زمن الإغلاق
> $start = Get-Date
> # أغلق البرامج بالطريقة نفسها وسجّل الزمن يدوياً
>
> # لقطة لموارد التطبيق؛ لا تقيس وحدها أثر Power Throttling
> Get-Process | Where-Object {$_.Name -eq "YOUR_APP"} | Select-Object Name, CPU, WorkingSet
>
> # يعرض حالة Microsoft Defender، وليس حالة Spectre/Meltdown
> Get-MpComputerStatus | Select-Object AMServiceEnabled, RealTimeProtectionEnabled
> ```
>
> ⚠️ **لا تعطّل Spectre/Meltdown أو VBS/HVCI لمجرد إجراء Benchmark.** استخدم مقارنة قراءة فقط، وسجّل إعدادات الحماية جنباً إلى جنب مع نتيجة الاختبار؛ تحديث Windows ليس بديلاً عن إبقاء وسائل التخفيف مفعلة.

#### أوامر CLI إضافية مُدمجة من الموسوعة



<!-- entry: p22|5|1 lines: 1551-1572 origin: الجزء الثاني والعشرون: دليل القياس والأداء (Benchmarking) › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1551–1572 -->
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

<!-- entry: p22|5|2 lines: 1574-1596 origin: الجزء الثاني والعشرون: دليل القياس والأداء (Benchmarking) › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1574–1596 -->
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

<!-- entry: p22|5|3 lines: 1598-1619 origin: الجزء الثاني والعشرون: دليل القياس والأداء (Benchmarking) › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1598–1619 -->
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

<!-- entry: p22|5|4 lines: 1621-1642 origin: الجزء الثاني والعشرون: دليل القياس والأداء (Benchmarking) › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1621–1642 -->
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
- **المرجع:** <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands>

<!-- entry: p22|5|5 lines: 1644-1665 origin: الجزء الثاني والعشرون: دليل القياس والأداء (Benchmarking) › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 1644–1665 -->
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


<!-- entry: p5|4|0 lines: 1793-1810 origin: الجزء الخامس: تحسين الأداء الشامل › 5.4. إعدادات الطاقة المتقدمة › الأسطر 1793–1810 -->
#### 5.4. إعدادات الطاقة المتقدمة

**خطة Ultimate Performance (اختيارية):**

قد تنشئ نسخة من الخطة بالأمر التالي، لكنه لا يفعّلها تلقائياً ولا يضمن تحسناً في الأداء. سجّل الخطة الحالية، ووازن استهلاك الطاقة والحرارة قبل التبديل؛ على اللابتوب استخدم خطة الشركة المصنّعة/Windows أولاً.

```cmd
powercfg -duplicatescheme e9a42b02-d5df-448d-aa00-03f14749eb61
powercfg /list
```

**التحقق من أوضاع النوم:**
```cmd
powercfg /a
```

إذا ظهر **S0 Low Power Idle (Modern Standby)** فقط، فهذا يعني أن الجهاز يعلن دعم نمط Modern Standby بدلاً من S3 التقليدي. لا يدل ذلك وحده على عطل أو استنزاف؛ افحص تقرير SleepStudy/استهلاك البطارية إذا واجهت مشكلة فعلية.
> 📚 **مرجع:** [Microsoft — Powercfg command-line options](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options)

<!-- entry: p5|13|0 lines: 1953-1968 origin: الجزء الخامس: تحسين الأداء الشامل › 5.13. اختبار Core Parking (للتشخيص المتقدم فقط) › الأسطر 1953–1968 -->
#### 5.13. اختبار Core Parking (للتشخيص المتقدم فقط)

> 🟡 **مستوى الأمان:** متقدم.
> **الآلية:** يتيح Core Parking لـWindows تقليل عدد الأنوية المنطقية المتاحة للأحمال الخفيفة لتوفير الطاقة. هذا سلوك طبيعي ولا يثبت وحده وجود تأخير محسوس؛ لا تعطل الركن كتحسين عام.

**التحقق:** افتح `perfmon` وأضف العداد `Processor Information(*)\Parking Status` إن كان متاحاً. عداد استخدام CPU عند الصفر في Resource Monitor لا يعني وحده أن النواة parked. أسماء العدادات قد تختلف حسب لغة Windows.

**اختبار مؤقت على طاقة الكهرباء (AC) فقط:** قبل التغيير، سجّل قيمة `CPMINCORES` الحالية لخطة الطاقة النشطة. يجعل ضبطها على 100% جميع الأنوية متاحة للجدولة ويعطل Core Parking ضمن تلك الخطة؛ لا يثبت أن الأداء سيتحسن.

```powershell
powercfg -setacvalueindex scheme_current sub_processor CPMINCORES 100
powercfg -setactive scheme_current
```

قارن اللعبة/التطبيق نفسه مع الحرارة والطاقة، ثم أعد القيمة الأصلية المسجلة إذا لم يظهر تحسن واضح. لا تطبق هذا الإعداد على البطارية أو جهاز محمول كقاعدة عامة.

> 📚 **مرجع:** [Microsoft - CPMinCores](https://learn.microsoft.com/en-us/windows-hardware/customize/power-settings/options-for-core-parking-cpmincores) يوضح أن القيمة 100 تعطل خوارزمية Core Parking.
#### أوامر CLI إضافية مُدمجة من الموسوعة



<!-- entry: p5|18|1 lines: 2019-2041 origin: الجزء الخامس: تحسين الأداء الشامل › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2019–2041 -->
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
- **المرجع:** <https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options>

<!-- entry: p5|18|2 lines: 2043-2064 origin: الجزء الخامس: تحسين الأداء الشامل › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2043–2064 -->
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

<!-- entry: p5|18|3 lines: 2066-2090 origin: الجزء الخامس: تحسين الأداء الشامل › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2066–2090 -->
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


<!-- entry: p11|3|0 lines: 2216-2223 origin: الجزء الحادي عشر: إدارة التعريفات › 11.3. نسخ التعريفات الحالية › الأسطر 2216–2223 -->
#### 11.3. نسخ التعريفات الحالية

```cmd
dism /online /export-driver /destination:"D:\MyDriversBackup"
```
> 💡 **استبدل** `D:\MyDriversBackup` بالمسار المناسب.
> 📚 **مرجع:** [Microsoft - DISM Export-Driver](https://learn.microsoft.com/en-us/powershell/module/dism/export-windowsdriver)


#### أوامر CLI إضافية مُدمجة من الموسوعة



<!-- entry: p11|4|1 lines: 2229-2250 origin: الجزء الحادي عشر: إدارة التعريفات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2229–2250 -->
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

<!-- entry: p11|4|2 lines: 2252-2272 origin: الجزء الحادي عشر: إدارة التعريفات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2252–2272 -->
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

<!-- entry: p11|4|3 lines: 2274-2294 origin: الجزء الحادي عشر: إدارة التعريفات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2274–2294 -->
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

<!-- entry: p11|4|4 lines: 2296-2316 origin: الجزء الحادي عشر: إدارة التعريفات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2296–2316 -->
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
- **المرجع:** <https://learn.microsoft.com/en-us/powershell/module/dism/export-windowsdriver>

<!-- entry: p11|4|5 lines: 2318-2341 origin: الجزء الحادي عشر: إدارة التعريفات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2318–2341 -->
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


<!-- entry: p16|4|0 lines: 2398-2420 origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › 16.4. تحسين أداء SSD › الأسطر 2398–2420 -->
#### 16.4. تحسين أداء SSD

**ملاحظة بشأن SysMain وPrefetch:**
لا تعطّل SysMain لمجرد أن القرص SSD؛ اختبر أثر ذلك عند وجود مشكلة أداء قابلة للقياس، كما في [الفصل التمهيدي](#/c/intro) و[الفصل 8](#/c/p8). لا تغيّر إعدادات Prefetch عشوائياً؛ سجّل الحالة الأصلية وارجع عنها إذا لم يتحسن القياس.

**اختبار اختياري عند وجود مشكلة مثبتة فقط:**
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

<!-- entry: p16|8|0 lines: 2474-2501 origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › 16.8. تعطيل 8.3 Filename › الأسطر 2474–2501 -->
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

<!-- entry: p16|9|0 lines: 2503-2515 origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › 16.9. تعطيل Last Access Timestamp › الأسطر 2503–2515 -->
#### 16.9. تعطيل Last Access Timestamp

> 🟢 **مستوى الأمان:** آمن جداً.
> **الآلية:** في كل مرة تفتح فيها ملفاً، Windows يُحدّث سمة "آخر وصول" في نظام الملفات، هذه الكتابة المستمرة تُبطئ الـ HDD وتُسرّع تآكل SSD مع مرور الوقت.

**تعطيله:**

```cmd
fsutil behavior set disablelastaccess 1
```

> ✅ **آمن جداً** - لا تأثير على الاستخدام اليومي.


#### أوامر CLI إضافية مُدمجة من الموسوعة



<!-- entry: p16|10|1 lines: 2521-2542 origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2521–2542 -->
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

<!-- entry: p16|10|2 lines: 2544-2565 origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2544–2565 -->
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

<!-- entry: p16|10|4 lines: 2589-2610 origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2589–2610 -->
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

<!-- entry: p16|10|5 lines: 2612-2632 origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2612–2632 -->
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

<!-- entry: p16|10|6 lines: 2634-2652 origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2634–2652 -->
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

<!-- entry: p16|10|7 lines: 2654-2672 origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2654–2672 -->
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

<!-- entry: p16|10|8 lines: 2674-2694 origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2674–2694 -->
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

