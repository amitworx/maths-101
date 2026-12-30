"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "36028 days after Monday, 1 January 1900",
        "Weekday number 6, where 0 is Monday and 6 is Sunday",
    ]
