"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "[1, 2, 3]",
        "(x - 3)*(x - 2)*(x - 1)",
        "[3. 2. 1.]",
    ]


def test_from_roots(run_script):
    assert run_script("from_roots.py").splitlines() == [
        "[ 1. -6.  3. 10.]",
        "[ 0.  0.  0. 10.]",
    ]


def test_how_many(run_script):
    assert run_script("how_many.py").splitlines() == [
        "[-2.  2.]",
        "[1. 1.]",
        "[-0.+2.j  0.-2.j]",
    ]
