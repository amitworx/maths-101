"""The scripts must run and print exactly what the book shows."""


def test_by_steps(run_script):
    assert run_script("by_steps.py").splitlines() == [
        "3*x - 7 = 11",
        "3*x = 18",
        "x = 6",
    ]


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "[6]",
        "[6]",
        "[-7, 7]",
        "[-sqrt(5), sqrt(5)]",
        "23 23",
    ]


def test_rearranging(run_script):
    assert run_script("rearranging.py").splitlines() == [
        "time  = distance/speed",
        "speed = distance/time",
        "r     = sqrt(area)/sqrt(pi)",
    ]


def test_strange(run_script):
    assert run_script("strange.py").splitlines() == ["[]", "[]", "Reals"]
