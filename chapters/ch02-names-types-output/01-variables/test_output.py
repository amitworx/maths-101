"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["108", "15", "108"]


def test_names(run_script):
    assert run_script("names.py").splitlines() == ["1732.5", "1732.5"]


def test_updating(run_script):
    assert run_script("updating.py").splitlines() == ["1700"]
