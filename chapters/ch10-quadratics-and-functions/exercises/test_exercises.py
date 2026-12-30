"""The scripts must run and print exactly what the book shows."""


def test_ex1_formula(run_script):
    assert run_script("ex1_formula.py").splitlines() == [
        "Under the root: 49",
        "-0.3333333333333333 2.0",
    ]


def test_ex2_one_root(run_script):
    assert run_script("ex2_one_root.py").splitlines() == [
        "[-8, 8]",
        "(x - 4)**2",
        "(x + 4)**2",
    ]


def test_ex3_symmetry(run_script):
    assert run_script("ex3_symmetry.py").splitlines() == [
        "|x|:      even",
        "x² - 6x:  neither",
        "1/x:      odd",
        "x⁴ + 3:   even",
    ]


def test_ex4_tea(run_script):
    assert run_script("ex4_tea.py").splitlines() == [
        "Price 27 rupees: 158 cups, 4266 rupees",
        "At 20 rupees: 4000 rupees",
    ]


def test_ex5_moon(run_script):
    assert run_script("ex5_moon.py").splitlines() == [
        "Earth: 41 m far and 10 m high",
        "Moon: 247 m far and 62 m high",
    ]
