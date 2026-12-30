"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["[10 12]", "[10 12]"]


def test_transform(run_script):
    run_script("transform.py")  # draws a picture and prints nothing
