"""The scripts must run and print exactly what the book shows."""


def test_find_pair(run_script):
    assert run_script("find_pair.py").splitlines() == ["(3, 5)", "(-4, 3)", "None"]


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "(x + 3)*(x + 5)",
        "(2*x - 3)*(3*x + 1)",
        "x*(x - 1)*(x + 1)",
        "x*y*(x + y)",
        "x**2 + x + 1",
    ]
