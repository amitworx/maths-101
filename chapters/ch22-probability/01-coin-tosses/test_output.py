"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "First ten tosses: [1 0 1 0 1 0 0 1 0 0]",
        "after     10 tosses: 0.4000 heads",
        "after    100 tosses: 0.4600 heads",
        "after  1,000 tosses: 0.4960 heads",
        "after 10,000 tosses: 0.4985 heads",
    ]


def test_memory(run_script):
    assert run_script("memory.py").splitlines() == [
        "Five heads in a row happened 31,421 times",
        "The next toss was heads in 49.8% of them",
    ]


def test_dice(run_script):
    assert run_script("dice.py").splitlines() == [
        "[(1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1)]",
        "by counting:   0.1667",
        "by experiment: 0.1665",
    ]
