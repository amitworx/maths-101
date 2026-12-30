"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    run_script("main.py")  # draws a picture and prints nothing


def test_polar(run_script):
    assert run_script("polar.py").splitlines() == ["5.0", "53.13 degrees", "3.0+4.0j"]
