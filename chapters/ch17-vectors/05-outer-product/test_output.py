"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "[[ 150  200  400]",
        " [ 300  400  800]",
        " [ 750 1000 2000]",
        " [1200 1600 3200]]",
    ]


def test_patterns(run_script):
    run_script("patterns.py")  # draws a picture and prints nothing
