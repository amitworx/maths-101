"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "(3, 4)",
        "[[72 88 55]",
        " [85 79 62]",
        " [90 93 70]",
        " [64 91 58]]",
        "(4, 3)",
    ]


def test_symmetric(run_script):
    assert run_script("symmetric.py").splitlines() == [
        "[[ 0. 50. 60.]",
        " [50.  0. 50.]",
        " [60. 50.  0.]]",
        "True",
    ]
