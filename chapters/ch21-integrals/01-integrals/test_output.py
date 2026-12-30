"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    run_script("main.py")  # draws a picture and prints nothing


def test_antiderivative(run_script):
    assert run_script("antiderivative.py").splitlines() == [
        "distance: -t**3/10 + 3*t**2/2",
        "its slope: -3*t**2/10 + 3*t = -3*t**2/10 + 3*t",
        "from 0 to 10: 50",
        "in one step:  50",
        "sin(x) log(x) exp(x)",
    ]


def test_running_total(run_script):
    run_script("running_total.py")  # draws a picture and prints nothing


def test_signed(run_script):
    assert run_script("signed.py").splitlines() == [
        "one full wave:   0",
        "just the hill:   2",
        "total distance:  4",
    ]


def test_numeric(run_script):
    assert run_script("numeric.py").splitlines() == [
        "9.0",
        "1.7724538509",
        "1.7724538509",
    ]
