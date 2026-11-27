"""validation.py — التحقق من صحة البيانات المدخلة قبل التحليل."""

# key: (label_ar, min, max, zero_means_missing)
# في بيانات Pima القيمة 0 في هذه الحقول تعني "غير مقاسة" وليست قيمة حقيقية.
FIELDS = {
    "Pregnancies": ("عدد مرات الحمل", 0, 20, False),
    "Glucose": ("الجلوكوز (mg/dL)", 40, 500, True),
    "BloodPressure": ("ضغط الدم الانبساطي (mmHg)", 30, 200, True),
    "SkinThickness": ("سُمك الجلد (mm)", 5, 100, True),
    "Insulin": ("الإنسولين (µU/mL)", 1, 900, True),
    "BMI": ("مؤشر كتلة الجسم BMI", 10, 70, True),
    "DiabetesPedigreeFunction": ("معامل الوراثة للسكري", 0.05, 2.5, True),
    "Age": ("العمر (سنة)", 1, 120, False),
}

REQUIRED = ("Glucose", "Age")


def validate(raw: dict):
    """يرجع (clean, errors, warnings).

    clean: قاموس قيم رقمية، والقيم المفقودة = None.
    errors: أخطاء تمنع التحليل.
    warnings: ملاحظات لا تمنع التحليل.
    """
    clean, errors, warnings = {}, [], []

    for key, (label, lo, hi, zero_missing) in FIELDS.items():
        value = raw.get(key)

        if value is None or (isinstance(value, str) and not value.strip()):
            clean[key] = None
            continue
        try:
            value = float(value)
        except (TypeError, ValueError):
            errors.append(f"{label}: القيمة غير رقمية.")
            clean[key] = None
            continue
        if value != value:  # NaN
            clean[key] = None
            continue

        if zero_missing and value == 0:
            clean[key] = None
            warnings.append(f"{label}: القيمة 0 اعتُبرت «غير متوفرة» وتم تجاهلها.")
            continue

        if not (lo <= value <= hi):
            errors.append(f"{label}: القيمة {value:g} خارج النطاق المنطقي ({lo}–{hi}).")
            clean[key] = None
            continue

        clean[key] = value

    for key in REQUIRED:
        if clean.get(key) is None and not any(key in e or FIELDS[key][0] in e for e in errors):
            errors.append(f"{FIELDS[key][0]}: حقل مطلوب.")

    missing = [FIELDS[k][0] for k, v in clean.items() if v is None and k not in REQUIRED]
    if missing:
        warnings.append("حقول غير متوفرة (دقة التحليل أقل): " + "، ".join(missing))

    return clean, errors, warnings
