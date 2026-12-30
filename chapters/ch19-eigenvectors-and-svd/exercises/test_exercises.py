"""The scripts must run and print exactly what the book shows."""


def test_ex1_eigenvalues(run_script):
    assert run_script("ex1_eigenvalues.py").splitlines() == [
        "(lambda - 6)*(lambda - 1)",
        "[1, 6] True True",
    ]


def test_ex2_fibonacci(run_script):
    assert run_script("ex2_fibonacci.py").splitlines() == [
        "[1, 1, 2, 3, 5, 8, 13, 21, 34, 55]",
        "largest eigenvalue: 1.618034",
        "golden ratio:       1.618034",
    ]


def test_ex3_orthogonal(run_script):
    assert run_script("ex3_orthogonal.py").splitlines() == ["True", "True"]


def test_ex4_new_link(run_script):
    assert run_script("ex4_new_link.py").splitlines() == [
        "Home  -0.021",
        "News  +0.012",
        "Shop  -0.027",
        "Help  -0.006",
        "Blog  +0.042",
    ]


def test_ex5_error(run_script):
    run_script("ex5_error.py")  # draws a picture and prints nothing
