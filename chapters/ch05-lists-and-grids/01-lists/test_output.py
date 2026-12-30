"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "7",
        "36.1 29.8",
        "Average: 32.9",
        "31.5",
        "35.2",
        "30.0",
    ]


def test_changing(run_script):
    assert run_script("changing.py").splitlines() == [
        "[12, 8, 15, 9]",
        "[8, 9, 12, 15]",
        "[8, 9, 12] False",
    ]


def test_same_list(run_script):
    assert run_script("same_list.py").splitlines() == [
        "[1, 2, 3, 4]",
        "[1, 2, 3, 4] [1, 2, 3, 4, 5]",
    ]


def test_building(run_script):
    assert run_script("building.py").splitlines() == [
        "[1, 4, 9, 16, 25, 36, 49, 64]",
        "[1, 4, 9, 16, 25, 36, 49, 64]",
        "[4, 16, 36, 64]",
    ]
