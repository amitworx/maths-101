"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "(3, 4)",
        "30",
        "[12 15 14 20]",
        "[12  8 20]",
        "[[15 14]",
        " [ 9 11]]",
        "[40 42 50 60]",
        "[61 38 93]",
    ]


def test_chessboard(run_script):
    assert run_script("chessboard.py").splitlines() == [
        "[[0 1 0 1 0 1 0 1]",
        " [1 0 1 0 1 0 1 0]",
        " [0 1 0 1 0 1 0 1]",
        " [1 0 1 0 1 0 1 0]",
        " [0 1 0 1 0 1 0 1]",
        " [1 0 1 0 1 0 1 0]",
        " [0 1 0 1 0 1 0 1]",
        " [1 0 1 0 1 0 1 0]]",
    ]
