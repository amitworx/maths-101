"""The scripts must run and print exactly what the book shows."""


def test_bug1(run_script):
    assert run_script("bug1.py").splitlines() == ["0.666666666666667"]


def test_bug2(run_script):
    assert run_script("bug2.py").splitlines() == ["4*x + 1"]


def test_bug3(run_script):
    assert run_script("bug3.py").splitlines() == ["4*x + 1", "4*x + 1"]


def test_bug4(run_script):
    assert run_script("bug4.py").splitlines() == ["False"]


def test_fixed(run_script):
    assert run_script("fixed.py").splitlines() == ["2/3", "21", "41", "True"]
