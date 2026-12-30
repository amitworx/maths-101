"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "(2-0j) (3+0j)",
        "   check: 0j 0j",
        "(2-3j) (2+3j)",
        "   check: 0j 0j",
        "(-0.5-1.5j) (-0.5+1.5j)",
        "   check: 0j 0j",
    ]


def test_where(run_script):
    run_script("where.py")  # draws a picture and prints nothing
