"""The scripts must run and print exactly what the book shows."""


def test_ex1_celsius(run_script):
    assert run_script("ex1_celsius.py").splitlines() == [
        "Both scales agree at -40 degrees."
    ]


def test_ex2_primes(run_script):
    assert run_script("ex2_primes.py").splitlines() == ["25 primes below 100"]


def test_ex3_digit_sum(run_script):
    assert run_script("ex3_digit_sum.py").splitlines() == [
        "The rule holds for every number up to 10,000."
    ]


def test_ex4_biggest(run_script):
    assert run_script("ex4_biggest.py").splitlines() == [
        "Same answer as max every time."
    ]


def test_ex5_two_dice(run_script):
    assert run_script("ex5_two_dice.py").splitlines() == [
        "Share of sevens: 0.168",
        "One in six:      0.167",
    ]
