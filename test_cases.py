"""test_cases.py — الاختبارات والحالات التجريبية. التشغيل: python test_cases.py"""
from validation import validate
from rules import RULES, evaluate, MAX_SCORE
from report import build_report

# حالات تجريبية جاهزة (تُستخدم أيضًا في demo.py)
SAMPLE_CASES = {
    "سليم": dict(Pregnancies=0, Glucose=85, BloodPressure=70, SkinThickness=20,
                 Insulin=80, BMI=22, DiabetesPedigreeFunction=0.2, Age=25),
    "متوسط": dict(Pregnancies=2, Glucose=110, BloodPressure=82, SkinThickness=30,
                  Insulin=120, BMI=28, DiabetesPedigreeFunction=0.6, Age=40),
    "مرتفع جدًا": dict(Pregnancies=8, Glucose=190, BloodPressure=95, SkinThickness=45,
                       Insulin=300, BMI=41, DiabetesPedigreeFunction=1.2, Age=55),
}


def run(patient):
    clean, errors, warnings = validate(patient)
    return clean, errors, warnings, (None if errors else evaluate(clean))


def test_rule_count():
    assert len(RULES) == 27
    assert len({r.id for r in RULES}) == 27


def test_healthy_is_low():
    _, errors, _, res = run(SAMPLE_CASES["سليم"])
    assert not errors and res["level"] == "منخفض" and res["score"] == 0


def test_medium_case():
    _, _, _, res = run(SAMPLE_CASES["متوسط"])
    assert res["level"] == "متوسط", res["score"]


def test_high_case():
    _, _, _, res = run(SAMPLE_CASES["مرتفع جدًا"])
    assert res["level"] == "مرتفع جدًا", res["score"]
    assert res["score"] <= MAX_SCORE


def test_glucose_rules_are_exclusive():
    for g in (60, 90, 110, 150, 250):
        ids = {r.id for r in evaluate({"Glucose": g}) ["triggered"] if r.id in ("R01", "R02", "R03", "R04")}
        assert len(ids) <= 1


def test_zero_is_missing():
    clean, errors, warnings = validate({"Glucose": 120, "Age": 30, "Insulin": 0, "BMI": 0})
    assert not errors and clean["Insulin"] is None and clean["BMI"] is None and warnings


def test_out_of_range_rejected():
    _, errors, _ = validate({"Glucose": 900, "Age": 30})
    assert errors


def test_non_numeric_rejected():
    _, errors, _ = validate({"Glucose": "abc", "Age": 30})
    assert errors


def test_required_fields():
    _, errors, _ = validate({"BMI": 25})
    assert len(errors) >= 2


def test_missing_values_dont_crash():
    clean, errors, _ = validate({"Glucose": 130, "Age": 50})
    assert not errors
    assert evaluate(clean)["score"] > 0


def test_report_contains_disclaimer():
    clean, errors, warnings, res = run(SAMPLE_CASES["مرتفع جدًا"])
    text = build_report(clean, warnings, res)
    assert "تعليمية" in text and "R02" in text


if __name__ == "__main__":
    tests = [(n, f) for n, f in globals().items() if n.startswith("test_") and callable(f)]
    failed = 0
    for name, fn in tests:
        try:
            fn()
            print(f"PASS  {name}")
        except AssertionError as e:
            failed += 1
            print(f"FAIL  {name}  {e}")
    print(f"\n{len(tests) - failed}/{len(tests)} tests passed")
    raise SystemExit(1 if failed else 0)
