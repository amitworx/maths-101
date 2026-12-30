"""The scripts must run and print exactly what the book shows."""


def test_buggy(run_script):
    assert run_script("buggy.py").splitlines() == [
        "[]",
        "x**2 + 4",
        "False",
        "(x**2 + 3*x + 5)/(x + 1)",
        "{2, 3}",
    ]


def test_fixed(run_script):
    assert run_script("fixed.py").splitlines() == [
        "[-5, 5]",
        "x**2 + 4*x + 4",
        "True",
        "(x + 2, 3)",
        "12",
    ]
