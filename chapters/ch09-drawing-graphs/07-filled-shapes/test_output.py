"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    run_script("main.py")  # draws a picture and prints nothing


def test_area(run_script):
    assert run_script("area.py").splitlines() == ["24.0", "12.0"]


def test_under_curve(run_script):
    run_script("under_curve.py")  # draws a picture and prints nothing
