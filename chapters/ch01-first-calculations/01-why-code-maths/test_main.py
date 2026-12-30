"""The scripts must print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "Day 24 - total saved: 16777215",
    ]
