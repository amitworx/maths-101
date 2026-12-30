"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["3", "7", "5"]


def test_divides(run_script):
    assert run_script("divides.py").splitlines() == ["True", "False", "True"]


def test_leap_year(run_script):
    assert run_script("leap_year.py").splitlines() == ["2100 False"]
