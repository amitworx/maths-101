"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "4*x**3 - 100*x**2 + 600*x",
        "[0, 10, 15]",
        "Cut squares of 3.92 cm for 1056 cm³",
        "With 2 cm squares: 832 cm³",
        "With 5 cm squares: 1000 cm³",
    ]
