"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    run_script("main.py")  # draws a picture and prints nothing


def test_line_through(run_script):
    assert run_script("line_through.py").splitlines() == ["y = 18x + 50"]
