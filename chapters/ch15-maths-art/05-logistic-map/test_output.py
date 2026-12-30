"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "r = 0.9: [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]",
        "r = 2.5: [0.6, 0.6, 0.6, 0.6, 0.6, 0.6]",
        "r = 3.2: [0.513, 0.799, 0.513, 0.799, 0.513, 0.799]",
        "r = 3.5: [0.383, 0.827, 0.501, 0.875, 0.383, 0.827]",
        "r = 3.83: [0.156, 0.505, 0.957, 0.156, 0.505, 0.957]",
    ]


def test_bifurcation(run_script):
    run_script("bifurcation.py")  # draws a picture and prints nothing


def test_butterfly(run_script):
    assert run_script("butterfly.py").splitlines() == [
        "They differ by more than 0.1 after 26 years"
    ]
