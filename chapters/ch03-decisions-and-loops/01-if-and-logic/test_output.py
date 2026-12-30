"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["Age 67: 100 rupees"]


def test_logic(run_script):
    assert run_script("logic.py").splitlines() == [
        "True True",
        "True",
        "False",
        "Expect a queue, or a closed door.",
    ]
