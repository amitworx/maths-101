"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "x**(a + b)",
        "x**(a - b)",
        "x**(2*a)",
        "x**a*y**a",
        "x**2*x**a",
    ]


def test_careful(run_script):
    assert run_script("careful.py").splitlines() == ["sqrt(x**2)", "p", "5"]


def test_equations(run_script):
    assert run_script("equations.py").splitlines() == [
        "Eq(x**3*x**n, x**(n + 3))",
        "True",
        "Eq(x**5, x**6)",
        "False",
    ]
