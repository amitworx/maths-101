"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "n/(n+1):    [0.5     0.90909 0.9901  0.999   0.9999  0.99999]",
        "nth root n: [1.      1.25893 1.04713 1.00693 1.00092 1.00012]",
        "√n:         [  1.     3.16  10.    31.62 100.   316.23]",
        "(-1)^n:     [1, -1, 1, -1, 1, -1]",
    ]


def test_fibonacci(run_script):
    assert run_script("fibonacci.py").splitlines() == [
        "     8 / 5      = 1.60000000",
        "    55 / 34     = 1.61764706",
        "   377 / 233    = 1.61802575",
        "  2584 / 1597   = 1.61803381",
        " 17711 / 10946  = 1.61803399",
        "golden ratio    = 1.61803399",
    ]


def test_collatz(run_script):
    assert run_script("collatz.py").splitlines() == [
        "[6, 3, 10, 5, 16, 8, 4, 2, 1]",
        "7: 16 steps, highest point 52",
        "26: 10 steps, highest point 40",
        "27: 111 steps, highest point 9232",
    ]
