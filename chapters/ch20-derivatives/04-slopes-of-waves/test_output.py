"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["Largest difference from cos(x): 0.0"]


def test_around(run_script):
    assert run_script("around.py").splitlines() == [
        "0 sin(x)",
        "1 cos(x)",
        "2 -sin(x)",
        "3 -cos(x)",
        "4 sin(x)",
        "exp(x) 1/x",
    ]


def test_rules(run_script):
    assert run_script("rules.py").splitlines() == [
        "x**2*cos(x) + 2*x*sin(x)",
        "3*cos(3*x)",
        "-2*x*exp(-x**2)",
    ]
