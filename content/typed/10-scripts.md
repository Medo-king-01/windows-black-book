<!-- typed-section: scripts | 10. السكربتات الجاهزة -->
<!-- typed-simple: سكربتات بتعمل أكتر من خطوة مرة واحدة، وإزاي ترجع بعدها. -->

::: card
id: intro-309
title: ب. إزالة برامج التضخم المدمجة (Debloat) عبر PowerShell
origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.6. تحسينات متقدمة (Advanced Tweaks) › الأسطر 309–318
::: field ببساطة
سكربت بيشيل البرامج المدمجة اللي مش محتاجها من Windows.
تحتاجه لو الجهاز فيه برامج كتير مش بتستخدمها وبتحجز مساحة.
::: field القسم
10. السكربتات الجاهزة
::: field نسخة ويندوز
Windows 10 و11 (PowerShell 5.1) (تقدير)
::: field مستوى الخطر
🟡 متقدم.
::: field المتطلبات
صلاحيات المسؤول (Administrator)
::: field الخطوات
**الآلية:** يأتي النظام محملاً بتطبيقات مسبقة التثبيت؛ ويمكن لأوامر PowerShell في المثال إزالة بعض الحزم من حساب المستخدم الحالي. تختلف النتيجة بحسب الحزمة، ولا يعني ذلك إزالة كل مكونات التطبيق من النظام.

🔴 **تحذير:** إزالة حزم نظام معينة (مثل Xbox Game Bar) قد تؤثر على تجربة الألعاب إذا كنت تعتمد عليها.

**المسار الأقل مخاطرة:** Settings → Apps → Installed apps → اختر التطبيق → Uninstall إذا كان الخيار متاحاً. راجع التطبيق والمستخدمين الذين يعتمدون عليه، واحتفظ بإمكانية إعادة تثبيته من Microsoft Store أو مصدر الشركة الرسمي. تجنب أوامر إزالة حزم جماعية أو تشغيل PowerShell كمسؤول لمجرد «debloat»؛ بعض الحزم مكونات مشتركة أو قد تعود مع تحديثات.

📚 **مرجع:** [Microsoft - AppxPackage](https://learn.microsoft.com/en-us/powershell/module/appx/remove-appxpackage)

📚 **للتعمق:** راجع [الفصل 5](#/c/p5) لإدارة الذاكرة والأداء، و[الفصل 8](#/c/p8) للخدمات، و[الفصل 16](#/c/p16) لتفاصيل SSD وإدارة الأقراص؛ هذا القسم لا يغني عن مراجعة التحذيرات الخاصة بكل تعديل.
::: field الأمر أو المسار
Settings → Apps → Installed apps → اختر التطبيق → Uninstall إذا كان ال
::: field النتيجة المتوقعة
تُزال الحزم المحددة من حساب المستخدم الحالي وتختفي من قائمة ابدأ والبحث (تقدير)
::: field التراجع
أعد تثبيت التطبيق من Microsoft Store أو من مصدر الشركة الرسمي؛ لا يوجد أمر يعيد الحزمة كما كانت (تقدير)
::: field المصدر
https://learn.microsoft.com/en-us/powershell/module/appx/remove-appxpackage
::: end

::: card
id: p23-5031
title: 23.1. مراجعة تحديثات البرامج عبر winget
origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › 23.1. مراجعة تحديثات البرامج عبر winget › الأسطر 5031–5039
::: field ببساطة
بيراجع البرامج اللي ليها تحديث ويحدّث اللي تختاره.
تحتاجه كل فترة عشان برامجك تفضل محدثة بأمان.
::: field القسم
10. السكربتات الجاهزة
::: field نسخة ويندوز
Windows 11، وإصدارات Windows 10 الحديثة، وWindows Server 2025 (مع App Installer)
::: field مستوى الخطر
منخفض — عرض التحديثات قراءة فقط؛ التحديث نفسه يغيّر إصدار البرنامج (تقدير)
::: field المتطلبات
winget مثبت واتصال بالإنترنت (تقدير)
::: field الخطوات
اعرض التحديثات أولاً، وراجع اسم الناشر والإصدار والمصدر قبل تثبيت أي تحديث. لا تستخدم `--include-unknown` أو `--silent` كخيار جماعي؛ بعض التطبيقات خارج winget أو تستخدم قنوات تحديث خاصة.
::: field الأمر أو المسار
```powershell
winget upgrade
# بعد المراجعة، حدّث تطبيقاً محدداً باستخدام معرّفه الدقيق:
# winget upgrade --id <Package.Id> --exact
```
::: field النتيجة المتوقعة
جدول بالحزم المتوفرة لتحديث (الاسم، المعرّف، الإصدار الحالي والمتاح) (تقدير)
::: field التراجع
التحديث ليس تراجعاً بسيطاً: أعد تثبيت الإصدار السابق يدوياً أو استخدم نقطة استعادة (تقدير)
::: field المصدر
https://learn.microsoft.com/en-us/windows/package-manager/winget/
::: end

::: card
id: p23-5041
title: 23.2. تنظيف Windows — استخدم الأدوات المدمجة
origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › 23.2. تنظيف Windows — استخدم الأدوات المدمجة › الأسطر 5041–5044
::: field ببساطة
خطوات تنظيف آمنة بأدوات النظام بدل سكربتات بتحذف كل حاجة.
تحتاجه لما المساحة تقل، من غير ما تخاطر بملفات مهمة.
::: field القسم
10. السكربتات الجاهزة
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
منخفض — حذف ملفات مؤقتة فقط؛ راجع الفئات قبل التأكيد (تقدير)
::: field المتطلبات
Settings أو Storage Sense؛ تنظيف ملفات النظام يحتاج مسؤول (تقدير)
::: field الخطوات
لا تشغّل سكربتاً جماعياً يحذف `%TEMP%` أو `C:\Windows\Temp` أو Prefetch. الملفات المؤقتة قد تكون قيد الاستخدام، وحذف Prefetch لا يحسن الأداء، و`wsreset` و`ipconfig /flushdns` لا يحرران مساحة قرص بصورة عامة.

لاستعادة مساحة، راجع **Settings → System → Storage → Temporary files** بعناية أو استخدم Storage Sense بعد مراجعة الفئات المحددة. لا تحدد Downloads أو Recycle Bin إلا إذا كنت تقصد حذف محتواها. لمسح DNS cache عند تشخيص مشكلة اسم نطاق فقط، استخدم `ipconfig /flushdns` منفرداً.
::: field الأمر أو المسار
C:\Windows\Temp
::: field النتيجة المتوقعة
تحرير مساحة من الفئات المحددة فقط، دون المساس بالملفات الشخصية (تقدير)
::: field التراجع
لا ينطبق — الملفات المحذوفة من هذه الفئات لا تُستعاد
::: field المصدر
https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cleanmgr
::: end

::: card
id: p23-5046
title: 23.3. سكربت نسخ التعريفات
origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › 23.3. سكربت نسخ التعريفات › الأسطر 5046–5056
::: field ببساطة
بينسخ كل تعريفات الجهاز في مجلد بتاريخ اليوم.
تحتاجه قبل إعادة تثبيت النظام.
::: field القسم
10. السكربتات الجاهزة
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
منخفض — تصدير للقراءة يكتب ملفات في مجلد الوجهة (تقدير)
::: field المتطلبات
السكربت يطلب RunAsAdministrator، ومجلد الوجهة على قرص به مساحة كافية (تقدير)
::: field الخطوات
💡 **ملاحظة:** هذا السكربت يوحد الأوامر من الجزء 4.2 والجزء 11.3 في مكان واحد.
::: field الأمر أو المسار
```powershell
#Requires -RunAsAdministrator
$Destination = "D:\DriversBackup_$(Get-Date -Format 'yyyyMMdd')"
New-Item -ItemType Directory -Path $Destination -Force
Export-WindowsDriver -Online -Destination $Destination
Write-Host "تم النسخ إلى: $Destination" -ForegroundColor Green
```
::: field النتيجة المتوقعة
مجلد D:\DriversBackup_<التاريخ> يحتوي مجلدات التعريفات، ورسالة بالمسار (تقدير)
::: field التراجع
لا ينطبق — لا يغيّر تعريفات النظام؛ احذف مجلد النسخة إن أردت
::: field المصدر
https://learn.microsoft.com/en-us/powershell/module/dism/export-windowsdriver
::: end

::: card
id: p23-5058
title: 23.4. جمع مؤشرات تشخيصية للقراءة فقط
origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › 23.4. جمع مؤشرات تشخيصية للقراءة فقط › الأسطر 5058–5078
::: field ببساطة
بيجمع معلومات الجهاز في تقرير للقراءة فقط.
تحتاجه لما تحب تسجّل حالة جهازك أو تبعتها لحد يساعدك.
::: field القسم
10. السكربتات الجاهزة
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
منخفض — قراءة وتقارير فقط (sfc /verifyonly لا يصلح شيئاً) (تقدير)
::: field المتطلبات
PowerShell كمسؤول لـ sfc /verifyonly وتقرير البطارية (تقدير)
::: field الخطوات
ملاحظة: `sfc /verifyonly` يفحص ولا يصلح. بعض مؤشرات الأقراص أو الحرارة قد لا يدعمها الجهاز؛ النتائج الفارغة ليست وحدها دليلاً على العطل.

إذا أظهر الفحص مشكلة، احفظ النتائج وارجع إلى خطوات التشخيص المناسبة؛ لا تعتبر حالة HealthStatus وحدها ضماناً لسلامة القرص ولا تشغّل إصلاحات عميقة تلقائياً.
::: field الأمر أو المسار
```powershell
Write-Host "=== مؤشرات أساسية ==="
Get-ComputerInfo | Select-Object WindowsProductName, WindowsVersion, OsBuildNumber
Get-PhysicalDisk | Select-Object FriendlyName, OperationalStatus, HealthStatus, MediaType
Get-CimInstance Win32_OperatingSystem | Select-Object @{N='TotalRAM_GB';E={[math]::Round($_.TotalVisibleMemorySize/1MB,1)}}, @{N='FreeRAM_GB';E={[math]::Round($_.FreePhysicalMemory/1MB,1)}}
Get-PSDrive -PSProvider FileSystem | Select-Object Name, @{N='Used_GB';E={[math]::Round($_.Used/1GB,1)}}, @{N='Free_GB';E={[math]::Round($_.Free/1GB,1)}}

# فحص ملفات Windows دون إصلاح تلقائي؛ قد يستغرق وقتاً
sfc /verifyonly

# تقرير البطارية اختياري للأجهزة المحمولة ويحفظ في مجلد المستخدم
$report = Join-Path $env:USERPROFILE 'battery_report.html'
powercfg /batteryreport /output $report
Write-Host "Battery report: $report"
```
::: field النتيجة المتوقعة
مخرجات على الشاشة بإصدار Windows وحالة الأقراص والذاكرة والمساحات، وملف battery_report.html في مجلد المستخدم (تقدير)
::: field التراجع
لا ينطبق — قراءة فقط؛ احذف ملف التقرير إن لم تحتجه
::: field المصدر
https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sfc
::: end

::: card
id: p23-5080
title: 23.5. تثبيت البرامج بموافقة صريحة
origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › 23.5. تثبيت البرامج بموافقة صريحة › الأسطر 5080–5106
::: field ببساطة
بينزّل ويثبّت قائمة برامج انت حددتها.
تحتاجه لما تجهّز جهاز جديد وتحب تثبت برامجك المفضلة مرة واحدة.
::: field القسم
10. السكربتات الجاهزة
::: field نسخة ويندوز
Windows 11، وإصدارات Windows 10 الحديثة، وWindows Server 2025 (مع App Installer)
::: field مستوى الخطر
متوسط — تثبيت عدة برامج بعد موافقة صريحة لكل حزمة (تقدير)
::: field المتطلبات
صلاحيات المسؤول (Administrator)
::: field الخطوات
لا تشغّل مثبتاً جماعياً بصلاحيات Administrator أو بوضع silent دون مراجعة الناشر والمصدر. معرّفات winget والسياسات والأسعار قد تتغير؛ راجع كل حزمة يدوياً.

لا يحتاج عرض امتدادات الملفات أو الملفات المخفية إلى تعديل Registry من سكربت؛ اضبطها من **File Explorer → View → Show**. غيّر إعدادات Sticky Keys من Settings/Accessibility عند الحاجة، ولا تطبق قيمة عامة على حساب كل المستخدمين.
::: field الأمر أو المسار
```powershell
$Apps = @(
    'Google.Chrome',
    'Mozilla.Firefox',
    '7zip.7zip',
    'Microsoft.VisualStudioCode',
    'VideoLAN.VLC',
    'Notepad++.Notepad++',
    'WinDirStat.WinDirStat',
    'voidtools.Everything'
)

foreach ($App in $Apps) {
    Write-Host "راجع الحزمة والناشر: $App"
    winget show --id $App --exact
    $answer = Read-Host 'اكتب Y فقط إذا تحققت من الناشر وتريد التثبيت'
    if ($answer -eq 'Y') {
        winget install --id $App --exact
    }
}
```
::: field النتيجة المتوقعة
لكل حزمة: تفاصيلها من winget show، ثم تثبيتها فقط إذا كتبت Y؛ وتظهر المثبتة في winget list (تقدير)
::: field التراجع
winget uninstall --id <Package.Id> --exact لكل حزمة أزلتها
::: field المصدر
https://learn.microsoft.com/en-us/windows/package-manager/winget/
::: end

::: card
id: p23-5108
title: 23.6. مثال نسخ احتياطي قابل للتحقق (راجع الوجهة أولاً)
origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › 23.6. مثال نسخ احتياطي قابل للتحقق (راجع الوجهة أولاً) › الأسطر 5108–5129
::: field ببساطة
بينسخ ملفاتك لمكان تاني ويتأكد إن النسخة سليمة.
تحتاجه لما تحب نسخة احتياطية تقدر تعتمد عليها فعلاً.
::: field القسم
10. السكربتات الجاهزة
::: field نسخة ويندوز
Windows 10 و11 (PowerShell وrobocopy) (تقدير)
::: field مستوى الخطر
منخفض — نسخ دون حذف؛ المهم أن الوجهة ليست داخل المصدر (تقدير)
::: field المتطلبات
نسخة احتياطية أو نقطة استعادة قبل التنفيذ
::: field الخطوات
⚠️ المثال ينسخ مجلد Documents إلى وسيط/مجلد منفصل. لا يحذف نسخاً قديمة تلقائياً، ولا يُعدّ بديلاً عن نسخة احتياطية غير متصلة أو اختبار استعادة. تأكد من وجود مساحة كافية وأن الوجهة ليست داخل المصدر.

**جدولة النسخ:** أنشئ مهمة بعد اختبار السكربت يدوياً والتأكد من توفر وسيط النسخ. استخدم حساباً محدود الصلاحيات، واحتفظ بسجل التنفيذ. لا تضف حذفاً تلقائياً للاحتفاظ إلا بعد تصميم سياسة نسخ متعددة واختبارها على بيانات تجريبية؛ قد تكون `CreationTime` غير موثوقة بعد النسخ أو النقل.
::: field الأمر أو المسار
```powershell
$Source = Join-Path $env:USERPROFILE 'Documents'
$BackupRoot = 'D:\Backup'
$Destination = Join-Path $BackupRoot (Get-Date -Format 'yyyy-MM-dd_HHmmss')
$LogFile = Join-Path $BackupRoot 'backup_log.txt'

if (-not (Test-Path -LiteralPath $Source -PathType Container)) { throw "Source not found: $Source" }
New-Item -ItemType Directory -Path $Destination -Force | Out-Null

# نسخ البيانات والسمات فقط؛ لا يغيّر ACLs أو مالكية الملفات
robocopy $Source $Destination /E /COPY:DAT /DCOPY:DAT /R:2 /W:3 /XJ /NP /LOG+:$LogFile
$code = $LASTEXITCODE
if ($code -ge 8) { throw "Robocopy reported failure code $code; inspect $LogFile" }
Write-Host "Robocopy completed with status $code. Verify the log and restore a sample before relying on this backup."
```
::: field النتيجة المتوقعة
مجلد نسخة بتاريخ ووقت داخل D:\Backup، وسجل backup_log.txt، ورمز خروج robocopy أقل من 8 (تقدير)
::: field التراجع
لا ينطبق — لا يعدّل المصدر؛ احذف مجلد النسخة إن لم تحتجه
::: field المصدر
https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/robocopy
::: end

::: card
id: p30-5211
title: 30.1. فحص تشخيصي قابل للمراجعة (بديل عن سكربت التحسين الشامل)
origin: الجزء الثلاثون: أتمتة مهام Windows بحذر (Automation Scripts) › 30.1. فحص تشخيصي قابل للمراجعة (بديل عن سكربت التحسين الشامل) › الأسطر 5211–5226
::: field ببساطة
سكربت بيقرا حالة الجهاز ويسجّلها من غير ما يغيّر حاجة.
تحتاجه قبل أي تحسين، عشان يكون عندك صورة واضحة للبداية.
::: field القسم
10. السكربتات الجاهزة
::: field نسخة ويندوز
Windows 10 و11 (تقدير)
::: field مستوى الخطر
منخفض — قراءة فقط بلا تغيير
::: field المتطلبات
صلاحيات المسؤول (Administrator)
::: field الخطوات
🔴 لا توجد وصفة Registry/TCP/خدمات واحدة «آمنة وشاملة» لكل أجهزة Windows. السكربتات التي تغيّر Nagle وTelemetry وPaging وTCP أو تحذف ملفات بصمت قد تسبب آثاراً جانبية، كما أن `-DryRun` الشكلي لا يحاكي جميع الأوامر.

ابدأ بجمع معلومات للقراءة فقط، ثم غيّر إعداداً واحداً عبر واجهة Windows أو أداة الشركة المصنّعة بعد توثيق قيمته السابقة. لا تشغّل السكربت كمسؤول ما لم تتطلبه وظيفة محددة.

سجّل القياس قبل وبعد في نفس الحمل، واحتفظ بخطة تراجع لكل تغيير. لا تنظف ملفات النظام أو TEMP تلقائياً ولا تغيّر إعدادات أمان/شبكة/ذاكرة لمجرد تشغيل «محسّن» عام.
::: field الأمر أو المسار
```powershell
# معلومات أساسية للقراءة فقط
Get-ComputerInfo | Select-Object WindowsProductName, WindowsVersion, OsBuildNumber
Get-CimInstance Win32_Processor | Select-Object Name, NumberOfCores, NumberOfLogicalProcessors
Get-PhysicalDisk | Select-Object FriendlyName, MediaType, BusType, HealthStatus
Get-NetAdapter | Select-Object Name, Status, LinkSpeed, InterfaceDescription
Get-Service | Where-Object {$_.StartType -eq 'Disabled'} | Select-Object Name, Status
```
::: field النتيجة المتوقعة
جدول بمعلومات Windows والمعالج والأقراص والمحولات والخدمات المعطّلة، يُسجَّل كخط أساس (تقدير)
::: field التراجع
لا ينطبق — قراءة فقط
::: field المصدر
https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-service
::: end

::: card
id: p30-5242
title: 30.3. جدولة مهمة موثوقة بعد مراجعتها
origin: الجزء الثلاثون: أتمتة مهام Windows بحذر (Automation Scripts) › 30.3. جدولة مهمة موثوقة بعد مراجعتها › الأسطر 5242–5256
::: field ببساطة
بيسجّل مهمة تلقائية بعد ما تراجع الأمر اللي هيتنفّذ.
تحتاجه لما تحب حاجة تتعمل كل فترة من غير ما تفتكرها.
::: field القسم
10. السكربتات الجاهزة
::: field نسخة ويندوز
Windows 10 و11 (وحدة ScheduledTasks) (تقدير)
::: field مستوى الخطر
منخفض — قراءة فقط بلا تغيير
::: field المتطلبات
PowerShell؛ إنشاء مهمة في مجلد المهام الجذر يحتاج مسؤول، وتسجيلها لحساب المستخدم الحالي يكفي لمهمة بسيطة (تقدير)
::: field الخطوات
الجدولة لا تجعل التنظيف أوامر آمنة تلقائياً. اختبر المهمة يدوياً بحساب مستخدم محدود، وتجنب التشغيل المخفي بصلاحيات مرتفعة أو حذف ملفات بصورة عمياء. للنسخ الاحتياطي، تحقق من النتيجة ورمز خروج Robocopy وسجل الأخطاء قبل أي سياسة احتفاظ/حذف.

مثال لإنشاء إجراء بسيط غير مدمّر يكتب طابعاً زمنياً في مجلد المستخدم:

راجع المهمة في Task Scheduler واحذفها بعد الاختبار إذا لم تعد تحتاجها. لا تستخدم `-RunLevel Highest` إلا عند ضرورة موثقة.
::: field الأمر أو المسار
```powershell
$action = New-ScheduledTaskAction -Execute "PowerShell.exe" `
    -Argument '-NoProfile -Command "Get-Date | Out-File $env:USERPROFILE\scheduled-task-check.txt -Append"'
$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Sunday -At "3:00AM"
Register-ScheduledTask -TaskName "UserScheduledTaskCheck" `
    -Action $action -Trigger $trigger -Description "اختبار جدولة غير مدمّر للمستخدم الحالي"
```
::: field النتيجة المتوقعة
مهمة باسم UserScheduledTaskCheck تظهر في Task Scheduler وتكتب سطراً بالتاريخ في scheduled-task-check.txt كل أحد 3:00 صباحاً (تقدير)
::: field التراجع
Unregister-ScheduledTask -TaskName "UserScheduledTaskCheck" لحذف المهمة
::: field المصدر
https://learn.microsoft.com/en-us/powershell/module/scheduledtasks/register-scheduledtask
::: end

