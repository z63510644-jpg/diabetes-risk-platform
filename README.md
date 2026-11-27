# منصة تحليل مؤشرات السكري

مشروع تعليمي (مقرر الذكاء الاصطناعي): محرك قواعد (27 قاعدة) + تحقق من البيانات + رسوم + تقرير + واجهة Streamlit + اختبارات.
**ليس أداة تشخيص طبي.**

## الملفات
- `rules.py` القواعد الـ27 ومستويات الخطر
- `validation.py` التحقق من البيانات (القيمة 0 في الجلوكوز/الضغط/الإنسولين/BMI... = غير متوفر)
- `charts.py` الرسوم
- `report.py` التقرير النهائي
- `test_cases.py` الاختبارات والحالات التجريبية
- `app.py` الواجهة
- `demo.py` تشغيل بدون واجهة

## التشغيل
```
pip install -r requirements.txt
python test_cases.py      # الاختبارات
python demo.py            # تقارير ورسوم في output/
streamlit run app.py      # الواجهة
```
اختياري: ضع `diabetes.csv` (Pima) بجانب `app.py` لعرض مقارنة التوزيع.

## التشغيل في Google Colab
بعد رفع الملفات (أو فك الـ zip):
```
!pip install -q streamlit
!python test_cases.py
!python demo.py
```
لتشغيل الواجهة في Colab:
```
!npm install -q localtunnel
!streamlit run app.py &>/content/logs.txt &
!curl -s https://loca.lt/mytunnelpassword ; echo
!npx localtunnel --port 8501
```
افتح الرابط الظاهر، وأدخل الرقم الذي ظهر كباسورد.
