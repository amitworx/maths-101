"""The scripts must run and print exactly what the book shows."""


def test_buggy(run_script):
    assert run_script("buggy.py").splitlines() == ["False", "False", "False"]


def test_fixed(run_script):
    assert run_script("fixed.py").splitlines() == ["True", "True", "True"]
