"""The scripts must run and print exactly what the book shows."""


def test_ex1_tv(run_script):
    assert run_script("ex1_tv.py").splitlines() == ["121.8 cm wide and 68.5 cm high"]


def test_ex2_ship(run_script):
    assert run_script("ex2_ship.py").splitlines() == [
        "Distance 16.52 km",
        "Direction 8.7° north of east",
    ]


def test_ex3_beats(run_script):
    run_script("ex3_beats.py")  # draws a picture and prints nothing


def test_ex4_three_stars(run_script):
    run_script("ex4_three_stars.py")  # draws a picture and prints nothing


def test_ex5_long_days(run_script):
    assert run_script("ex5_long_days.py").splitlines() == [
        "First on day 150, last on day 195",
        "46 days have more than 16 hours",
    ]
