"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "Highest: 7.917 at x = 7.979",
        "Lowest:  -5.440 at x = 10.000",
    ]


def test_peaks(run_script):
    assert run_script("peaks.py").splitlines() == [
        "Peaks:   [2.03 7.98]",
        "Valleys: [4.91]",
    ]
