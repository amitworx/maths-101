"""The scripts must run and print exactly what the book shows."""


def test_ex1_electricity(run_script):
    assert run_script("ex1_electricity.py").splitlines() == [
        "100 units: 500 rupees",
        "260 units: 1780 rupees",
    ]


def test_ex2_divides_by(run_script):
    assert run_script("ex2_divides_by.py").splitlines() == [
        "1",
        "2",
        "3 divides by 3",
        "4",
        "5 divides by 5",
        "6 divides by 3",
        "7",
        "8",
        "9 divides by 3",
        "10 divides by 5",
        "11",
        "12 divides by 3",
        "13",
        "14",
        "15 divides by both",
        "16",
        "17",
        "18 divides by 3",
        "19",
        "20 divides by 5",
    ]


def test_ex3_factorial(run_script):
    assert run_script("ex3_factorial.py").splitlines() == [
        "6! = 720",
        "Zeros at the end of 25!: 6",
    ]


def test_ex4_bouncing_ball(run_script):
    assert run_script("ex4_bouncing_ball.py").splitlines() == [
        "Bounce 11 rises 0.73 cm"
    ]


def test_ex5_longest_collatz(run_script):
    assert run_script("ex5_longest_collatz.py").splitlines() == ["27 takes 111 steps"]
