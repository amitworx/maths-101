"""The scripts must run and print exactly what the book shows."""


def test_buggy(run_script):
    assert run_script("buggy.py").splitlines() == [
        "True True",
        "[1, 2, 3, 4]",
        "True True None",
    ]


def test_fixed(run_script):
    assert run_script("fixed.py").splitlines() == [
        "True False",
        "[1, 2, 3, 4, 6, 9, 12, 18, 36]",
        "True False True False",
    ]
