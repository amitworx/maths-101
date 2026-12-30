"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "Searching: x = 1.766",
        "Formula:   x = 1.766",
    ]
