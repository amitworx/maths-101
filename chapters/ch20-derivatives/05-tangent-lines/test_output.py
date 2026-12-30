"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "at x = 0.5: slope 1.211",
        "at x = 2.5: slope -0.468",
        "at x = 5: slope 0.617",
    ]


def test_estimate(run_script):
    assert run_script("estimate.py").splitlines() == [
        "√101: estimate 10.0500, exact 10.0499",
        "√104: estimate 10.2000, exact 10.1980",
        "√120: estimate 11.0000, exact 10.9545",
    ]


def test_newton(run_script):
    assert run_script("newton.py").splitlines() == [
        "step 1: 0.750363867840",
        "step 2: 0.739112890911",
        "step 3: 0.739085133385",
        "step 4: 0.739085133215",
    ]
