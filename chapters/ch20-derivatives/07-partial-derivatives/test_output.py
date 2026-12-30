"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "going east:  -2*x + y",
        "going north: x - 4*y",
        "at (1, 2): (0, -7)",
        "the top:   {x: 0, y: 0}",
    ]


def test_climb(run_script):
    assert run_script("climb.py").splitlines() == [
        "from [-2.5, 2.5] to (-0.00, -0.00)",
        "from [2.7, -1.0] to (0.00, 0.00)",
    ]
