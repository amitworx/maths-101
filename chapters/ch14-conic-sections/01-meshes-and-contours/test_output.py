"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "[[0 1 2 3]",
        " [0 1 2 3]",
        " [0 1 2 3]]",
        "[[ 0  0  0  0]",
        " [10 10 10 10]",
        " [20 20 20 20]]",
        "[[ 0  1  2  3]",
        " [10 11 12 13]",
        " [20 21 22 23]]",
    ]


def test_contours(run_script):
    run_script("contours.py")  # draws a picture and prints nothing


def test_draw_equation(run_script):
    run_script("draw_equation.py")  # draws a picture and prints nothing
