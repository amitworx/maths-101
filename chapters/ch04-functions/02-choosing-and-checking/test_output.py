"""The scripts must run and print exactly what the book shows."""


def test_ask(run_script):
    assert run_script("ask.py", "7.5\n").splitlines() == [
        "Side of the square in cm: Area: 56.25 cm²"
    ]


def test_main(run_script):
    assert run_script("main.py", "17\n5\ndivide\n").splitlines() == [
        "First whole number: Second whole number: Type divide or power: 17 ÷ 5 = 3.4000"
    ]


def test_ask_again(run_script):
    assert run_script("ask_again.py", "five\n5.5\n5\n").splitlines() == [
        "Your number: Please use digits only, like 12.",
        "Your number: Please use digits only, like 12.",
        "Your number: 5 squared is 25.",
    ]
