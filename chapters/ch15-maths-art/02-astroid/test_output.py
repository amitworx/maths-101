"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    run_script("main.py")  # draws a picture and prints nothing


def test_envelope(run_script):
    assert run_script("envelope.py").splitlines() == ["1.0 1.0"]


def test_string_art(run_script):
    run_script("string_art.py")  # draws a picture and prints nothing
