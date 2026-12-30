"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "radius 3.74 cm, height 7.49 cm",
        "metal 264.4 cm²",
        "height / radius = 2",
    ]


def test_real_can(run_script):
    assert run_script("real_can.py").splitlines() == [
        "A radius of 3.1 cm needs 3.4% more metal"
    ]
