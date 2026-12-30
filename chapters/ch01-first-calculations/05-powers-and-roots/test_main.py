"""The scripts must print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "225",
        "64",
        "9 1",
        "0.01",
        "1267650600228229401496703205376",
    ]


def test_roots(run_script):
    assert run_script("roots.py").splitlines() == [
        "15.0",
        "15.0",
        "15",
        "3.9999999999999996",
        "4.0",
    ]
