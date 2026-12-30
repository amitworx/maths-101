"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["[6, 28, 496, 8128]"]


def test_pattern(run_script):
    assert run_script("pattern.py").splitlines() == [
        "6 {2: 1, 3: 1}",
        "28 {2: 2, 7: 1}",
        "496 {2: 4, 31: 1}",
        "8128 {2: 6, 127: 1}",
        "2^2 - 1 = 3 is prime, so 6 is perfect",
        "2^3 - 1 = 7 is prime, so 28 is perfect",
        "2^5 - 1 = 31 is prime, so 496 is perfect",
        "2^7 - 1 = 127 is prime, so 8128 is perfect",
        "2^13 - 1 = 8191 is prime, so 33550336 is perfect",
    ]
