"""The scripts must run and print exactly what the book shows."""


def test_buggy(run_script):
    assert run_script("buggy.py").splitlines() == ["0.0"]


def test_fixed(run_script):
    assert run_script("fixed.py").splitlines() == [
        "experiment: 0.498",
        "exact:      0.507",
    ]
