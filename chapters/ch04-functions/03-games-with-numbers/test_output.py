"""The scripts must run and print exactly what the book shows."""


def test_dice(run_script):
    assert run_script("dice.py").splitlines() == ["2 3 1 6 4 4 "]


def test_main(run_script):
    assert run_script("main.py", "50\n75\n62\n56\n59\n57\n58\n").splitlines() == [
        "Your guess: Higher!",
        "Your guess: Lower!",
        "Your guess: Lower!",
        "Your guess: Higher!",
        "Your guess: Lower!",
        "Your guess: Higher!",
        "Your guess: Yes!",
        "You needed 7 tries.",
    ]


def test_halving(run_script):
    assert run_script("halving.py").splitlines() == [
        "       10 numbers: at most 4 guesses",
        "      100 numbers: at most 7 guesses",
        "    1,000 numbers: at most 10 guesses",
        "1,000,000 numbers: at most 20 guesses",
    ]
