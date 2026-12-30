"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "True",
        "[1. 1. 1. 1. 1. 1. 1. 1. 1.]",
        "(-1+0j)",
    ]


def test_small_steps(run_script):
    assert run_script("small_steps.py").splitlines() == [
        "12 steps end at distance 4.279",
        "2000 steps end at distance 1.010",
    ]
