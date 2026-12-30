"""The scripts must run and print exactly what the book shows."""


def test_ex1_surds(run_script):
    assert run_script("ex1_surds.py").splitlines() == ["8*sqrt(2)", "11.313708"]


def test_ex2_fahrenheit(run_script):
    assert run_script("ex2_fahrenheit.py").splitlines() == [
        "0°C is 32.0°F",
        "37°C is 98.6°F",
        "-40°C is -40.0°F",
    ]


def test_ex3_exponents(run_script):
    assert run_script("ex3_exponents.py").splitlines() == ["x**2"]


def test_ex4_claims(run_script):
    assert run_script("ex4_claims.py").splitlines() == ["True", "False", "True"]


def test_ex5_triangle(run_script):
    run_script("ex5_triangle.py")  # draws a picture and prints nothing
