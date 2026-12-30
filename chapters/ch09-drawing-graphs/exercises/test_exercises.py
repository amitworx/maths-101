"""The scripts must run and print exactly what the book shows."""


def test_ex1_star(run_script):
    run_script("ex1_star.py")  # draws a picture and prints nothing


def test_ex2_line(run_script):
    assert run_script("ex2_line.py").splitlines() == [
        "y = -2x + 3",
        "Crosses the axes at (0, 3) and (1.5, 0)",
    ]


def test_ex3_gaps(run_script):
    run_script("ex3_gaps.py")  # draws a picture and prints nothing


def test_ex4_distance_grid(run_script):
    assert run_script("ex4_distance_grid.py").splitlines() == ["8 8 19"]


def test_ex5_hexagon(run_script):
    assert run_script("ex5_hexagon.py").splitlines() == [
        "Area: 10.3923, and 6√3 = 10.3923"
    ]
