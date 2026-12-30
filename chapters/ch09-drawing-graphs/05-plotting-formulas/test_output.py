"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    run_script("main.py")  # draws a picture and prints nothing


def test_crossings(run_script):
    assert run_script("crossings.py").splitlines() == ["[-1, 3]"]
