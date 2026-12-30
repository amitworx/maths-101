"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["[140.  80.]", "[520. 540.]"]


def test_picture(run_script):
    run_script("picture.py")  # draws a picture and prints nothing


def test_elimination(run_script):
    assert run_script("elimination.py").splitlines() == [
        "⎡1  0  140⎤",
        "⎢         ⎥",
        "⎣0  1  80 ⎦",
    ]
