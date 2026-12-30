"""The scripts must run and print exactly what the book shows."""


def test_ex1_ages(run_script):
    assert run_script("ex1_ages.py").splitlines() == [
        "Oldest: 61 Youngest: 7",
        "Average: 27.7",
        "In order: [7, 7, 18, 25, 34, 42, 61]",
        "Median: 25",
    ]


def test_ex2_slices(run_script):
    assert run_script("ex2_slices.py").splitlines() == [
        "[5, 10, 15, 20, 25, 30, 35, 40, 45, 50]",
        "[50, 49, 48, 47, 46, 45, 44, 43, 42, 41]",
    ]


def test_ex3_letters(run_script):
    assert run_script("ex3_letters.py").splitlines() == [
        "{'m': 2, 'a': 2, 't': 2, 'h': 1, 'e': 1, 'i': 1, 'c': 1, 's': 1}"
    ]


def test_ex4_circles(run_script):
    assert run_script("ex4_circles.py").splitlines() == [
        "[ 3.14 12.57 28.27 50.27 78.54]",
        "The last is 25 times the first.",
    ]


def test_ex5_border(run_script):
    assert run_script("ex5_border.py").splitlines() == [
        "[[1 1 1 1 1]",
        " [1 0 0 0 1]",
        " [1 0 0 0 1]",
        " [1 0 0 0 1]",
        " [1 1 1 1 1]]",
        "16 396",
    ]
