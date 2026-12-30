"""The scripts must run and print exactly what the book shows."""


def test_buggy(run_script):
    run_script("buggy.py")  # draws a picture and prints nothing


def test_fixed(run_script):
    run_script("fixed.py")  # draws a picture and prints nothing
