"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "line:         [4 4 4 4 4 4 4]",
        "squares:      [ 1  3  5  7  9 11 13]",
        "and again:    [2 2 2 2 2 2]",
        "powers of 2:  [ 1  2  4  8 16 32 64]",
    ]


def test_train(run_script):
    assert run_script("train.py").splitlines() == [
        "Speed in m/s:   [ 4.5 13.5 22.  25.  25.  18. ]",
        "Speed in km/h:  [16. 49. 79. 90. 90. 65.]",
        "Change in speed: [ 9.   8.5  3.   0.  -7. ]",
    ]
