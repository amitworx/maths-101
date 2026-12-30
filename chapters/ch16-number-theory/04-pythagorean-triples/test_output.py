"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "20 triples",
        "basic ones: [(3, 4, 5), (5, 12, 13), (7, 24, 25), (8, 15, 17), (9, 40, 41), (12, 35, 37), (20, 21, 29)]",
    ]


def test_recipe(run_script):
    assert run_script("recipe.py").splitlines() == [
        "0",
        "(2, 1) -> [3, 4, 5]",
        "(3, 2) -> [5, 12, 13]",
        "(10, 7) -> [51, 140, 149]",
    ]


def test_picture(run_script):
    assert run_script("picture.py").splitlines() == ["4642 points"]
