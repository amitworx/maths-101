"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "Foci at (4, 0) and (-4, 0)",
        "Shortest string 10.000000, longest 10.000000",
    ]


def test_eccentricity(run_script):
    run_script("eccentricity.py")  # draws a picture and prints nothing
