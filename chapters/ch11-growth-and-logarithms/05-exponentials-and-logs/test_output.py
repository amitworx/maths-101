"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "         1 times a year: 2.000000",
        "         2 times a year: 2.250000",
        "        12 times a year: 2.613035",
        "       365 times a year: 2.714567",
        "31,536,000 times a year: 2.718282",
    ]


def test_curves(run_script):
    run_script("curves.py")  # draws a picture and prints nothing


def test_undo(run_script):
    assert run_script("undo.py").splitlines() == ["1.0", "20.0", "10.0 6.0", "10.24"]
