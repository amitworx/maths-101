"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["2*x**2 + 11*x + 12", "322 322"]


def test_as_lists(run_script):
    assert run_script("as_lists.py").splitlines() == [
        "[12, 11, 2]",
        "[1, 2, 1]",
        "[1, 3, 3, 1]",
    ]
