"""app.py — واجهة Streamlit. التشغيل: streamlit run app.py"""
import os

import pandas as pd
import streamlit as st

import charts
from report import DISCLAIMER, LEVEL_SUMMARY, build_report
from rules import evaluate
from validation import FIELDS, validate

st.set_page_config(page_title="منصة تحليل مؤشرات السكري", page_icon="🩺", layout="wide")
st.markdown("<style>.stApp{direction:rtl;text-align:right}</style>", unsafe_allow_html=True)

st.title("🩺 منصة تحليل مؤشرات السكري")
st.caption("تحليل قائم على 27 قاعدة واضحة مع تفسير ورسوم بيانية. " + DISCLAIMER)

DEFAULTS = {"Pregnancies": 1, "Glucose": 110, "BloodPressure": 75, "SkinThickness": 25,
            "Insulin": 100, "BMI": 27.0, "DiabetesPedigreeFunction": 0.45, "Age": 35}

# ---------- المدخلات ----------
raw = {}
with st.sidebar:
    st.header("البيانات")
    for key, (label, lo, hi, zero_missing) in FIELDS.items():
        is_float = isinstance(lo, float) or key == "BMI"
        raw[key] = st.number_input(
            label, min_value=0.0 if is_float else 0, max_value=float(hi) if is_float else int(hi),
            value=float(DEFAULTS[key]) if is_float else int(DEFAULTS[key]),
            help="القيمة 0 = غير متوفر" if zero_missing else None)
    uploaded = st.file_uploader("اختياري: ملف diabetes.csv", type="csv")

df = None
if uploaded is not None:
    df = pd.read_csv(uploaded)
elif os.path.exists("diabetes.csv"):
    df = pd.read_csv("diabetes.csv")

# ---------- التحليل ----------
clean, errors, warnings = validate(raw)

if errors:
    for e in errors:
        st.error(e)
    st.stop()
for w in warnings:
    st.warning(w)

result = evaluate(clean)
tab1, tab2, tab3 = st.tabs(["النتيجة", "الرسوم", "التقرير"])

with tab1:
    c1, c2, c3 = st.columns(3)
    c1.metric("مستوى الخطر", result["level"])
    c2.metric("النقاط", f"{result['score']} / {result['max_score']}")
    c3.metric("قواعد مفعّلة", len(result["triggered"]))
    st.info(LEVEL_SUMMARY[result["level"]])
    st.subheader("لماذا هذه النتيجة؟")
    if not result["triggered"]:
        st.write("لم تُفعَّل أي قاعدة.")
    for r in result["triggered"]:
        with st.expander(f"{r.id} — {r.title} (+{r.points})"):
            st.write(r.explanation)
            st.write("💡 " + r.advice)

with tab2:
    a, b = st.columns(2)
    a.pyplot(charts.contributions_chart(result))
    b.pyplot(charts.indicators_chart(clean))
    if df is not None and "Glucose" in df.columns:
        col = st.selectbox("قارن مع مجموعة البيانات", [k for k in FIELDS if k in df.columns])
        st.pyplot(charts.distribution_chart(df, col, clean.get(col)))
    else:
        st.caption("ارفع ملف diabetes.csv من الشريط الجانبي لعرض مقارنة التوزيع.")

with tab3:
    text = build_report(clean, warnings, result)
    st.markdown(text)
    st.download_button("تحميل التقرير (Markdown)", text, file_name="report.md")
