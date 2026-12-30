"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "[[0. 0. 0.]",
        " [0. 0. 0.]]",
        "[[1. 0. 0.]",
        " [0. 1. 0.]",
        " [0. 0. 1.]]",
        "[[2 0 0]",
        " [0 5 0]",
        " [0 0 1]]",
        "[[1 2 3]",
        " [0 5 6]",
        " [0 0 9]]",
    ]


def test_diagonals(run_script):
    assert run_script("diagonals.py").splitlines() == [
        "[5 7 6] 18",
        "[[4 5 7 9]",
        " [0 1 8 9]]",
    ]
