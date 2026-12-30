"""The scripts must run and print exactly what the book shows."""


def test_ex1_add_multiply(run_script):
    assert run_script("ex1_add_multiply.py").splitlines() == [
        "3*x**2 - 2*x + 1",
        "2*x**4 - 5*x**3 + 5*x - 2",
    ]


def test_ex2_powers_minus_one(run_script):
    assert run_script("ex2_powers_minus_one.py").splitlines() == [
        "(x**3 + x**2 + x + 1, 0)",
        "(x**4 + x**3 + x**2 + x + 1, 0)",
    ]


def test_ex3_find_k(run_script):
    assert run_script("ex3_find_k.py").splitlines() == [
        "k = 1",
        "(x - 2)*(x**2 + 2*x + 5)",
    ]


def test_ex4_from_roots(run_script):
    assert run_script("ex4_from_roots.py").splitlines() == [
        "2*x**3 - 3*x**2 - 23*x + 12",
        "[-3, 1/2, 4]",
    ]


def test_ex5_square_card(run_script):
    assert run_script("ex5_square_card.py").splitlines() == [
        "card 12 cm: cut 2.00 cm, which is side ÷ 6.00",
        "card 24 cm: cut 4.00 cm, which is side ÷ 6.00",
        "card 36 cm: cut 6.00 cm, which is side ÷ 6.00",
        "card 60 cm: cut 10.00 cm, which is side ÷ 6.00",
    ]
