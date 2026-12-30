"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "[0.865 0.855 0.811 0.261]",
        "[2 1 5 6 4 4 5 1 6 6]",
        "[ 0.58  0.43 -0.36 -0.25]",
        "[158. 294. 147.]",
    ]


def test_flower_bed(run_script):
    assert run_script("flower_bed.py").splitlines() == [
        "radius = u: 50% in the inner half of the radius",
        "radius = √u: 25% in the inner half of the radius",
    ]
