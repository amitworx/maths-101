"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "Total: 1,398,600 cubic metres",
        "NumPy agrees: True",
    ]


def test_questions(run_script):
    assert run_script("questions.py").splitlines() == [
        "The reservoir is full after 11 h 57 min",
        "Average flow: 16.2 m³ per second",
        "Hours above 20 m³/s: 7.9",
    ]
