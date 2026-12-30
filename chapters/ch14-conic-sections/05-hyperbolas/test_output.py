"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == ["[4. 4. 4.]"]


def test_thunder(run_script):
    assert run_script("thunder.py").splitlines() == [
        "The lightning struck near (1.16, 1.73) km"
    ]
