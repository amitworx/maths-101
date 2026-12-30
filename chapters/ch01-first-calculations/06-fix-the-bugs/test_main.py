"""The scripts must print exactly what the book shows."""


def test_buggy(run_script):
    assert run_script("buggy.py").splitlines() == [
        "Average of 14, 18 and 25: 40.333333333333336",
        "Area of a square garden, side 7 m: 14",
        "Full boxes of 6 from 45 mangoes: 7.5",
        "Price of an 800 rupee bag with 15% off: 799.85",
    ]


def test_fixed(run_script):
    assert run_script("fixed.py").splitlines() == [
        "Average of 14, 18 and 25: 19.0",
        "Area of a square garden, side 7 m: 49",
        "Full boxes of 6 from 45 mangoes: 7",
        "Price of an 800 rupee bag with 15% off: 680.0",
    ]
