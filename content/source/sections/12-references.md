<!-- typed-section: 12-references -->
<!-- book-chapter:p24 -->
### الجزء الرابع والعشرون: جدول الصيانة الدورية وخريطة القرار

> 🟢 **المستوى:** جميع المستويات
> **متطلب سابق:** أي جزء سابق

#### 24.1. خريطة القرار — من أين تبدأ؟

> 💡 **كيفية الاستخدام:** حدد هدفك الأساسي، ثم اتبع المسار المُقترح بالترتيب. لا تحتاج لتطبيق كل الأجزاء في المسار — أوقف عند الجزء الذي يحقق هدفك.

<!-- entry: p24|1|1 lines: 688-700 origin: الجزء الرابع والعشرون: جدول الصيانة الدورية وخريطة القرار › 24.1. خريطة القرار — من أين تبدأ؟ › الأسطر 688–700 -->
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

<!-- entry: p24|1|2 lines: 702-714 origin: الجزء الرابع والعشرون: جدول الصيانة الدورية وخريطة القرار › 24.1. خريطة القرار — من أين تبدأ؟ › الأسطر 702–714 -->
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

<!-- entry: p24|1|3 lines: 716-728 origin: الجزء الرابع والعشرون: جدول الصيانة الدورية وخريطة القرار › 24.1. خريطة القرار — من أين تبدأ؟ › الأسطر 716–728 -->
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

<!-- entry: p24|1|4 lines: 730-748 origin: الجزء الرابع والعشرون: جدول الصيانة الدورية وخريطة القرار › 24.1. خريطة القرار — من أين تبدأ؟ › الأسطر 730–748 -->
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

<!-- entry: p24|1|5 lines: 750-760 origin: الجزء الرابع والعشرون: جدول الصيانة الدورية وخريطة القرار › 24.1. خريطة القرار — من أين تبدأ؟ › الأسطر 750–760 -->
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

<!-- entry: p24|1|6 lines: 762-781 origin: الجزء الرابع والعشرون: جدول الصيانة الدورية وخريطة القرار › 24.1. خريطة القرار — من أين تبدأ؟ › الأسطر 762–781 -->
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

<!-- entry: p24|2|0 lines: 783-797 origin: الجزء الرابع والعشرون: جدول الصيانة الدورية وخريطة القرار › 24.2. جدول الصيانة الدورية › الأسطر 783–797 -->
#### 24.2. جدول الصيانة الدورية

| التكرار | المهمة | الأداة/الأمر | المرجع |
|---------|--------|-------------|--------|
| **أسبوعياً** | مراجعة تحديث Windows والبرامج | افتح Windows Update وراجع قائمة `winget upgrade` قبل تحديث التطبيقات | الجزء 23 |
| **أسبوعياً/حسب الحاجة** | مراجعة مساحة التخزين والملفات المؤقتة | Settings → System → Storage؛ راجع العناصر قبل الإزالة | الجزء 23 |
| **عند ظهور عطل** | فحص ملفات النظام | DISM/SFC عند الحاجة وباتباع الفصل 12؛ لا يلزم تشغيله شهرياً كروتين | الجزء 12 |
| **عند توفر تحديث مناسب** | تحديث Windows/التعريفات | Windows Update أو صفحة دعم الشركة لطراز الجهاز | الجزء 11 |
| **حسب تنبيه الصحة/الاشتباه** | فحص صحة القرص | SMART/Storage Reliability من الشركة أو Windows؛ CrystalDiskMark يقيس الأداء لا الصحة | الجزء 22 |
| **دورياً وفق سياسة النسخ** | نسخ احتياطي للبيانات واختبار استعادتها | وسيط منفصل/غير متصل؛ تصدير التعريفات ليس نسخة بيانات | الجزء 23 |
| **عند مشكلة بدء/استقرار** | مراجعة تطبيقات بدء التشغيل/الخدمات | Task Manager أو Autoruns؛ لا تعطل إدخالات غير معروفة عشوائياً | الجزء 2 |
| **عند وجود مشكلة أداء** | فحص الأداء | اجمع خط أساس وأعد اختبار السيناريو؛ لا حاجة لسكربت تنظيف دوري | الجزء 23 |
| **بعد تعديل Firewall/بمراجعة دورية** | تدقيق القواعد | اعرض القواعد وصدّر نسخة عند الحاجة؛ لا تغيّر السياسة الافتراضية بلا خطة | الجزء 18 |
| **عند التشخيص/وفق سياسة المؤسسة** | مراجعة Event Viewer | احفظ/صدّر السجل المطلوب؛ لا تمسح System log كصيانة دورية | الجزء 19 |


<!-- book-chapter:appE -->
### الملحق هـ: المراجع والمصادر

<!-- entry: appE|1|0 lines: 7485-7541 origin: الملحق هـ: المراجع والمصادر › وثائق Microsoft الرسمية › الأسطر 7485–7541 -->
#### وثائق Microsoft الرسمية

> الروابط مراجع لا تعني أن كل خطوة تنطبق على كل إصدار. تحقق من صفحة المنتج/الإصدار وتاريخ تحديث الوثيقة قبل التنفيذ؛ تم تحديث هذه القائمة تحريرياً في ديسمبر 2026.


| الموضوع | الرابط |
|---------|--------|
| Windows Boot Process | https://learn.microsoft.com/en-us/windows/client-management/advanced-troubleshooting-boot-problems |
| Fast Startup | https://learn.microsoft.com/en-us/windows/win32/power/system-power-states |
| File Permissions | https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/access-control |
| Sysinternals | https://learn.microsoft.com/en-us/sysinternals/ |
| WMIC Deprecation | https://learn.microsoft.com/en-us/windows/win32/wmisdk/wmic |
| Cipher | https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cipher |
| Icacls | https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls |
| Netsh | https://learn.microsoft.com/en-us/windows-server/networking/technologies/netsh/netsh |
| Execution Policy | https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/set-executionpolicy |
| Export-WindowsDriver | https://learn.microsoft.com/en-us/powershell/module/dism/export-windowsdriver |
| Set-MpPreference | https://learn.microsoft.com/en-us/powershell/module/defender/set-mppreference |
| Powercfg | https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options |
| Core Parking | https://learn.microsoft.com/en-us/windows-server/administration/performance-tuning/hardware/power/power-performance-tuning |
| MSI | https://learn.microsoft.com/en-us/windows-hardware/drivers/kernel/introduction-to-message-signaled-interrupts |
| Memory Compression | https://learn.microsoft.com/en-us/shows/seth-juarez/memory-compression-in-windows-10-rtm |
| Windows 11 Requirements | https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements |
| Group Policy | https://learn.microsoft.com/en-us/windows/client-management/understanding-admx-backed-policies |
| Diagnostic Data | https://learn.microsoft.com/en-us/windows/privacy/configure-windows-diagnostic-data-in-your-organization |
| Netsh TCP | https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netsh-interface |
| DNS Client | https://learn.microsoft.com/en-us/windows/security/operating-system-security/network-security/dns-security |
| ASR Rules | https://learn.microsoft.com/en-us/microsoft-365/security/defender-endpoint/attack-surface-reduction-rules-reference |
| BitLocker | https://learn.microsoft.com/en-us/windows/security/information-protection/bitlocker/bitlocker-overview |
| AppLocker | https://learn.microsoft.com/en-us/windows/security/threat-protection/windows-defender-application-control/applocker/applocker-overview |
| Credential Guard | https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/credential-guard-how-it-works |
| SMBv1 | https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3 |
| Driver Signing | https://learn.microsoft.com/en-us/windows-hardware/drivers/install/the-testsigning-boot-configuration-option |
| DISM Export-Driver | https://learn.microsoft.com/en-us/powershell/module/dism/export-windowsdriver |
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
| Windows Update Troubleshooter | https://support.microsoft.com/en-us/windows/experience/windows-update-troubleshooter |
| DISM | https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/repair-a-windows-image |
| Activation | https://support.microsoft.com/en-us/windows/activation/activate-windows |
| Windows keyboard shortcuts | https://support.microsoft.com/en-us/windows/keyboard-shortcuts-in-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec | راجع توافر الاختصارات حسب إصدار Windows |
| Microsoft Edge keyboard shortcuts | https://support.microsoft.com/en-us/edge/keyboard-shortcuts-in-microsoft-edge | راجع إصدار المتصفح |
| Performance Tuning | https://learn.microsoft.com/en-us/windows-hardware/test/weg/ |
| GPU Scheduling | https://devblogs.microsoft.com/directx/hardware-accelerated-gpu-scheduling/ |
| Pagefile | https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/how-to-determine-the-appropriate-page-file-size-for-64-bit-versions-of-windows |
| AppxPackage | https://learn.microsoft.com/en-us/powershell/module/appx/remove-appxpackage |
| CLSID Key | https://learn.microsoft.com/en-us/windows/win32/com/clsid-key-hklm |

<!-- entry: appE|2|0 lines: 7543-7551 origin: الملحق هـ: المراجع والمصادر › مصادر إضافية › الأسطر 7543–7551 -->
#### مصادر إضافية

| المصدر | الوصف |
|--------|-------|
| NTLite Documentation | https://www.ntlite.com/ |
| Microsoft Support - PC Performance | https://support.microsoft.com/en-us/windows/experience/performance-optimization/tips-to-improve-pc-performance-in-windows |

**نهاية الملحق هـ**


