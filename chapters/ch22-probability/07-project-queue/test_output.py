"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "mean wait:      16.0 minutes",
        "no wait at all: 20%",
        "over 30 minutes: 18%",
    ]


def test_busy(run_script):
    run_script("busy.py")  # draws a picture and prints nothing
