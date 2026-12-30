"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    run_script("main.py")  # draws a picture and prints nothing


def test_find(run_script):
    assert run_script("find.py").splitlines() == [
        "eigenvalues: [1. 3.]",
        "True [0.7071 0.7071]",
        "True [0.7071 0.7071]",
    ]


def test_by_algebra(run_script):
    assert run_script("by_algebra.py").splitlines() == [
        "lambda**2 - 4*lambda + 3",
        "[1, 3]",
        "sum: 4  product: 3",
    ]


def test_again(run_script):
    assert run_script("again.py").splitlines() == [
        "2 [0.7809 0.6247] stretch: 2.9837",
        "4 [0.7158 0.6983] stretch: 2.9998",
        "6 [0.7081 0.7061] stretch: 3.0",
        "8 [0.7072 0.707 ] stretch: 3.0",
    ]


def test_web(run_script):
    assert run_script("web.py").splitlines() == [
        "Home  0.378",
        "Shop  0.195",
        "News  0.183",
        "Help  0.137",
        "Blog  0.108",
    ]
