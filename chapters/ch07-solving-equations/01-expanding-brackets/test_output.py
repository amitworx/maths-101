"""The scripts must run and print exactly what the book shows."""


def test_garden(run_script):
    run_script("garden.py")  # draws a picture and prints nothing


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "a**2 + 2*a*b + b**2",
        "a**2 - 2*a*b + b**2",
        "a**2 - b**2",
        "x**2 + 8*x + 15",
    ]


def test_higher(run_script):
    assert run_script("higher.py").splitlines() == [
        "0 [1]",
        "1 [1, 1]",
        "2 [1, 2, 1]",
        "3 [1, 3, 3, 1]",
        "4 [1, 4, 6, 4, 1]",
    ]
