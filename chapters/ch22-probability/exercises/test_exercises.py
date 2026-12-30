"""The scripts must run and print exactly what the book shows."""


def test_ex1_five_dice(run_script):
    assert run_script("ex1_five_dice.py").splitlines() == [
        "by counting:   0.0926",
        "by experiment: 0.0934",
    ]


def test_ex2_three_doors(run_script):
    assert run_script("ex2_three_doors.py").splitlines() == [
        "stay:   33.2%",
        "switch: 66.8%",
    ]


def test_ex3_estimate_pi(run_script):
    assert run_script("ex3_estimate_pi.py").splitlines() == [
        "      100 points: 3.2800",
        "   10,000 points: 3.1268",
        "1,000,000 points: 3.1433",
    ]


def test_ex4_toys(run_script):
    assert run_script("ex4_toys.py").splitlines() == [
        "experiment: 14.7 boxes",
        "exact:      14.7 boxes",
    ]


def test_ex5_two_counters(run_script):
    assert run_script("ex5_two_counters.py").splitlines() == [
        "one counter:  16 minutes",
        "two counters: 7 minutes",
    ]
