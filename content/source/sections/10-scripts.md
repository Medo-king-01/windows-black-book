<!-- typed-section: 10-scripts -->
<!-- entry: intro|6|2 lines: 309-318 origin: الجزء التمهيدي: إعدادات Windows المدمجة — التحسين المتوازن والآمن › ت.6. تحسينات متقدمة (Advanced Tweaks) › الأسطر 309–318 -->
##### ب. إزالة برامج التضخم المدمجة (Debloat) عبر PowerShell

> 🟡 **مستوى الأمان:** متقدم.
> **الآلية:** يأتي النظام محملاً بتطبيقات مسبقة التثبيت؛ ويمكن لأوامر PowerShell في المثال إزالة بعض الحزم من حساب المستخدم الحالي. تختلف النتيجة بحسب الحزمة، ولا يعني ذلك إزالة كل مكونات التطبيق من النظام.

> 🔴 **تحذير:** إزالة حزم نظام معينة (مثل Xbox Game Bar) قد تؤثر على تجربة الألعاب إذا كنت تعتمد عليها.

**المسار الأقل مخاطرة:** Settings → Apps → Installed apps → اختر التطبيق → Uninstall إذا كان الخيار متاحاً. راجع التطبيق والمستخدمين الذين يعتمدون عليه، واحتفظ بإمكانية إعادة تثبيته من Microsoft Store أو مصدر الشركة الرسمي. تجنب أوامر إزالة حزم جماعية أو تشغيل PowerShell كمسؤول لمجرد «debloat»؛ بعض الحزم مكونات مشتركة أو قد تعود مع تحديثات.
> 📚 **مرجع:** [Microsoft - AppxPackage](https://learn.microsoft.com/en-us/powershell/module/appx/remove-appxpackage)
> 📚 **للتعمق:** راجع [الفصل 5](#/c/p5) لإدارة الذاكرة والأداء، و[الفصل 8](#/c/p8) للخدمات، و[الفصل 16](#/c/p16) لتفاصيل SSD وإدارة الأقراص؛ هذا القسم لا يغني عن مراجعة التحذيرات الخاصة بكل تعديل.

<!-- book-chapter:p23 -->
### الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة

> 🟡 **المستوى:** متوسط → متقدم
> **متطلب سابق:** الجزء الثاني والعشرون
> **ملاحظة:** تم توحيد الأوامر المتكررة من الأجزاء السابقة هنا لتجنب التكرار.

<!-- entry: p23|1|0 lines: 5031-5039 origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › 23.1. مراجعة تحديثات البرامج عبر winget › الأسطر 5031–5039 -->
#### 23.1. مراجعة تحديثات البرامج عبر winget

اعرض التحديثات أولاً، وراجع اسم الناشر والإصدار والمصدر قبل تثبيت أي تحديث. لا تستخدم `--include-unknown` أو `--silent` كخيار جماعي؛ بعض التطبيقات خارج winget أو تستخدم قنوات تحديث خاصة.

```powershell
winget upgrade
# بعد المراجعة، حدّث تطبيقاً محدداً باستخدام معرّفه الدقيق:
# winget upgrade --id <Package.Id> --exact
```

<!-- entry: p23|2|0 lines: 5041-5044 origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › 23.2. تنظيف Windows — استخدم الأدوات المدمجة › الأسطر 5041–5044 -->
#### 23.2. تنظيف Windows — استخدم الأدوات المدمجة

لا تشغّل سكربتاً جماعياً يحذف `%TEMP%` أو `C:\Windows\Temp` أو Prefetch. الملفات المؤقتة قد تكون قيد الاستخدام، وحذف Prefetch لا يحسن الأداء، و`wsreset` و`ipconfig /flushdns` لا يحرران مساحة قرص بصورة عامة.

لاستعادة مساحة، راجع **Settings → System → Storage → Temporary files** بعناية أو استخدم Storage Sense بعد مراجعة الفئات المحددة. لا تحدد Downloads أو Recycle Bin إلا إذا كنت تقصد حذف محتواها. لمسح DNS cache عند تشخيص مشكلة اسم نطاق فقط، استخدم `ipconfig /flushdns` منفرداً.
<!-- entry: p23|3|0 lines: 5046-5056 origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › 23.3. سكربت نسخ التعريفات › الأسطر 5046–5056 -->
#### 23.3. سكربت نسخ التعريفات

```powershell
#Requires -RunAsAdministrator
$Destination = "D:\DriversBackup_$(Get-Date -Format 'yyyyMMdd')"
New-Item -ItemType Directory -Path $Destination -Force
Export-WindowsDriver -Online -Destination $Destination
Write-Host "تم النسخ إلى: $Destination" -ForegroundColor Green
```

> 💡 **ملاحظة:** هذا السكربت يوحد الأوامر من الجزء 4.2 والجزء 11.3 في مكان واحد.

<!-- entry: p23|4|0 lines: 5058-5078 origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › 23.4. جمع مؤشرات تشخيصية للقراءة فقط › الأسطر 5058–5078 -->
#### 23.4. جمع مؤشرات تشخيصية للقراءة فقط

> ملاحظة: `sfc /verifyonly` يفحص ولا يصلح. بعض مؤشرات الأقراص أو الحرارة قد لا يدعمها الجهاز؛ النتائج الفارغة ليست وحدها دليلاً على العطل.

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

إذا أظهر الفحص مشكلة، احفظ النتائج وارجع إلى خطوات التشخيص المناسبة؛ لا تعتبر حالة HealthStatus وحدها ضماناً لسلامة القرص ولا تشغّل إصلاحات عميقة تلقائياً.

<!-- entry: p23|5|0 lines: 5080-5106 origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › 23.5. تثبيت البرامج بموافقة صريحة › الأسطر 5080–5106 -->
#### 23.5. تثبيت البرامج بموافقة صريحة

> لا تشغّل مثبتاً جماعياً بصلاحيات Administrator أو بوضع silent دون مراجعة الناشر والمصدر. معرّفات winget والسياسات والأسعار قد تتغير؛ راجع كل حزمة يدوياً.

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

لا يحتاج عرض امتدادات الملفات أو الملفات المخفية إلى تعديل Registry من سكربت؛ اضبطها من **File Explorer → View → Show**. غيّر إعدادات Sticky Keys من Settings/Accessibility عند الحاجة، ولا تطبق قيمة عامة على حساب كل المستخدمين.

<!-- entry: p23|6|0 lines: 5108-5129 origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › 23.6. مثال نسخ احتياطي قابل للتحقق (راجع الوجهة أولاً) › الأسطر 5108–5129 -->
#### 23.6. مثال نسخ احتياطي قابل للتحقق (راجع الوجهة أولاً)

> ⚠️ المثال ينسخ مجلد Documents إلى وسيط/مجلد منفصل. لا يحذف نسخاً قديمة تلقائياً، ولا يُعدّ بديلاً عن نسخة احتياطية غير متصلة أو اختبار استعادة. تأكد من وجود مساحة كافية وأن الوجهة ليست داخل المصدر.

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

**جدولة النسخ:** أنشئ مهمة بعد اختبار السكربت يدوياً والتأكد من توفر وسيط النسخ. استخدم حساباً محدود الصلاحيات، واحتفظ بسجل التنفيذ. لا تضف حذفاً تلقائياً للاحتفاظ إلا بعد تصميم سياسة نسخ متعددة واختبارها على بيانات تجريبية؛ قد تكون `CreationTime` غير موثوقة بعد النسخ أو النقل.


<!-- book-chapter:p30 -->
### الجزء الثلاثون: أتمتة مهام Windows بحذر (Automation Scripts)

> 🟡 **المستوى:** متوسط → متقدم
> **متطلب سابق:** الجزء الرابع (PowerShell)
> **تحذير ما قبل التنفيذ:** [ ] راجعت كل أمر ومساراته | [ ] لدي نسخة احتياطية منفصلة عند لمس بيانات مهمة

> 💡 **الهدف:** أمثلة تشخيصية وجدولة محدودة الصلاحيات. لا توجد «محسّنات آمنة شاملة» أو Rollback عام يعيد كل إعداد إلى قيمة المصنع.

<!-- entry: p30|1|0 lines: 5211-5226 origin: الجزء الثلاثون: أتمتة مهام Windows بحذر (Automation Scripts) › 30.1. فحص تشخيصي قابل للمراجعة (بديل عن سكربت التحسين الشامل) › الأسطر 5211–5226 -->
#### 30.1. فحص تشخيصي قابل للمراجعة (بديل عن سكربت التحسين الشامل)

> 🔴 لا توجد وصفة Registry/TCP/خدمات واحدة «آمنة وشاملة» لكل أجهزة Windows. السكربتات التي تغيّر Nagle وTelemetry وPaging وTCP أو تحذف ملفات بصمت قد تسبب آثاراً جانبية، كما أن `-DryRun` الشكلي لا يحاكي جميع الأوامر.

ابدأ بجمع معلومات للقراءة فقط، ثم غيّر إعداداً واحداً عبر واجهة Windows أو أداة الشركة المصنّعة بعد توثيق قيمته السابقة. لا تشغّل السكربت كمسؤول ما لم تتطلبه وظيفة محددة.

```powershell
# معلومات أساسية للقراءة فقط
Get-ComputerInfo | Select-Object WindowsProductName, WindowsVersion, OsBuildNumber
Get-CimInstance Win32_Processor | Select-Object Name, NumberOfCores, NumberOfLogicalProcessors
Get-PhysicalDisk | Select-Object FriendlyName, MediaType, BusType, HealthStatus
Get-NetAdapter | Select-Object Name, Status, LinkSpeed, InterfaceDescription
Get-Service | Where-Object {$_.StartType -eq 'Disabled'} | Select-Object Name, Status
```

سجّل القياس قبل وبعد في نفس الحمل، واحتفظ بخطة تراجع لكل تغيير. لا تنظف ملفات النظام أو TEMP تلقائياً ولا تغيّر إعدادات أمان/شبكة/ذاكرة لمجرد تشغيل «محسّن» عام.

<!-- entry: p30|3|0 lines: 5242-5256 origin: الجزء الثلاثون: أتمتة مهام Windows بحذر (Automation Scripts) › 30.3. جدولة مهمة موثوقة بعد مراجعتها › الأسطر 5242–5256 -->
#### 30.3. جدولة مهمة موثوقة بعد مراجعتها

الجدولة لا تجعل التنظيف أوامر آمنة تلقائياً. اختبر المهمة يدوياً بحساب مستخدم محدود، وتجنب التشغيل المخفي بصلاحيات مرتفعة أو حذف ملفات بصورة عمياء. للنسخ الاحتياطي، تحقق من النتيجة ورمز خروج Robocopy وسجل الأخطاء قبل أي سياسة احتفاظ/حذف.

مثال لإنشاء إجراء بسيط غير مدمّر يكتب طابعاً زمنياً في مجلد المستخدم:

```powershell
$action = New-ScheduledTaskAction -Execute "PowerShell.exe" `
    -Argument '-NoProfile -Command "Get-Date | Out-File $env:USERPROFILE\scheduled-task-check.txt -Append"'
$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Sunday -At "3:00AM"
Register-ScheduledTask -TaskName "UserScheduledTaskCheck" `
    -Action $action -Trigger $trigger -Description "اختبار جدولة غير مدمّر للمستخدم الحالي"
```

راجع المهمة في Task Scheduler واحذفها بعد الاختبار إذا لم تعد تحتاجها. لا تستخدم `-RunLevel Highest` إلا عند ضرورة موثقة.

