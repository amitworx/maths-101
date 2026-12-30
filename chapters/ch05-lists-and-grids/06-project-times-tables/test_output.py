"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "   1   2   3   4   5   6   7   8   9  10",
        "   2   4   6   8  10  12  14  16  18  20",
        "   3   6   9  12  15  18  21  24  27  30",
        "   4   8  12  16  20  24  28  32  36  40",
        "   5  10  15  20  25  30  35  40  45  50",
        "   6  12  18  24  30  36  42  48  54  60",
        "   7  14  21  28  35  42  49  56  63  70",
        "   8  16  24  32  40  48  56  64  72  80",
        "   9  18  27  36  45  54  63  72  81  90",
        "  10  20  30  40  50  60  70  80  90 100",
        "Diagonal: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]",
        "Same when flipped? True",
        "Sum of the whole table: 3025",
        "Sum of 1 to 10, squared: 3025",
    ]


def test_last_digits(run_script):
    assert run_script("last_digits.py").splitlines() == [
        "2 [2 4 6 8 0 2 4 6 8 0]",
        "3 [3 6 9 2 5 8 1 4 7 0]",
        "5 [5 0 5 0 5 0 5 0 5 0]",
        "7 [7 4 1 8 5 2 9 6 3 0]",
        "9 [9 8 7 6 5 4 3 2 1 0]",
    ]
