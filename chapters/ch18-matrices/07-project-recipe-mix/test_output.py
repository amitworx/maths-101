"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "rice     202 g",
        "dal      145 g",
        "paneer    61 g",
        "Check: [660.  32.  98.]",
    ]


def test_ages(run_script):
    assert run_script("ages.py").splitlines() == [
        "grams of  rice   dal paneer",
        "small      145   103    41",
        "medium     202   145    61",
        "large      251   177    80",
        "athlete    -74   481   114",
    ]
