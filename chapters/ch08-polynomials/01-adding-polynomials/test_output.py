"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "2",
        "[3, 5, 2]",
        "352",
        "x**3 + x**2 + 9*x - 5",
        "-x**3 + 5*x**2 + x + 9",
    ]


def test_as_lists(run_script):
    assert run_script("as_lists.py").splitlines() == ["[1, 1, 9, -5]"]
