"""The scripts must run and print exactly what the book shows."""


def test_ex1_soft_rose(run_script):
    run_script("ex1_soft_rose.py")  # draws a picture and prints nothing


def test_ex2_mandala(run_script):
    run_script("ex2_mandala.py")  # draws a picture and prints nothing


def test_ex3_sensitive(run_script):
    run_script("ex3_sensitive.py")  # draws a picture and prints nothing


def test_ex4_count_values(run_script):
    assert run_script("ex4_count_values.py").splitlines() == [
        "r = 3.2: 2 values",
        "r = 3.5: 4 values",
        "r = 3.55: 8 values",
    ]


def test_ex5_lissajous(run_script):
    run_script("ex5_lissajous.py")  # draws a picture and prints nothing
