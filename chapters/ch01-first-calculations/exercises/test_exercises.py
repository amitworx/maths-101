"""The scripts must print exactly what the book shows."""


def test_ex1_school_bus(run_script):
    assert run_script("ex1_school_bus.py").splitlines() == [
        "Full buses: 4",
        "Pupils still waiting: 9",
        "Buses to book: 5",
    ]


def test_ex2_brackets(run_script):
    assert run_script("ex2_brackets.py").splitlines() == [
        "70",
        "24",
        "48",
    ]


def test_ex3_minutes(run_script):
    assert run_script("ex3_minutes.py").splitlines() == [
        "Hours: 8",
        "Minutes: 20",
        "Check: 500",
    ]


def test_ex4_water_tank(run_script):
    assert run_script("ex4_water_tank.py").splitlines() == [
        "Side in 10 cm steps: 15.0",
        "Check: 3375",
    ]


def test_ex5_longer_trip(run_script):
    assert run_script("ex5_longer_trip.py").splitlines() == [
        "Total: 21390.0",
        "Each:  4278.0",
    ]
