"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    run_script("main.py")  # draws a picture and prints nothing


def test_switch_points(run_script):
    assert run_script("switch_points.py").splitlines() == [
        "Basic up to 10.0 GB",
        "Plus from 10.0 to 31.3 GB",
        "Max above 31.3 GB",
    ]
