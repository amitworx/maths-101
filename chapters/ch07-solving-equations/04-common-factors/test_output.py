"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "12 bags with 2 samosas and 3 sweets each",
        "1",
        "12",
    ]


def test_euclid(run_script):
    assert run_script("euclid.py").splitlines() == [
        "252 = 2 × 105 + 42",
        "105 = 2 × 42 + 21",
        "42 = 2 × 21 + 0",
        "gcd: 21",
    ]


def test_simplify(run_script):
    assert run_script("simplify.py").splitlines() == ["84/126 = 2/3", "6*x", "2*x**2/3"]
