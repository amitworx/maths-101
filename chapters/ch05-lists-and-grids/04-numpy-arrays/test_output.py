"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "[2, 4, 6, 2, 4, 6, 2, 4, 6]",
        "[ 6 12 18]",
        "[2, 4, 6, 1, 1, 1]",
        "[3 5 7]",
    ]


def test_formulas(run_script):
    assert run_script("formulas.py").splitlines() == [
        "[88.7 91.4 85.6 95.4 97.  93.9 86. ]",
        "32.9 36.1",
        "[False False False  True  True  True False]",
        "[35.2 36.1 34.4]",
    ]


def test_making(run_script):
    assert run_script("making.py").splitlines() == [
        "[0.   0.25 0.5  0.75]",
        "[0.   0.25 0.5  0.75 1.  ]",
        "[0. 0. 0. 0.] [1. 1. 1.]",
    ]


def test_one_type(run_script):
    assert run_script("one_type.py").splitlines() == ["[9 2 3]", "[1.  2.5 3. ]"]
