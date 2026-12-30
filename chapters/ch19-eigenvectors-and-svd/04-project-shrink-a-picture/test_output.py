"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    run_script("main.py")  # draws a picture and prints nothing


def test_how_many(run_script):
    assert run_script("how_many.py").splitlines() == [
        "smooth shades  needs 3 of 200 layers for 99.9%",
        "tilted edge    needs 52 of 200 layers for 99.9%",
        "pure noise     needs 167 of 200 layers for 99.9%",
    ]
