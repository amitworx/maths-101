"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["All checks passed."]


def test_rules(run_script):
    assert run_script("rules.py").splitlines() == ["1,000 random pairs checked."]
