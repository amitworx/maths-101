"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "    0°: fifth power is 1.0000",
        "   72°: fifth power is 1.0000",
        "  144°: fifth power is 1.0000",
        "  216°: fifth power is 1.0000",
        "  288°: fifth power is 1.0000",
        "They add up to 0: True",
    ]


def test_stars(run_script):
    run_script("stars.py")  # draws a picture and prints nothing
