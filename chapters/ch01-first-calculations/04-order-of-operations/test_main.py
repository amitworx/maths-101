"""The scripts must print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "115",
        "1075",
        "50",
        "90",
        "90.0",
        "10.0",
    ]


def test_minus_and_powers(run_script):
    assert run_script("minus_and_powers.py").splitlines() == [
        "-25",
        "25",
    ]
