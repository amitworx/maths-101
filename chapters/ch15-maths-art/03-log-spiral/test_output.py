"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "Each turn is 2.125 times as far out as the last"
    ]


def test_sunflower(run_script):
    assert run_script("sunflower.py").splitlines() == [
        "The golden angle is 137.51 degrees"
    ]
