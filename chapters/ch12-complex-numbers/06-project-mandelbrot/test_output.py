"""The scripts must run and print exactly what the book shows."""


def test_orbits(run_script):
    assert run_script("orbits.py").splitlines() == [
        "   0.2: [0.2, 0.24, 0.26, 0.27, 0.27, 0.27]",
        "    -1: [1, 0, 1, 0, 1, 0]",
        "    1j: [1.0, 1.41, 1.0, 1.41, 1.0, 1.41]",
        "   0.5: [0.5, 0.75, 1.06, 1.63, 3.15, 10.44]",
        "(1+1j): [1.41, 3.16, 9.9, 97.01, 9408.98, 88528899.04]",
    ]


def test_main(run_script):
    run_script("main.py")  # draws a picture and prints nothing


def test_zoom(run_script):
    run_script("zoom.py")  # draws a picture and prints nothing
