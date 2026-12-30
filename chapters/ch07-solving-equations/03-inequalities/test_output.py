"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "rides <= 76/9",
        "Interval(-oo, 76/9)",
        "8.444444444444445",
    ]


def test_flip(run_script):
    assert run_script("flip.py").splitlines() == [
        "-5 < x",
        "(-3 < x) & (x < 3)",
        "(3 < x) | (x < -3)",
    ]
