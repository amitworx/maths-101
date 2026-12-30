"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "x = 1      from the right 0.84147098, from the left 0.84147098",
        "x = 0.1    from the right 0.99833417, from the left 0.99833417",
        "x = 0.01   from the right 0.99998333, from the left 0.99998333",
        "x = 0.001  from the right 0.99999983, from the left 0.99999983",
    ]


def test_exact(run_script):
    assert run_script("exact.py").splitlines() == ["1", "6", "E", "oo -oo"]
