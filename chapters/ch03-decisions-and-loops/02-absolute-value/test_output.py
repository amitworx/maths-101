"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["6 6 0", "6", "6"]


def test_by_hand(run_script):
    assert run_script("by_hand.py").splitlines() == ["8.5"]


def test_rice_bags(run_script):
    assert run_script("rice_bags.py").splitlines() == ["Reject: off by 5.8 g"]
