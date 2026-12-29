# GreenPulse

[![GreenPulse workflow](https://github.com/duskvein1/GreenPulse/actions/workflows/pulse.yml/badge.svg)](https://github.com/duskvein1/GreenPulse/actions/workflows/pulse.yml)

![تقويم GreenPulse ولون اليوم العشوائي](calendar.svg)

يختار GreenPulse كل يوم درجة عشوائية من أربع درجات خضراء باحتمالات متساوية. يثبت اللون طوال اليوم، وقد تتكرر الدرجة في يومين متتاليين. يعرض التقويم الشهر الحالي، والأيام بلا سجل تظهر بالرمادي.

[سجل الألوان](colors.csv) · [إحصائيات الحساب](history.csv) · [متابعة التشغيل](https://github.com/duskvein1/GreenPulse/actions/workflows/pulse.yml)

## كيف يعمل؟

يتحقق GitHub Actions كل ثلاث ساعات، بدءًا من الساعة 12:17 بعد منتصف الليل بتوقيت الرياض. يختار أول تشغيل ناجح لون اليوم ويحفظ إحصائيات [@duskvein1](https://github.com/duskvein1) العامة. يضم السجل عدد المستودعات العامة وملفات Gist العامة والمتابعين والحسابات التي يتابعها صاحب الحساب. لا يضيف التشغيل المتكرر تحديثًا إذا كانت بيانات اليوم موجودة. قد يتأخر التشغيل حسب ضغط الخدمة.

تخص الألوان العشوائية تقويم GreenPulse فقط. تظهر التحديثات التلقائية باسم صاحب الحساب باستخدام بريد GitHub المخفي، ويحدد GitHub درجة اللون في شبكة المساهمات الرسمية حسب النشاط.

## التحكم

من تبويب **Actions** اختر **GreenPulse** ثم **Run workflow** للتشغيل اليدوي، أو اختر **Disable workflow** من قائمة النقاط الثلاث للإيقاف. لا تحتاج الأداة إلى رمز وصول شخصي.

## الاختبار المحلي

تتطلب الأداة Python 3.9 أو أحدث مع قاعدة بيانات المناطق الزمنية. لا تتصل الاختبارات بالشبكة.

```sh
python3 -m unittest -v
```
