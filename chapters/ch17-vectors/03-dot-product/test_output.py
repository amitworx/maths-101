"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["[135 120  42]", "297", "297"]


def test_angles(run_script):
    assert run_script("angles.py").splitlines() == [
        "[2, 2]: dot product  2, angle 45.0°",
        "[0, 5]: dot product  0, angle 90.0°",
        "[-3, 0]: dot product -3, angle 180.0°",
        "[4, 1]: dot product  4, angle 14.0°",
    ]


def test_projection(run_script):
    assert run_script("projection.py").splitlines() == [
        "The wind pushes you along at 6.8 km/h",
        "along the road: [5.44 4.08]  sideways: [ 4.56 -6.08]",
        "right angle? True",
    ]
