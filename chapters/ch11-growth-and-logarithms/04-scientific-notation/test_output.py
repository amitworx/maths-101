"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "149600000000.0",
        "1e-07",
        "1.496e+11",
        "1.5e+18 viruses in a row would reach the Sun",
    ]


def test_magnitude(run_script):
    assert run_script("magnitude.py").splitlines() == [
        "149600000000 = 1.496 × 10^11",
        "2027 = 2.027 × 10^3",
        "7.5 = 7.500 × 10^0",
        "0.00042 = 4.200 × 10^-4",
    ]
