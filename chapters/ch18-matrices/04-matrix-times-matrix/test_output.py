"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "[[10  5]",
        " [20 11]]",
        "top left by hand: 10",
        "[[ 0  2]",
        " [15  8]]",
    ]


def test_by_hand(run_script):
    assert run_script("by_hand.py").splitlines() == [
        "[[17. 18. 12. 29.]",
        " [ 3.  4.  2.  7.]]",
        "True",
    ]


def test_order(run_script):
    assert run_script("order.py").splitlines() == [
        "[[0 1]",
        " [1 0]]",
        "[[ 0 -1]",
        " [-1  0]]",
    ]


def test_shopping(run_script):
    assert run_script("shopping.py").splitlines() == [
        "[[172.5 179.1]",
        " [101.   99. ]",
        " [201.5 212.2]]",
    ]
