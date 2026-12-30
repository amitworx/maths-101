"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "power 2: 249 answers",
        "power 3: 0 answers",
        "power 4: 0 answers",
        "power 5: 0 answers",
    ]


def test_near_misses(run_script):
    assert run_script("near_misses.py").splitlines() == [
        "6³ + 8³ = 9³ - 1",
        "9³ + 10³ = 12³ + 1",
        "64³ + 94³ = 103³ + 1",
        "71³ + 138³ = 144³ - 1",
        "73³ + 144³ = 150³ + 1",
        "135³ + 138³ = 172³ - 1",
    ]
