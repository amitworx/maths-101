"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    run_script("main.py")  # draws a picture and prints nothing


def test_plate(run_script):
    assert run_script("plate.py").splitlines() == [
        "(-2, 14, -10*sqrt(2))",
        "(-2, 14, 10*sqrt(2))",
        "The plate was 28.3 cm across",
    ]
