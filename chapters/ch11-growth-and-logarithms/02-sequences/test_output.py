"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "Add 3:      [ 5  8 11 14 17 20 23 26]",
        "Double:     [  5  10  20  40  80 160 320 640]",
        "Halve:      [160.    80.    40.    20.    10.     5.     2.5    1.25]",
    ]


def test_pay_rise(run_script):
    assert run_script("pay_rise.py").splitlines() == [
        "B pays more from year 11",
        "Year 30: A pays 1,700,000 and B pays 2,871,746",
    ]
