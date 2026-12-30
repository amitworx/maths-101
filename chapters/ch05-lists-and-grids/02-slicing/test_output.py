"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "[33.0, 29.8, 35.2]",
        "[31.5, 33.0, 29.8]",
        "[34.4, 30.0]",
        "[34.4, 30.0]",
    ]


def test_steps(run_script):
    assert run_script("steps.py").splitlines() == [
        "[10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]",
        "[10, 12, 14, 16, 18, 20]",
        "[11, 14, 17, 20]",
        "[20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10]",
    ]


def test_palindromes(run_script):
    assert run_script("palindromes.py").splitlines() == [
        "[1991, 2002, 2112, 2222, 2332, 2442]"
    ]
