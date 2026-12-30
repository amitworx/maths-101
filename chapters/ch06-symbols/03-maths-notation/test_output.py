"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "sqrt(x**2 + 1)/(2*x)",
        "\\frac{\\sqrt{x^{2} + 1}}{2 x}",
    ]


def test_draw_formula(run_script):
    run_script("draw_formula.py")  # draws a picture and prints nothing


def test_latex_fstring(run_script):
    assert run_script("latex_fstring.py").splitlines() == ["\\frac{3}{8} = 0.375"]


def test_pretty(run_script):
    assert run_script("pretty.py").splitlines() == [
        " 2    ",
        "x  + 3",
        "──────",
        "x - 1 ",
    ]
