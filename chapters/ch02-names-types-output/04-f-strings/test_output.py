"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "386.6666666666667",
        "3 people share 1160 rupees, so each pays 386.67.",
        "Next year there will be 4 of us.",
    ]


def test_formats(run_script):
    assert run_script("formats.py").splitlines() == [
        "1,428,627,663",
        "0.6667",
        "18.5%",
        "      42|",
        "42      |",
        "007",
    ]


def test_showing_work(run_script):
    assert run_script("showing_work.py").splitlines() == [
        "side**2 = 196",
        "side * 4 = 56",
    ]


def test_equations(run_script):
    assert run_script("equations.py").splitlines() == [
        "18 × 5 = 90",
        "18 ÷ 5 = 3 remainder 3",
        "5² = 25",
        "√18 ≈ 4.243",
    ]
