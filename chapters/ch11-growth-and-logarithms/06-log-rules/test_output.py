"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["True", "True", "True", "False"]


def test_tiny(run_script):
    assert run_script("tiny.py").splitlines() == ["0.0", "about 10 to the power -397.9"]
