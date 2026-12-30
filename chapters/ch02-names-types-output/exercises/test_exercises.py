"""The scripts must run and print exactly what the book shows."""


def test_ex1_rectangle(run_script):
    assert run_script("ex1_rectangle.py").splitlines() == [
        "The perimeter is 75.0 cm and the area is 329.0 cm²."
    ]


def test_ex2_text_price(run_script):
    assert run_script("ex2_text_price.py").splitlines() == ["349349349", "1047"]


def test_ex3_claims(run_script):
    assert run_script("ex3_claims.py").splitlines() == ["True", "True", "False"]


def test_ex4_runner(run_script):
    assert run_script("ex4_runner.py").splitlines() == [
        "Speed: 11.43 km per hour",
        "Each km: 5 min 15 s",
    ]


def test_ex5_overall_change(run_script):
    assert run_script("ex5_overall_change.py").splitlines() == ["Overall change: +6.2%"]
