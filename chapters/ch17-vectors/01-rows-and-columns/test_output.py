"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "[3 4] has 2 numbers",
        "(4,) 5",
        "Length of the walk: 5.0",
    ]


def test_rows_columns(run_script):
    assert run_script("rows_columns.py").splitlines() == [
        "plain:  (3,)",
        "row:    (1, 3)",
        "column: (3, 1)",
        "[[1]",
        " [2]",
        " [3]]",
        "(3, 1) (3,)",
    ]


def test_arrows(run_script):
    run_script("arrows.py")  # draws a picture and prints nothing
