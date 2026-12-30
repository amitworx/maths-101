"""The scripts must run and print exactly what the book shows."""


def test_ex1_shapes(run_script):
    assert run_script("ex1_shapes.py").splitlines() == ["(2, 1)", "[[ 4]", " [27]]"]


def test_ex2_rotation(run_script):
    assert run_script("ex2_rotation.py").splitlines() == ["True", "True"]


def test_ex3_area(run_script):
    assert run_script("ex3_area.py").splitlines() == ["Area: 5.0", "Determinant: 5.0"]


def test_ex4_parabola(run_script):
    assert run_script("ex4_parabola.py").splitlines() == ["y = 2x² -1x +3"]


def test_ex5_two_shops(run_script):
    assert run_script("ex5_two_shops.py").splitlines() == [
        "week  1: A 0.900, B 0.100",
        "week  2: A 0.830, B 0.170",
        "week  5: A 0.723, B 0.277",
        "week 10: A 0.676, B 0.324",
        "week 30: A 0.667, B 0.333",
    ]
