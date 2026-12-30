"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "Quotient:  x**2 - x - 2",
        "Remainder: 7",
        "Check:     x**3 + 2*x**2 - 5*x + 1",
        "7",
    ]


def test_cancel(run_script):
    assert run_script("cancel.py").splitlines() == [
        "x + 4",
        "1/(x + 2) + 2/(x + 1)",
        "x - 2 over x + 3",
    ]
