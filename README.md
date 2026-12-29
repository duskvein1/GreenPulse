# GreenPulse

[![GreenPulse workflow](https://github.com/duskvein1/GreenPulse/actions/workflows/pulse.yml/badge.svg)](https://github.com/duskvein1/GreenPulse/actions/workflows/pulse.yml)

سجل يومي تلقائي لإحصائيات حساب [@duskvein1](https://github.com/duskvein1) العامة على GitHub.

[عرض السجل](history.csv) · [متابعة التشغيل](https://github.com/duskvein1/GreenPulse/actions/workflows/pulse.yml)

## كيف يعمل؟

يضيف GreenPulse صفًا واحدًا في اليوم إلى ملف `history.csv` يحتوي على التاريخ وعدد المستودعات العامة وملفات Gist العامة والمتابعين والحسابات التي يتابعها صاحب الحساب.

تعمل الأداة على GitHub Actions الساعة 7:17 صباحًا بتوقيت الرياض، مع محاولة احتياطية الساعة 5:17 مساءً. إذا كان سجل اليوم موجودًا، ينتهي التشغيل بدون إضافة مساهمة أخرى. قد يتأخر التشغيل حسب ضغط الخدمة.

تظهر التحديثات التلقائية باسم صاحب الحساب باستخدام بريد GitHub المخفي على الفرع الرئيسي. يحدد GitHub توقيت ظهور المساهمات ودرجة اللون، وقد يستغرق ظهورها حتى 24 ساعة.

## التحكم

من تبويب **Actions** اختر **GreenPulse** ثم **Run workflow** للتشغيل اليدوي، أو اختر **Disable workflow** من قائمة النقاط الثلاث للإيقاف. لا تحتاج الأداة إلى رمز وصول شخصي.

## الاختبار المحلي

تتطلب الأداة Python 3.9 أو أحدث مع قاعدة بيانات المناطق الزمنية. لا تتصل الاختبارات بالشبكة.

```sh
python3 -m unittest -v
```
