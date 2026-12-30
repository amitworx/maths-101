"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        " 35 to 40   0",
        " 40 to 45  ███ 14",
        " 45 to 50  ███████████████████ 79",
        " 50 to 55  ████████████████████████████████ 128",
        " 55 to 60  ██████████████████████████ 105",
        " 60 to 65  ██████████████████ 72",
        " 65 to 70  █████████████ 54",
        " 70 to 75  ███████ 28",
        " 75 to 80  ██ 11",
        " 80 to 85   2",
        " 85 to 90  █ 5",
        " 90 to 95   2",
        " 95 to 100  0",
    ]


def test_summary(run_script):
    assert run_script("summary.py").splitlines() == [
        "mean:   70.6",
        "median: 34.5",
        "standard deviation: 109.9",
        "without the boss:   34.0 3.8",
        "middle half: [31.5 37.5]",
    ]


def test_density(run_script):
    assert run_script("density.py").splitlines() == [
        "whole area: 1.0",
        "from 160 to 175, by area:     0.686",
        "from 160 to 175, by counting: 0.683",
    ]
