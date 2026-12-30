"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "Arjun    0.80",
        "Fatima  -0.96",
        "Tom     -0.96",
        "Lin      0.96",
        "",
        "Love in Goa: 1.5 out of 5",
        "Moon Base: 4.7 out of 5",
    ]
