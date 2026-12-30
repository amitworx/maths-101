"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "3.141592653589793",
        "57.30",
        " 30° = 0.5236 radians = 0.1667 × π",
        " 45° = 0.7854 radians = 0.25 × π",
        " 60° = 1.0472 radians = 0.3333 × π",
        " 90° = 1.5708 radians = 0.5 × π",
        "360° = 6.2832 radians = 2 × π",
    ]


def test_trap(run_script):
    assert run_script("trap.py").splitlines() == ["0.8939966636005579", "1.0"]
