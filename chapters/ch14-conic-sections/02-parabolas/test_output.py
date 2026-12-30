"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "[ 5.    1.25  1.    2.   10.  ]",
        "[ 5.    1.25  1.    2.   10.  ]",
    ]


def test_dish(run_script):
    run_script("dish.py")  # draws a picture and prints nothing


def test_mirror(run_script):
    assert run_script("mirror.py").splitlines() == [
        "x = 0.5: 80.54° in, 80.54° out",
        "x = 2: 56.31° in, 56.31° out",
        "x = 3.5: 40.60° in, 40.60° out",
    ]
