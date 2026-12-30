"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "x = 1: peak, height 6",
        "x = 3: valley, height 2",
    ]


def test_picture(run_script):
    run_script("picture.py")  # draws a picture and prints nothing


def test_box(run_script):
    assert run_script("box.py").splitlines() == [
        "25/3 - 5*sqrt(7)/3 = 3.924 -> volume 1056.3",
        "5*sqrt(7)/3 + 25/3 = 12.743 -> volume -315.6",
    ]
