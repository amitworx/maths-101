"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "[1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 25, 27, 30, 32, 36, 40, 45, 48, 50, 54, 60]",
        "up to 100: 34 smooth numbers",
        "up to 1000: 86 smooth numbers",
        "up to 10000: 175 smooth numbers",
    ]
