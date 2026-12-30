"""The scripts must print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "Fuel:  3500.0",
        "Stay:  7200",
        "Food:  5400",
        "Total: 16100.0",
        "Each:  4025.0",
    ]
