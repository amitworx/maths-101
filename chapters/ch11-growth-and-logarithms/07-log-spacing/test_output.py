"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "[   1.  334.  667. 1000.]",
        "[   1.   10.  100. 1000.]",
        "[   1.   10.  100. 1000.]",
        "[   20.    63.   200.   632.  2000.  6325. 20000.]",
    ]


def test_log_axis(run_script):
    run_script("log_axis.py")  # draws a picture and prints nothing
