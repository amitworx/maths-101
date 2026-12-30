"""The scripts must run and print exactly what the book shows."""


def test_ex1_polynomial(run_script):
    assert run_script("ex1_polynomial.py").splitlines() == ["12", "12.0"]


def test_ex2_runner(run_script):
    assert run_script("ex2_runner.py").splitlines() == ["About 340 metres"]


def test_ex3_sine_cosine(run_script):
    assert run_script("ex3_sine_cosine.py").splitlines() == ["2*sqrt(2) = 2.82843"]


def test_ex4_left_edges(run_script):
    assert run_script("ex4_left_edges.py").splitlines() == [
        "   10 slices: 0.61051, error 0.05616",
        "  100 slices: 0.66146, error 0.00520",
        " 1000 slices: 0.66616, error 0.00051",
    ]


def test_ex5_wine_glass(run_script):
    assert run_script("ex5_wine_glass.py").splitlines() == [
        "Fill it to 6.36 cm of 9 cm"
    ]
