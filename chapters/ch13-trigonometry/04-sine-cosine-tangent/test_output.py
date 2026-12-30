"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    run_script("main.py")  # draws a picture and prints nothing


def test_tide(run_script):
    assert run_script("tide.py").splitlines() == [
        "The depth passes 6 m at [ 2.  10.5 14.4 22.9] hours"
    ]


def test_tangent(run_script):
    run_script("tangent.py")  # draws a picture and prints nothing
