"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "3.4641016151377544",
        "2*sqrt(3)",
        "12",
        "11.999999999999998",
    ]


def test_exact_fractions(run_script):
    assert run_script("exact_fractions.py").splitlines() == [
        "1/2",
        "True",
        "0.5",
        "pi 3.1415926535897932385",
    ]


def test_meet_x(run_script):
    assert run_script("meet_x.py").splitlines() == ["3*x", "2*x + 2*y", "x**2*y", "0"]
