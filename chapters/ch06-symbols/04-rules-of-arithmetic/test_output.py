"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "Commutative:  True",
        "Associative:  True",
        "Distributive: a*b + a*c",
        "Same thing?   True",
    ]


def test_broken(run_script):
    assert run_script("broken.py").splitlines() == [
        "False",
        "False",
        "False",
        "False",
        "False",
    ]


def test_same_or_equal(run_script):
    assert run_script("same_or_equal.py").splitlines() == ["False", "True", "True"]
