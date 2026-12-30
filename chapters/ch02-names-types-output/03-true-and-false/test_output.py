"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["False", "True", "True", "False"]


def test_checking(run_script):
    assert run_script("checking.py").splitlines() == ["True", "False", "True", "False"]


def test_close(run_script):
    assert run_script("close.py").splitlines() == ["True", "False"]


def test_between(run_script):
    assert run_script("between.py").splitlines() == ["True", "False"]
