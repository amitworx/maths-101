"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "[10 12]",
        "[3. 4.]",
        "[[1. 0.]",
        " [0. 1.]]",
    ]


def test_determinant(run_script):
    assert run_script("determinant.py").splitlines() == [
        "stretch  determinant 6.0",
        "lean     determinant 1.0",
        "flip     determinant -1.0",
        "squash   determinant 0.0",
        "squash: Singular matrix",
    ]
