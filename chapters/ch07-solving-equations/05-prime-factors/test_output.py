"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "{2: 2, 3: 1, 5: 1}",
        "{2027: 1}",
        "60 = 2^2 × 3 × 5",
        "84 = 2^2 × 3 × 7",
        "97 = 97",
        "1001 = 7 × 11 × 13",
    ]


def test_by_hand(run_script):
    assert run_script("by_hand.py").splitlines() == ["[2, 2, 2, 3, 3, 5]", "[97, 103]"]
