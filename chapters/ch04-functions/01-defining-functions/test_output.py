"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["14", "32", "2"]


def test_shapes(run_script):
    assert run_script("shapes.py").splitlines() == ["40", "20.0", "78.54"]


def test_pipe(run_script):
    assert run_script("pipe.py").splitlines() == ["28.27", "78.54"]


def test_defaults(run_script):
    assert run_script("defaults.py").splitlines() == ["590.0", "525.0"]


def test_return_or_print(run_script):
    assert run_script("return_or_print.py").splitlines() == ["11", "10", "None"]
