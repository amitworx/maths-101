"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["18*k + 50", "176", "50", "18*k + 50"]


def test_several(run_script):
    assert run_script("several.py").splitlines() == ["26", "4*side", "8*width"]


def test_decimals(run_script):
    assert run_script("decimals.py").splitlines() == [
        "sqrt(2)/4",
        "0.35355",
        "0.353553390593",
    ]


def test_to_function(run_script):
    assert run_script("to_function.py").splitlines() == ["[ 68 140 230 500]"]
