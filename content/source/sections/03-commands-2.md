<!-- typed-section: 03-commands-2 -->
<!-- entry: p16|10|9 lines: 2696-2716 origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2696–2716 -->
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

<!-- entry: p16|10|10 lines: 2718-2736 origin: الجزء السادس عشر: إدارة الأقراص المتقدمة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2718–2736 -->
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

<!-- entry: p28|5|0 lines: 2816-2834 origin: الجزء الثامن والعشرون: إدارة الحرارة والطاقة (Thermal & Power Management) › 28.5. أوامر تشخيص الطاقة — قراءة أولاً › الأسطر 2816–2834 -->
#### 28.5. أوامر تشخيص الطاقة — قراءة أولاً

الأوامر التالية تقرأ حالة الطاقة أو سجلات الاستيقاظ. لا تستخدم تعطيل جهاز إيقاظ إلا إذا حددت الجهاز المقصود وعرفت أثره؛ قد يمنع ذلك لوحة المفاتيح أو الشبكة من إيقاظ الجهاز.

```cmd
powercfg /devicequery wake_armed
powercfg /lastwake
```

للتقارير، احفظ المخرجات في مجلد خاص بك، ولا تشارك تقارير الطاقة/النظام علناً إذا تضمنت أسماء أجهزة أو مستخدمين.

قد تعرض بعض الأجهزة حساس ACPI حرارياً، لكن قراءة WMI قد تكون غير مدعومة أو لا تمثل حرارة CPU/GPU الفعلية:

```powershell
Get-CimInstance -Namespace root/wmi -ClassName MSAcpi_ThermalZoneTemperature -ErrorAction SilentlyContinue |
  Select-Object InstanceName,@{Name='Celsius';Expression={[math]::Round($_.CurrentTemperature / 10 - 273.15, 1)}}
```

إذا لم تظهر نتيجة أو خالفت أداة الشركة، فلا تستنتج عطلاً من ذلك؛ اعتمد حساساً موثقاً للطراز.

#### أوامر CLI إضافية مُدمجة من الموسوعة

<!-- entry: p28|6|1 lines: 2838-2852 origin: الجزء الثامن والعشرون: إدارة الحرارة والطاقة (Thermal & Power Management) › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2838–2852 -->
##### powercfg /devicequery — أجهزة إيقاظ النظام

> **الفئة:** Windows Power Management · **البيئة:** CMD · **النوع:** تشخيص/قراءة فقط · **الخطورة:** منخفضة · **الصلاحيات:** عادةً لا تحتاج Administrator

يعرض الأجهزة المسموح لها بطلب إيقاظ الكمبيوتر. لا يثبت وحده أي جهاز أنه سبب الاستيقاظ.

**الأمر:**
```cmd
powercfg /devicequery wake_armed
powercfg /lastwake
```

- **طريقة الاستخدام:** قارن وقت الاستيقاظ وسجل Windows مع الأجهزة الظاهرة. لا تعطل جهازاً قبل معرفة وظيفته.
- **التراجع:** إذا غيّرت إذن جهاز بعينه، أعد الإذن من Device Manager/Power Management أو استخدم `powercfg /deviceenablewake "اسم الجهاز"` بعد التحقق من الاسم.
- **المرجع:** [Microsoft — Powercfg command-line options](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options)

<!-- entry: p28|6|2 lines: 2854-2871 origin: الجزء الثامن والعشرون: إدارة الحرارة والطاقة (Thermal & Power Management) › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 2854–2871 -->
##### MSAcpi_ThermalZoneTemperature — حساس ACPI اختياري

> **الفئة:** System Diagnostics · **البيئة:** PowerShell · **النوع:** قراءة فقط · **الخطورة:** منخفضة · **الصلاحيات:** قد تختلف حسب العتاد

بعض الأجهزة تعرض منطقة حرارية ACPI عبر WMI؛ قد لا تمثل قراءة CPU/GPU أو لا تكون مدعومة.

**الأمر:**
```powershell
Get-CimInstance -Namespace root/wmi -ClassName MSAcpi_ThermalZoneTemperature -ErrorAction SilentlyContinue |
  Select-Object InstanceName,@{Name='Celsius';Expression={[math]::Round($_.CurrentTemperature / 10 - 273.15, 1)}}
```

- **طريقة الاستخدام:** تحقق من القراءة بأداة الشركة المصنّعة؛ لا تتخذ قرار صيانة استناداً إلى هذا الحساس وحده.
- **التراجع:** لا ينطبق؛ الأمر للقراءة فقط.
- **المرجع:** [Microsoft — Get-CimInstance](https://learn.microsoft.com/en-us/powershell/module/cimcmdlets/get-ciminstance)

> 📚 **مراجع:** دليل الصيانة وحدود الحرارة المنشورة من مُصنّع جهازك/معالجك/بطاقتك؛ [Microsoft — Powercfg command-line options](https://learn.microsoft.com/windows-hardware/design/device-experiences/powercfg-command-line-options).


## الجزء الرابع — الشبكات والاتصال <!-- book-group:network -->

> TCP/IP وDNS وتحسين اتصال الألعاب


<!-- book-chapter:p9 -->
### الجزء التاسع: تحسين الشبكات

> 🟡 **المستوى:** متقدم
> **متطلب سابق:** الجزء الثامن
> **تحذير ما قبل التنفيذ:** [ ] أخذت نسخة من إعدادات الشبكة الحالية | [ ] يمكنني الوصول للجهاز بدون شبكة إذا فشل التعديل

> 💡 **ملاحظة:** إعدادات DNS الأساسية وبرامج مشاركة الشبكة تم نقلها إلى الجزء 7. هذا الجزء يركز على التحسينات المتقدمة (TCP/IP، كرت الشبكة، Firewall).

<!-- entry: p9|1|0 lines: 2936-2971 origin: الجزء التاسع: تحسين الشبكات › 9.1. إعدادات TCP/IP — ابدأ بالقيم الافتراضية › الأسطر 2936–2971 -->
#### 9.1. إعدادات TCP/IP — ابدأ بالقيم الافتراضية

> ⚠️ تغيّر أوامر `netsh` إعدادات الشبكة على مستوى النظام وقد تؤثر في كل الاتصالات. احتفظ بمخرجات `netsh int tcp show global` قبل التعديل، وغيّر خياراً واحداً في كل مرة. القيم الافتراضية ليست بطيئة تلقائياً، ولا تضمن هذه التغييرات خفض Ping الألعاب.

> 🟡 **شغّل CMD كمسؤول عند الحاجة فقط**

**ضبط Window Auto-Tuning:**
```cmd
netsh int tcp set global autotuninglevel=normal
```
> 💡 اترك `normal` عادةً؛ لا تستخدم `experimental` لمجرد سرعة الاشتراك. اختبره فقط إذا كانت هناك مشكلة موثقة في نافذة TCP، ثم أعد القيمة الأصلية إذا لم يتحسن الأداء أو ظهر خلل.

**تفعيل RSS (Receive Side Scaling):**
```cmd
netsh int tcp set global rss=enabled
```

> 📌 RSS/RSC ميزتان يعتمدان على دعم بطاقة الشبكة والتعريف؛ تحقق من الحالة الحالية ولا تغيّرهما لمجرد أن الاستخدام ألعاب.

**تعطيل RSC (اختبار تشخيصي فقط عند مشكلة قابلة للتكرار):**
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

لا توجد خوارزمية تضمن خفض Ping لكل الألعاب؛ قارن الإعداد الحالي بالبديل على الخادم والمسار نفسيهما.

> 📚 **مرجع:** [Microsoft - Netsh TCP](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netsh-interface)

<!-- entry: p9|7|0 lines: 3064-3077 origin: الجزء التاسع: تحسين الشبكات › 9.7. فحص إعدادات TCP — تجنّب وصفات Registry القديمة › الأسطر 3064–3077 -->
#### 9.7. فحص إعدادات TCP — تجنّب وصفات Registry القديمة

لا توجد حزمة `netsh` واحدة ترفع أداء كل الشبكات. ابدأ بفحص القيم الحالية فقط:

```cmd
netsh interface tcp show global
netsh interface tcp show heuristics
```

اترك الإعدادات الافتراضية غالباً، ولا تغيّر RSS أو Auto-Tuning أو RSC إلا عند تشخيص مشكلة محددة وبعد الرجوع إلى توثيق تعريف بطاقة الشبكة. أوامر TCP Chimney القديمة مهجورة وقد تضر الأداء؛ وDCA/NetDMA غير مدعومة في إصدارات Windows الحديثة. لا تنفذ وصفات قديمة تجمع هذه الخيارات.

> ⚠️ **التراجع:** `netsh int tcp reset` يعيد إعدادات TCP الواسعة إلى قيم افتراضية، وليس تراجعاً دقيقاً عن تغيير واحد. سجّل الحالة السابقة، ثم أعد كل خيار غيّرته إلى قيمته الأصلية.
>
> 📚 **مراجع:** [Microsoft — Network Adapter Performance Tuning](https://learn.microsoft.com/en-us/windows-server/networking/technologies/network-subsystem/net-sub-performance-tuning-nics)؛ [Microsoft — Netsh Interface TCP](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netsh-interface).

#### أوامر CLI إضافية مُدمجة من الموسوعة



<!-- entry: p9|9|1 lines: 3114-3134 origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3114–3134 -->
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

<!-- entry: p9|9|2 lines: 3136-3157 origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3136–3157 -->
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

<!-- entry: p9|9|3 lines: 3159-3179 origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3159–3179 -->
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

<!-- entry: p9|9|4 lines: 3181-3202 origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3181–3202 -->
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

<!-- entry: p9|9|5 lines: 3204-3224 origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3204–3224 -->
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

<!-- entry: p9|9|6 lines: 3226-3248 origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3226–3248 -->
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

<!-- entry: p9|9|7 lines: 3250-3271 origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3250–3271 -->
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

<!-- entry: p9|9|9 lines: 3295-3315 origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3295–3315 -->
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

<!-- entry: p9|9|11 lines: 3339-3359 origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3339–3359 -->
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

<!-- entry: p9|9|12 lines: 3361-3384 origin: الجزء التاسع: تحسين الشبكات › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3361–3384 -->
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


<!-- entry: p27|2|0 lines: 3404-3414 origin: الجزء السابع والعشرون: تحسين الشبكة للألعاب (Gaming Network Optimization) › 27.2. فحص إعدادات TCP دون وصفات Buffer ثابتة › الأسطر 3404–3414 -->
#### 27.2. فحص إعدادات TCP دون وصفات Buffer ثابتة

> 🟡 **مستوى الأمان:** تشخيص قراءة فقط.
> أحجام AFD وTCP لا تُحسّن الكمون تلقائياً بمجرد رفعها؛ يضبط Windows النوافذ والميزات بحسب التعريف والاتصال. قيم Registry الثابتة وخوارزميات الازدحام قد تكون غير مدعومة أو غير مناسبة لخطتك.

```powershell
netsh interface tcp show global
Get-NetTCPSetting | Format-List *
```

اترك القيم المعتادة ما لم يحدد قياس أو توثيق مورد الشبكة سبباً لتغيير محدد. تجنب `Set-ItemProperty` على مفاتيح AFD العامة، ولا تطبق إعدادات ECN/RSS/CTCP/Timestamps كحزمة للألعاب. انظر [الفصل 9.1](#/c/p9) لفحص TCP، وسجل الحالة السابقة قبل أي تغيير.

<!-- entry: p10|5|0 lines: 3505-3511 origin: الجزء العاشر: الأمن المتقدم › 10.5. تدقيق SMBv1 وNetBIOS › الأسطر 3505–3511 -->
#### 10.5. تدقيق SMBv1 وNetBIOS

SMBv1 بروتوكول قديم عالي المخاطر؛ تحقق أولاً مما إذا كان مفعلاً أو مطلوباً لجهاز/تطبيق قديم، ثم أزله ضمن تغيير مخطط وبعد التأكد من توافق العملاء والخوادم. لا تشغّل أمر إزالة لمجرد وجوده في دليل عام؛ الخيارات تختلف حسب إصدار Windows.

بالنسبة إلى NetBIOS over TCP/IP، لا تعطلها عموماً على كل محولات الشبكة. افحص الاعتماد على اكتشاف/تسمية الأجهزة القديمة وسياسة الشبكة أولاً، وغيّر إعداد المحول المتأثر فقط بتوجيه مسؤول الشبكة.

> 📚 **مرجع:** [Microsoft — Detect, enable, and disable SMBv1, SMBv2, and SMBv3](https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3)

#### أوامر CLI إضافية مُدمجة من الموسوعة



<!-- entry: p10|7|1 lines: 3527-3548 origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3527–3548 -->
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

<!-- entry: p10|7|2 lines: 3550-3571 origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3550–3571 -->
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

<!-- entry: p10|7|3 lines: 3573-3593 origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3573–3593 -->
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

<!-- entry: p10|7|4 lines: 3595-3615 origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3595–3615 -->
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

<!-- entry: p10|7|5 lines: 3617-3638 origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3617–3638 -->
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
- **المرجع:** <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands>

<!-- entry: p10|7|6 lines: 3640-3661 origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3640–3661 -->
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

<!-- entry: p10|7|7 lines: 3663-3683 origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3663–3683 -->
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

<!-- entry: p10|7|8 lines: 3685-3705 origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3685–3705 -->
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

<!-- entry: p10|7|9 lines: 3707-3727 origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3707–3727 -->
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

<!-- entry: p10|7|11 lines: 3751-3771 origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3751–3771 -->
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
- **المرجع:** <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands>

<!-- entry: p10|7|12 lines: 3773-3791 origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3773–3791 -->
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

<!-- entry: p10|7|14 lines: 3815-3836 origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3815–3836 -->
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

<!-- entry: p10|7|15 lines: 3838-3858 origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3838–3858 -->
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

<!-- entry: p10|7|16 lines: 3860-3878 origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3860–3878 -->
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

<!-- entry: p10|7|17 lines: 3880-3900 origin: الجزء العاشر: الأمن المتقدم › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 3880–3900 -->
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

<!-- book-chapter:p18 -->
### الجزء الثامن عشر: Windows Firewall المتقدم

> 🟡 **المستوى:** متقدم
> **متطلب سابق:** الجزء السابع عشر
> **تحذير ما قبل التنفيذ:** [ ] أخذت نسخة من قواعد Firewall الحالية | [ ] يمكنني الوصول للجهاز بدون شبكة

<!-- entry: p18|1|0 lines: 3932-3962 origin: الجزء الثامن عشر: Windows Firewall المتقدم › 18.1. فتح وإغلاق المنافذ عبر PowerShell › الأسطر 3932–3962 -->
#### 18.1. فتح وإغلاق المنافذ عبر PowerShell

**مثال محدود للسماح بمنفذ على شبكة Private فقط:**

> افتح منفذاً فقط لتطبيق يستمع عليه فعلاً، وحدد الملف التنفيذي والعناوين المطلوبة. لا تستخدم هذا المثال على شبكة عامة أو لتطبيق غير موثوق.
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

<!-- entry: p18|3|0 lines: 3970-3986 origin: الجزء الثامن عشر: Windows Firewall المتقدم › 18.3. تحليل القواعد الحالية › الأسطر 3970–3986 -->
#### 18.3. تحليل القواعد الحالية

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


<!-- entry: p19|3|0 lines: 4019-4048 origin: الجزء التاسع عشر: Event Viewer — تحليل الأحداث واستكشاف الأعطال › 19.3. البحث المتقدم في السجلات › الأسطر 4019–4048 -->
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

**تصدير السجل للتحليل (قد يتضمن معلومات حساسة):**
```powershell
$logDir = Join-Path $env:USERPROFILE 'EventExports'
New-Item -ItemType Directory -Path $logDir -Force | Out-Null
wevtutil epl Security (Join-Path $logDir 'Security_Export.evtx')
```

احمِ الملف ولا تشاركه علناً؛ قد يحتوي أسماء حسابات وعناوين وأحداث دخول.

---


#### أوامر CLI إضافية مُدمجة من الموسوعة



<!-- entry: p19|4|1 lines: 4054-4074 origin: الجزء التاسع عشر: Event Viewer — تحليل الأحداث واستكشاف الأعطال › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4054–4074 -->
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

<!-- entry: p19|4|2 lines: 4076-4100 origin: الجزء التاسع عشر: Event Viewer — تحليل الأحداث واستكشاف الأعطال › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4076–4100 -->
##### wevtutil — تصدير وتفريغ السجلات

> **الفئة:** System Monitoring & Logging · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تشخيص · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

استعلام وتصدير سجلات الأحداث من CMD؛ مسح السجل إجراء عالي الأثر لا تستخدمه كصيانة روتينية.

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


#### أوامر CLI إضافية مُدمجة من الموسوعة



<!-- entry: p12|5|1 lines: 4152-4173 origin: الجزء الثاني عشر: حل المشكلات الشائعة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4152–4173 -->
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
- **المرجع:** <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands>

<!-- entry: p12|5|2 lines: 4175-4193 origin: الجزء الثاني عشر: حل المشكلات الشائعة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4175–4193 -->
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

<!-- entry: p12|5|3 lines: 4195-4216 origin: الجزء الثاني عشر: حل المشكلات الشائعة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4195–4216 -->
##### Checkpoint-Computer — نقطة استعادة قبل أي تعديل

> **الفئة:** Windows Troubleshooting & Repair · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** منخفضة · **الصلاحيات:** Administrator

ينشئ نقطة استعادة عند دعم System Protection وتوفر مساحة. نقطة الاستعادة ليست نسخة احتياطية من ملفاتك ولا تضمن التراجع عن كل تحديث أو تغيير.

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
- **الفائدة:** خيار استرداد إضافي لبعض ملفات النظام والإعدادات؛ احتفظ بنسخة احتياطية منفصلة للبيانات.
- **التوافق:** Windows PowerShell 5.1 (غير متاح في PowerShell 7)
- **التراجع/الإزالة:** Restore-Computer -RestorePoint <رقم> (PowerShell 5.1)
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.management/checkpoint-computer>

<!-- entry: p12|5|4 lines: 4218-4242 origin: الجزء الثاني عشر: حل المشكلات الشائعة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4218–4242 -->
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
- **المرجع:** <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands>

---


#### أوامر CLI إضافية مُدمجة من الموسوعة



<!-- entry: p20|5|1 lines: 4297-4317 origin: الجزء العشرون: إصلاح مشاكل Windows Update › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4297–4317 -->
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

<!-- entry: p20|5|2 lines: 4319-4339 origin: الجزء العشرون: إصلاح مشاكل Windows Update › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4319–4339 -->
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

<!-- entry: p20|5|3 lines: 4341-4362 origin: الجزء العشرون: إصلاح مشاكل Windows Update › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 4341–4362 -->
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


## الجزء السابع — البيئات الافتراضية وميزات Windows الحديثة والنشر <!-- book-group:advanced -->

> WSL2 وHyper-V وWindows Sandbox

> VBS وRecall وViVeTool وميزات 24H2/25H2

<!-- book-chapter:p13 -->
### الجزء الثالث عشر: WSL2 — Linux داخل Windows

> 🟢 **المستوى:** متقدم
> **متطلب سابق:** الجزء الثاني عشر
> **تحذير ما قبل التنفيذ:** [ ] تفعيل Virtualization في BIOS | [ ] Windows 10 2004+ أو Windows 11

> 🟢 **ما هو WSL2؟** نظام Linux حقيقي يعمل داخل Windows بدون برامج افتراضية ثقيلة، يشارك الملفات والشبكة مع Windows بسلاسة.

<!-- entry: p13|1|0 lines: 4379-4407 origin: الجزء الثالث عشر: WSL2 — Linux داخل Windows › 13.1. التثبيت والإعداد الأساسي › الأسطر 4379–4407 -->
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

<!-- entry: p13|4|0 lines: 4446-4464 origin: الجزء الثالث عشر: WSL2 — Linux داخل Windows › 13.4. أوامر WSL المهمة › الأسطر 4446–4464 -->
#### 13.4. أوامر WSL المهمة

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

<!-- entry: p13|5|0 lines: 4466-4484 origin: الجزء الثالث عشر: WSL2 — Linux داخل Windows › 13.5. تشغيل Docker داخل WSL2 › الأسطر 4466–4484 -->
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
docker run -d -p 127.0.0.1:8080:80 nginx
# الربط على loopback يجعل الخدمة محلية على المضيف
# ثم افتح المتصفح على: http://localhost:8080
```
> 💡 الشبكة مشتركة بين Windows وWSL2، أي خدمة على `localhost` داخل Linux متاحة من Windows أيضاً.


<!-- book-chapter:p14 -->
### الجزء الرابع عشر: Hyper-V وبيئات الاختبار

> 🟡 **المستوى:** متقدم
> **متطلب سابق:** الجزء الثالث عشر
> **تحذير ما قبل التنفيذ:** [ ] Windows Pro/Enterprise | [ ] تفعيل Virtualization في BIOS | [ ] 8GB+ RAM

> 🟡 **المتطلبات:** Windows 10/11 Pro أو Enterprise — غير متاح في Home.

<!-- entry: p14|1|0 lines: 4554-4566 origin: الجزء الرابع عشر: Hyper-V وبيئات الاختبار › 14.1. تفعيل Hyper-V › الأسطر 4554–4566 -->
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

<!-- entry: p14|3|0 lines: 4594-4606 origin: الجزء الرابع عشر: Hyper-V وبيئات الاختبار › 14.3. Checkpoint (نقطة استعادة للـ VM) › الأسطر 4594–4606 -->
#### 14.3. Checkpoint (نقطة استعادة للـ VM)

```powershell
# إنشاء Checkpoint
Checkpoint-VM -Name "TestVM" -SnapshotName "قبل_التجربة"

# العودة لـ Checkpoint
Restore-VMCheckpoint -Name "قبل_التجربة" -VMName "TestVM"

# حذف Checkpoint
Remove-VMCheckpoint -VMName "TestVM" -Name "قبل_التجربة"
```
> ⚠️ Checkpoint ليس نسخة احتياطية أو حاجزاً أمنياً ضد البرمجيات الخبيثة؛ قد يستهلك مساحة كبيرة، واسترجاعه يعيد حالة القرص الافتراضي فقط ولا يتراجع عن تغييرات خارج الـVM. استخدمه في التطوير/الاختبار، واحتفظ بنسخة مستقلة للبيانات المهمة.

<!-- entry: p17|3|0 lines: 5002-5022 origin: الجزء السابع عشر: Task Scheduler — أتمتة المهام › 17.3. إدارة المهام الموجودة › الأسطر 5002–5022 -->
#### 17.3. إدارة المهام الموجودة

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

> ⚠️ لا تعطّل مهام تحديث Microsoft Edge أو Adobe أو Google لمجرد تقليل المهام الخلفية؛ قد يؤدي ذلك إلى تأخير تحديثات الأمان. إذا كانت مهمة تطبيق غير مستخدم، أزل التطبيق بالطريقة الرسمية أو غيّر إعداد التحديث عبر واجهته، لا بإيقاف مهام عامة.


#### أوامر CLI إضافية مُدمجة من الموسوعة



<!-- entry: p23|7|1 lines: 5135-5155 origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 5135–5155 -->
##### Remove-Item -WhatIf — تنظيف TEMP بتجربة

> **الفئة:** System Optimization & Performance · **البيئة:** PowerShell · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** مرتفعة · **الصلاحيات:** عادي

يحذف الملفات المؤقتة؛ -WhatIf يعرض ما سيحدث دون حذف.

**الأمر:**

```powershell
Remove-Item "$env:TEMP\*" -Recurse -Force -WhatIf
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** المعاينة لا تحذف. لا تزل `-WhatIf` من أمر عام دون مراجعة كل مسار؛ قد تحتوي TEMP ملفات يحتاجها برنامج أو جلسة مفتوحة. استخدم Storage Settings/Storage Sense أولاً، ولا تنظف بهدف «تسريع» النظام.
- **أمثلة أو أوامر مرتبطة:**
  - `Clear-RecycleBin -WhatIf` (preview only; review before deleting anything)
- **النتيجة:** قائمة بما سيُحذف.
- **الفائدة:** استرجاع مساحة وتنظيف آثار.
- **التوافق:** PowerShell 3+
- **التراجع/الإزالة:** لا رجوع بعد الحذف
- **المرجع:** <https://learn.microsoft.com/powershell/module/microsoft.powershell.management/remove-item>

<!-- entry: p23|7|2 lines: 5157-5175 origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 5157–5175 -->
##### forfiles — حذف ملفات أقدم من 30 يومًا

> **الفئة:** File & Directory Operations · **البيئة:** CMD · **المصدر:** مدمج · **النوع:** تعديل · **الخطورة حسب المصدر:** مرتفعة · **الصلاحيات:** عادي

ينفّذ أمرًا على ملفات أقدم من عدد أيام محدد.

**الأمر:**

```bat
forfiles /p C:\Logs /s /m *.log /d -30 /c "cmd /c echo @path"
```

- **المتطلبات:** لا شيء
- **طريقة الاستخدام:** يبقى المثال معاينة فقط. لا تستبدل `echo` بأمر حذف مجمع قبل التحقق من النطاق والنسخ الاحتياطي وسياسة الاحتفاظ؛ سجلات قديمة قد تظل مطلوبة للتحقيق أو التدقيق.
- **النتيجة:** قائمة المسارات.
- **الفائدة:** تنظيف سجلات قديمة مجدولًا.
- **التوافق:** Windows Vista+
- **التراجع/الإزالة:** لا رجوع بعد del
- **المرجع:** <https://learn.microsoft.com/windows-server/administration/windows-commands/forfiles>

<!-- entry: p23|7|3 lines: 5177-5200 origin: الجزء الثالث والعشرون: سكربتات PowerShell/Batch الموحدة › أوامر CLI إضافية مُدمجة من الموسوعة › الأسطر 5177–5200 -->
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


<!-- entry: p32|17|0 lines: 5773-5799 origin: الجزء 32: أمثلة على برامج Windows (تحقق قبل التنزيل) › ⚡ أمثلة تثبيت عبر winget — راجع الحزمة قبل التنفيذ › الأسطر 5773–5799 -->
#### ⚡ أمثلة تثبيت عبر winget — راجع الحزمة قبل التنفيذ

المعرّفات أدناه أمثلة وليست ضماناً لحالة الحزمة أو ناشرها الحالية. قبل كل تثبيت منفرداً، نفّذ بحثاً مثل `winget search Firefox` ثم افحص المعرّف الذي اخترته عبر `winget show --id Mozilla.Firefox --exact`، وتحقق من **Publisher** و**Source** واتفاقيات التثبيت؛ لا تلصق القائمة كاملة في PowerShell دون مراجعتها. قد تتغير المعرّفات أو إتاحة الحزم.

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

