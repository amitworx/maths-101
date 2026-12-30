"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    run_script("main.py")  # draws a picture and prints nothing


def test_tree(run_script):
    assert run_script("tree.py").splitlines() == [
        "The tree is 16.7 m tall",
        "An 8% slope is 4.6 degrees",
    ]
