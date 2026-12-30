"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["[5 4]"]


def test_scaling(run_script):
    assert run_script("scaling.py").splitlines() == [
        "   2 × v = [6 8], length 10.0",
        " 0.5 × v = [1.5 2. ], length 2.5",
        "  -1 × v = [-3 -4], length 5.0",
        "unit vector: [0.6 0.8] length 1.0",
        "10 steps that way: [6. 8.]",
    ]


def test_recipe(run_script):
    assert run_script("recipe.py").splitlines() == ["[582.   28.4  88.   12.7]"]
