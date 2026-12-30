"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "shapes: (2, 2) (2,) (2, 3)",
        "singular values: [3.4641 3.1623]",
        "[[ 3.  1.  1.]",
        " [-1.  3.  1.]]",
    ]


def test_layers(run_script):
    assert run_script("layers.py").splitlines() == [
        "singular values: [363.    4.    3.4   1.1]",
        "with 1 layers, the largest error is 2.2",
        "with 2 layers, the largest error is 1.4",
        "with 3 layers, the largest error is 0.5",
        "with 4 layers, the largest error is 0.0",
    ]


def test_relatives(run_script):
    assert run_script("relatives.py").splitlines() == ["[12. 10.]", "[12. 10.]"]
