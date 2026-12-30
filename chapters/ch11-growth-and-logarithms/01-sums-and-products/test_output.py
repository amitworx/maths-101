"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "55",
        "120",
        "[ 1  3  6 10 15]",
        "[  1   2   6  24 120]",
    ]


def test_overflow(run_script):
    assert run_script("overflow.py").splitlines() == [
        "7034535277573963776",
        "15511210043330985984000000",
        "1.5511210043330986e+25",
    ]


def test_formula(run_script):
    assert run_script("formula.py").splitlines() == [
        "n*(n + 1)/2",
        "n*(n + 1)*(2*n + 1)/6",
        "1",
    ]
