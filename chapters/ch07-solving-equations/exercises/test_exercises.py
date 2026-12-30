"""The scripts must run and print exactly what the book shows."""


def test_ex1_expand(run_script):
    assert run_script("ex1_expand.py").splitlines() == [
        "4*x**2 - 12*x + 9",
        "x**3 + 6*x**2 + 11*x + 6",
    ]


def test_ex2_ages(run_script):
    assert run_script("ex2_ages.py").splitlines() == [
        "The son is 10 and the mother is 40.",
        "In 20 years: 30 and 60.",
    ]


def test_ex3_plans(run_script):
    assert run_script("ex3_plans.py").splitlines() == [
        "The plans cost the same at 100 extra minutes.",
        "At 99 minutes the first costs 347.50.",
    ]


def test_ex4_euclid(run_script):
    assert run_script("ex4_euclid.py").splitlines() == [
        "1071 = 2 × 462 + 147",
        "462 = 3 × 147 + 21",
        "147 = 7 × 21 + 0",
        "gcd: 21",
    ]


def test_ex5_most_factors(run_script):
    assert run_script("ex5_most_factors.py").splitlines() == [
        "9 prime factors: [512, 768]"
    ]
