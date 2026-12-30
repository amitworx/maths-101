"""The scripts must run and print exactly what the book shows."""


def test_derive(run_script):
    assert run_script("derive.py").splitlines() == [
        "(-b - sqrt(-4*a*c + b**2))/(2*a)",
        "(-b + sqrt(-4*a*c + b**2))/(2*a)",
    ]


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "[-4.192582403567252, 1.1925824035672519]",
        "[3.0]",
        "[]",
    ]


def test_three_kinds(run_script):
    run_script("three_kinds.py")  # draws a picture and prints nothing


def test_map(run_script):
    run_script("map.py")  # draws a picture and prints nothing
