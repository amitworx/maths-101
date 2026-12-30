"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "Tell everyone: (47053, 17)",
        "Keep secret:   38393",
        "[7786, 33803, 33803, 37718, 36613, 18329, 33803, 36613, 4156, 37718, 36613, 18536]",
        "Meet me at 6",
    ]


def test_attack(run_script):
    assert run_script("attack.py").splitlines() == [
        "Broken! p = 211, q = 223, d = 38393",
        "A serious n has about 601 digits",
    ]
