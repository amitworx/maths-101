"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "dice:  1, mean 3.51, spread 1.707",
        "dice:  2, mean 3.50, spread 1.206",
        "dice:  5, mean 3.50, spread 0.763",
        "dice: 30, mean 3.50, spread 0.312",
    ]


def test_survey(run_script):
    assert run_script("survey.py").splitlines() == [
        "survey 1: 43.4%, give or take 3.1%",
        "survey 2: 40.8%, give or take 3.1%",
        "survey 3: 43.6%, give or take 3.1%",
        "The truth was inside the margin in 942 of 1,000 surveys",
    ]
