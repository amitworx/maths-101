"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "Monthly payment: 9,964.29",
        "First month's interest: 3,000.00",
        "Last month's interest:  98.66",
        "Total interest: 58,714.55",
        "Owed at the end: 0.00",
    ]


def test_how_long(run_script):
    assert run_script("how_long.py").splitlines() == [
        "1 years:    26,655 a month,   19,856 interest in total",
        "3 years:     9,964 a month,   58,715 interest in total",
        "5 years:     6,673 a month,  100,400 interest in total",
        "7 years:     5,296 a month,  144,849 interest in total",
    ]
