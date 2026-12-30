"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    run_script("main.py")  # draws a picture and prints nothing


def test_rule(run_script):
    assert run_script("rule.py").splitlines() == [
        "standard deviations: 1, share inside: 68.2%",
        "standard deviations: 2, share inside: 95.5%",
        "standard deviations: 3, share inside: 99.7%",
    ]


def test_binomial(run_script):
    assert run_script("binomial.py").splitlines() == [
        "[1, 4, 6, 4, 1]",
        "10 heads in 20: 0.176",
        "15 or more in 20: 0.021",
    ]
