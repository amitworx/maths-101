"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "correlation: 0.57",
        "mean weight of everybody: 62.0 kg",
        "mean weight above 175 cm: 72.3 kg",
    ]


def test_medical_test(run_script):
    assert run_script("medical_test.py").splitlines() == [
        "ill and positive:      9,628",
        "healthy and positive: 49,698",
        "chance of being ill after a positive test: 16%",
        "exact: 16.1%",
    ]
