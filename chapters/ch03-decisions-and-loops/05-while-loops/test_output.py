"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["11 years, with 21048.52 rupees"]


def test_collatz(run_script):
    assert run_script("collatz.py").splitlines() == [
        "22 11 34 17 52 26 13 40 20 10 5 16 8 4 2 1 ",
        "16 steps",
    ]
