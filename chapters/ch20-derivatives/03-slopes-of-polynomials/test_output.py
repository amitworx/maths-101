"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "from 2 to 3 s: 25.0000 m/s",
        "from 2 to 2.1 s: 20.5000 m/s",
        "from 2 to 2.01 s: 20.0500 m/s",
        "from 2 to 2.001 s: 20.0050 m/s",
    ]


def test_with_letters(run_script):
    assert run_script("with_letters.py").splitlines() == [
        "x**2: h + 2*x  ->  2*x",
        "x**3: h**2 + 3*h*x + 3*x**2  ->  3*x**2",
        "x**4: h**3 + 4*h**2*x + 6*h*x**2 + 4*x**3  ->  4*x**3",
    ]


def test_diff(run_script):
    assert run_script("diff.py").splitlines() == [
        "6*x**2 - 10*x + 4",
        "slope at x = 2: 8",
        "second derivative: 2*(6*x - 5)",
    ]
