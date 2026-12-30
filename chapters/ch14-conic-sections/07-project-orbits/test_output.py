"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "Mercury        0.31 to 0.47 AU,  0.24 years",
        "Venus          0.72 to 0.73 AU,  0.61 years",
        "Earth          0.98 to 1.02 AU,  1.00 years",
        "Mars           1.38 to 1.67 AU,  1.88 years",
        "Encke's comet  0.34 to 4.09 AU,  3.30 years",
    ]


def test_comet(run_script):
    assert run_script("comet.py").splitlines() == [
        "Largest error: 0.0",
        "Nearer than the Earth for 8% of the time",
    ]
