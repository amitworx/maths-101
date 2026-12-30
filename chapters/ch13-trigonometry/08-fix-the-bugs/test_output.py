"""The scripts must run and print exactly what the book shows."""


def test_buggy(run_script):
    assert run_script("buggy.py").splitlines() == ["-2.96"]


def test_fixed(run_script):
    assert run_script("fixed.py").splitlines() == ["1.5"]
