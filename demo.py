"""demo.py — تشغيل التحليل بدون واجهة (مناسب لـ Google Colab). التشغيل: python demo.py"""
import os
import charts
from report import build_report
from rules import evaluate
from test_cases import SAMPLE_CASES
from validation import validate

os.makedirs("output", exist_ok=True)
for i, (name, patient) in enumerate(SAMPLE_CASES.items(), 1):
    clean, errors, warnings = validate(patient)
    if errors:
        print(name, "->", errors)
        continue
    result = evaluate(clean)
    print(f"{name}: {result['score']} نقطة -> {result['level']}")
    with open(f"output/report_{i}.md", "w", encoding="utf-8") as f:
        f.write(build_report(clean, warnings, result))
    charts.contributions_chart(result).savefig(f"output/contrib_{i}.png", dpi=120)
    charts.indicators_chart(clean).savefig(f"output/indicators_{i}.png", dpi=120)
print("تم حفظ التقارير والرسوم في مجلد output/")
