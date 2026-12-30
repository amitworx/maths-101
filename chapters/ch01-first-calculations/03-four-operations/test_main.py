"""The scripts must print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "135",
        "65",
        "96",
        "8.0",
    ]


def test_sharing(run_script):
    assert run_script("sharing.py").splitlines() == [
        "6.25",
        "6",
        "2",
        "50",
    ]


def test_decimals(run_script):
    assert run_script("decimals.py").splitlines() == [
        "0.30000000000000004",
        "0.3",
        "0.75",
    ]
