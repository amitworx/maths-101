"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "Item          Qty   Price     Cost",
        "----------------------------------",
        "Pen            12   15.00   180.00",
        "Notebook        5   62.50   312.50",
        "Stapler         1  149.00   149.00",
        "----------------------------------",
        "Subtotal                    641.50",
        "Discount 10%                -64.15",
        "Tax 18%                     103.92",
        "Total                       681.27",
    ]


def test_which_first(run_script):
    assert run_script("which_first.py").splitlines() == ["681.27 and 681.27", "True"]
