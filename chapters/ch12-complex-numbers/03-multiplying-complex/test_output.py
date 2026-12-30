"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "(5+14j)",
        "size 3.6056, angle 56.31°",
        "size 4.1231, angle 14.04°",
        "size 14.8661, angle 70.35°",
        "14.8661",
    ]


def test_turning(run_script):
    run_script("turning.py")  # draws a picture and prints nothing


def test_conjugate(run_script):
    assert run_script("conjugate.py").splitlines() == [
        "(3-4j)",
        "(6+0j)",
        "(25+0j)",
        "25.0",
    ]
