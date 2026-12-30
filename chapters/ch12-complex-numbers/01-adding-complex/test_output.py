"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "(-1+0j)",
        "True",
        "(3+4j) <class 'complex'>",
        "3.0 4.0",
    ]


def test_adding(run_script):
    assert run_script("adding.py").splitlines() == [
        "(4+2j)",
        "(2+6j)",
        "(6+8j)",
        "(8+3j)",
    ]


def test_roots(run_script):
    assert run_script("roots.py").splitlines() == ["3j", "3j", "3*I 2*sqrt(2)*I"]
