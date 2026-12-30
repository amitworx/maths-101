"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["[ 200  400  407 1800 2700]"]


def test_jump(run_script):
    assert run_script("jump.py").splitlines() == [
        "0.1 before 2 hours: 40,  0.1 after: 90",
        "0.001 before 2 hours: 40,  0.001 after: 90",
        "1e-05 before 2 hours: 40,  1e-05 after: 90",
    ]
