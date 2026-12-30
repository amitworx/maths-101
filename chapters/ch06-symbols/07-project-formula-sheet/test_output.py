"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    run_script("main.py")  # draws a picture and prints nothing


def test_use_the_sheet(run_script):
    assert run_script("use_the_sheet.py").splitlines() == [
        "108*pi",
        "339 cm³ of water",
        "4",
        "2",
    ]
