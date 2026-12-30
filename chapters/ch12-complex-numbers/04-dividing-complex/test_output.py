"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "(15-10j) over 5.0",
        "(3-2j)",
        "(3-2j)",
    ]
