"""The scripts must run and print exactly what the book shows."""


def test_ex1_basel(run_script):
    assert run_script("ex1_basel.py").splitlines() == ["3.14159"]


def test_ex2_theatre(run_script):
    assert run_script("ex2_theatre.py").splitlines() == [
        "NumPy:   1470",
        "Formula: 1470",
    ]


def test_ex3_tea(run_script):
    assert run_script("ex3_tea.py").splitlines() == ["10.0 minutes", "Check: 60.0°C"]


def test_ex4_digits(run_script):
    assert run_script("ex4_digits.py").splitlines() == [
        "Estimate: 301",
        "With log10: 302",
        "Counted: 302",
    ]


def test_ex5_extra_payment(run_script):
    assert run_script("ex5_extra_payment.py").splitlines() == [
        "Usual:  36 months, 58,715 interest",
        "Faster: 30 months, 47,107 interest",
        "Saved:  11,608",
    ]
