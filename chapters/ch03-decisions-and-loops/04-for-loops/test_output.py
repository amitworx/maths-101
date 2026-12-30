"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "1² =  1   1³ =   1",
        "2² =  4   2³ =   8",
        "3² =  9   3³ =  27",
        "4² = 16   4³ =  64",
        "5² = 25   5³ = 125",
    ]


def test_ranges(run_script):
    assert run_script("ranges.py").splitlines() == [
        "0 1 2 3 4 ",
        "0 10 20 30 ",
        "5 4 3 2 1 Lift off!",
    ]


def test_adding_up(run_script):
    assert run_script("adding_up.py").splitlines() == ["5050", "5050"]


def test_powers(run_script):
    assert run_script("powers.py").splitlines() == [
        "after step 1: 3",
        "after step 2: 9",
        "after step 3: 27",
        "after step 4: 81",
        "after step 5: 243",
        "True",
    ]
