"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "They meet at -3 and 2",
        "Area: 125/6 = 20.833",
    ]


def test_crossing(run_script):
    assert run_script("crossing.py").splitlines() == [
        "crossings: [-2, 0, 2]",
        "without care: 0",
        "from -2 to 0: 4",
        "from 0 to 2: 4",
        "area: 8",
    ]


def test_volume(run_script):
    assert run_script("volume.py").splitlines() == [
        "ball: 4*pi*r**3/3",
        "cone: pi*h*r**2/3",
        "a vase 25 cm high holds 1.51 litres",
    ]
