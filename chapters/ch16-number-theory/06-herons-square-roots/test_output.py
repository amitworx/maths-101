"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "step 1: 3.166666666667  error 4e-03",
        "step 2: 3.162280701754  error 3e-06",
        "step 3: 3.162277660170  error 1e-12",
        "",
        "step 1: 500.005000000000  error 5e+02",
        "step 2: 250.012499900001  error 2e+02",
        "step 3: 125.026248950058  error 1e+02",
        "step 4: 62.553116077129  error 6e+01",
        "step 5: 31.356490107717  error 3e+01",
        "step 6: 15.837701676166  error 1e+01",
        "step 7: 8.234553210955  error 5e+00",
        "step 8: 4.724474090503  error 2e+00",
        "step 9: 3.420555898148  error 3e-01",
        "step 10: 3.172028655357  error 1e-02",
        "step 11: 3.162292647723  error 1e-05",
        "step 12: 3.162277660204  error 4e-11",
        "step 13: 3.162277660168  error 4e-16",
    ]


def test_errors(run_script):
    run_script("errors.py")  # draws a picture and prints nothing
