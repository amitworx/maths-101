"""The scripts must run and print exactly what the book shows."""


def test_ex1_plane(run_script):
    assert run_script("ex1_plane.py").splitlines() == [
        "805.0 km/h over the ground",
        "6.4° off course",
    ]


def test_ex2_triangle(run_script):
    assert run_script("ex2_triangle.py").splitlines() == [
        "['68.20', '51.34', '60.46']",
        "Sum: 180.00",
    ]


def test_ex3_inequality(run_script):
    assert run_script("ex3_inequality.py").splitlines() == [
        "Always within the limit: True",
        "Equal when parallel: True",
    ]


def test_ex4_my_taste(run_script):
    assert run_script("ex4_my_taste.py").splitlines() == [
        "Arjun: -1.00",
        "Fatima: 0.88",
    ]


def test_ex5_best_direction(run_script):
    assert run_script("ex5_best_direction.py").splitlines() == [
        "Best direction 349°, help 10.20 km/h",
        "The wind itself: 348.7°, 10.20 km/h",
    ]
