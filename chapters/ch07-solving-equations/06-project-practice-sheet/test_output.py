"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "Solve for x:",
        "1. 9*x - 12 = 2*x - 54",
        "2. 8*x - 7 = 6*x - 5",
        "3. 4*x + 7 = 2*x + 13",
        "4. 6*x + 9 = 3*x - 3",
        "5. 7*x - 10 = 3*x - 38",
        "6. 6*x + 4 = 4*x + 2",
        "",
        "Answers:",
        "1. x = -6, 2. x = 1, 3. x = 3, 4. x = -4, 5. x = -7, 6. x = -1",
        "All answers checked.",
    ]
