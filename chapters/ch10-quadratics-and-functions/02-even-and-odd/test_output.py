"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    run_script("main.py")  # draws a picture and prints nothing


def test_symmetry(run_script):
    assert run_script("symmetry.py").splitlines() == ["even", "odd", "neither", "odd"]


def test_split(run_script):
    assert run_script("split.py").splitlines() == [
        "even part: 3*x**2 + 1",
        "odd part:  x**3 + 3*x",
        "True",
    ]
