"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py", "5\n48\n7\n61\n36\n").splitlines() == [
        "12 - 7 = Right!",
        "6 × 8 = Right!",
        "3 + 4 = Right!",
        "17 + 34 = Not quite. It's 51.",
        "14 + 22 = Right!",
        "You scored 4 out of 5.",
    ]
