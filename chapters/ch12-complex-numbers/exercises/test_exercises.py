"""The scripts must run and print exactly what the book shows."""


def test_ex1_by_hand(run_script):
    assert run_script("ex1_by_hand.py").splitlines() == ["(23+14j)", "0.28-1.04j"]


def test_ex2_turn_45(run_script):
    assert run_script("ex2_turn_45.py").splitlines() == [
        "Multiply by 0.7071+0.7071j",
        "1: (2.83, 2.83), distance 4.00",
        "2: (0.00, 4.00), distance 4.00",
        "3: (-2.83, 2.83), distance 4.00",
        "4: (-4.00, 0.00), distance 4.00",
        "5: (-2.83, -2.83), distance 4.00",
        "6: (0.00, -4.00), distance 4.00",
        "7: (2.83, -2.83), distance 4.00",
        "8: (4.00, 0.00), distance 4.00",
    ]


def test_ex3_sum_and_product(run_script):
    assert run_script("ex3_sum_and_product.py").splitlines() == [
        "Roots: [-3 - 4*I, -3 + 4*I]",
        "Sum: -6  Product: 25",
        "p*q + x**2 + x*(-p - q)",
    ]


def test_ex4_powers_of_i(run_script):
    assert run_script("ex4_powers_of_i.py").splitlines() == [
        "['1', 'i', '-1', '-i', '1', 'i', '-1', '-i', '1', 'i', '-1', '-i']",
        "i to the power 2027 is -i",
        "-1.0",
    ]


def test_ex5_cubed(run_script):
    run_script("ex5_cubed.py")  # draws a picture and prints nothing
