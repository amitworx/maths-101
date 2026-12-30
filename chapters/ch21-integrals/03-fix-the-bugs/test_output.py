"""The scripts must run and print exactly what the book shows."""


def test_buggy(run_script):
    assert run_script("buggy.py").splitlines() == [
        "-4/3",
        "-x**3/3 + x**2",
        "66.66",
        "1.32",
    ]


def test_fixed(run_script):
    assert run_script("fixed.py").splitlines() == ["4/3", "1.333"]
