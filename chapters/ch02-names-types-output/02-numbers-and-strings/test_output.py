"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "<class 'int'>",
        "<class 'float'>",
        "<class 'str'>",
    ]


def test_same_signs(run_script):
    assert run_script("same_signs.py").splitlines() == ["14", "77", "777", "hahaha"]


def test_converting(run_script):
    assert run_script("converting.py").splitlines() == [
        "26",
        "7.5",
        "2027 is a string now",
        "9",
        "10",
    ]
