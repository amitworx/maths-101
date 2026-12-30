"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "Kochi   shortest 11.4 h, longest 12.6 h",
        "Delhi   shortest 10.2 h, longest 13.8 h",
        "London  shortest  7.6 h, longest 16.4 h",
        "Tromsø  shortest  0.0 h, longest 24.0 h",
        "Sydney  shortest  9.7 h, longest 14.3 h",
    ]
