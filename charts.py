"""charts.py — الرسوم البيانية (النصوص بالإنجليزية لتفادي مشاكل الخط العربي في matplotlib)."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

LEVEL_COLORS = {"منخفض": "#2e9d5b", "متوسط": "#e0a800", "مرتفع": "#e8751a", "مرتفع جدًا": "#c62828"}

# الحد الأعلى للقيمة الطبيعية (للمقارنة)
UPPER_NORMAL = {"Glucose": 100, "BMI": 25, "BloodPressure": 80, "Insulin": 166, "SkinThickness": 40}


def contributions_chart(result):
    """نقاط كل قاعدة تم تفعيلها."""
    fig, ax = plt.subplots(figsize=(7, 4))
    rules = [r for r in result["triggered"] if r.points > 0]
    if not rules:
        ax.text(0.5, 0.5, "No risk rules triggered", ha="center", va="center", fontsize=12)
        ax.axis("off")
        return fig
    rules = sorted(rules, key=lambda r: r.points)
    ax.barh([r.id for r in rules], [r.points for r in rules],
            color=LEVEL_COLORS.get(result["level"], "#4c72b0"))
    ax.set_xlabel("Points")
    ax.set_title(f"Triggered rules (total score = {result['score']})")
    fig.tight_layout()
    return fig


def indicators_chart(patient):
    """قيمة المريض كنسبة من الحد الأعلى الطبيعي (100% = الحد)."""
    items = [(k, patient[k] / lim * 100) for k, lim in UPPER_NORMAL.items() if patient.get(k) is not None]
    fig, ax = plt.subplots(figsize=(7, 4))
    if not items:
        ax.text(0.5, 0.5, "No indicators available", ha="center", va="center")
        ax.axis("off")
        return fig
    names, vals = zip(*items)
    colors = ["#c62828" if v > 100 else "#2e9d5b" for v in vals]
    ax.barh(names, vals, color=colors)
    ax.axvline(100, color="black", linestyle="--", linewidth=1)
    ax.set_xlabel("% of upper normal limit (dashed line = 100%)")
    ax.set_title("Patient indicators vs normal limits")
    fig.tight_layout()
    return fig


def distribution_chart(df, column, value=None):
    """توزيع عمود في مجموعة البيانات مع موضع قيمة المريض."""
    fig, ax = plt.subplots(figsize=(7, 4))
    data = df[column]
    if column in ("Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"):
        data = data[data > 0]
    ax.hist(data, bins=25, color="#4c72b0", alpha=0.8)
    if value is not None:
        ax.axvline(value, color="#c62828", linewidth=2, label=f"Patient = {value:g}")
        ax.legend()
    ax.set_title(f"Distribution of {column} in dataset")
    ax.set_xlabel(column)
    ax.set_ylabel("Count")
    fig.tight_layout()
    return fig
