"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "temperature and ice cream: 0.989",
        "temperature and soup: -0.991",
        "temperature and lottery: 0.042",
        "0.989",
    ]


def test_clouds(run_script):
    run_script("clouds.py")  # draws a picture and prints nothing


def test_hidden(run_script):
    assert run_script("hidden.py").splitlines() == ["True"]
