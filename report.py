"""report.py — التقرير النهائي (Markdown)."""
from datetime import date

from validation import FIELDS

DISCLAIMER = ("⚠️ هذا التحليل لأغراض تعليمية فقط، ولا يُعد تشخيصًا طبيًا. "
              "للتشخيص والعلاج راجع الطبيب المختص.")

LEVEL_SUMMARY = {
    "منخفض": "المؤشرات الحالية لا تُظهر خطرًا ملحوظًا. استمر على نمط حياة صحي.",
    "متوسط": "توجد بعض المؤشرات التي تستحق الانتباه والمتابعة الدورية.",
    "مرتفع": "توجد عدة مؤشرات مرتفعة. يُنصح بمراجعة طبيب لإجراء فحوصات.",
    "مرتفع جدًا": "مؤشرات كثيرة مرتفعة. يُنصح بمراجعة الطبيب في أقرب وقت.",
}


def build_report(patient: dict, warnings: list, result: dict) -> str:
    lines = [f"# تقرير تحليل مؤشرات السكري ({date.today().isoformat()})", "", "## 1. البيانات المُدخلة"]
    for key, (label, *_rest) in FIELDS.items():
        v = patient.get(key)
        lines.append(f"- {label}: {'غير متوفر' if v is None else f'{v:g}'}")

    lines += ["", "## 2. النتيجة",
              f"- مجموع النقاط: {result['score']} من {result['max_score']}",
              f"- مستوى الخطر: **{result['level']}**",
              f"- {LEVEL_SUMMARY[result['level']]}", "", "## 3. القواعد التي تم تفعيلها"]

    if result["triggered"]:
        for r in result["triggered"]:
            lines.append(f"- **{r.id} — {r.title}** (+{r.points}): {r.explanation}")
    else:
        lines.append("- لم تُفعَّل أي قاعدة.")

    advice = []
    for r in result["triggered"]:
        if r.advice not in advice:
            advice.append(r.advice)
    lines += ["", "## 4. إرشادات مبسطة"]
    lines += [f"- {a}" for a in advice] or ["- حافظ على التغذية المتوازنة والنشاط البدني المنتظم."]

    if warnings:
        lines += ["", "## 5. ملاحظات على البيانات"] + [f"- {w}" for w in warnings]

    lines += ["", "---", DISCLAIMER]
    return "\n".join(lines)
