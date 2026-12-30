"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "45",
        "{'apple': 28, 'banana': 6, 'mango': 45, 'papaya': 60}",
        "4",
        "not sold here",
    ]


def test_basket(run_script):
    assert run_script("basket.py").splitlines() == [
        "12 × banana: 72",
        "4 × mango: 180",
        "Total: 252",
    ]


def test_counting(run_script):
    assert run_script("counting.py").splitlines() == [
        "0 **********",
        "1 ******",
        "2 ***",
        "3 *",
        "4 ***",
        "5 ***",
        "6 *****",
        "7 ***",
        "8 ****",
        "9 **",
    ]


def test_formulas(run_script):
    assert run_script("formulas.py").splitlines() == [
        "square           9.00",
        "circle          28.27",
        "cube surface    54.00",
    ]
