"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["[ 200  400  407 1800 2700]"]


def test_jump(run_script):
    assert run_script("jump.py").splitlines() == [
        "from the left:  40",
        "from the right: 40",
        "at 2 hours:     40",
    ]
